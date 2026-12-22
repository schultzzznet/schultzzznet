#!/usr/bin/env python3
"""The Customers' corner: every security notice and known issue has a number, and the number can be followed.

One data file, docs/_data/customers.yml, holds each item: its number (SN-001 ... for security notices, KI-001 ... for
known issues), kind, title, status word, dates, next update, tracking issue and dated history. docs/customers.md draws its
tables, each notice's status line and the item history from it with Liquid, so most of the page cannot disagree with the
file; what is still typed by hand (the notice headings, the summary) is held to it here.

  check-customers.py --check [--today YYYY-MM-DD] [--against REF]
      what the guard runs, from the root of the tree it checks. Fails when
      1. the file has the wrong shape: a stray or missing key, an unquoted string, a field that would break a table;
      2. a number is malformed, repeated or skipped, or does not match the item's kind (numbers run 1, 2, 3 ... per kind,
         in file order, and notices are added in date order, so the page can list them newest first);
      3. a status word is not one the page defines for that kind;
      4. a date is not a real day, is in the future, or is out of order (opened, then each history line, then updated);
      5. tracking_live is true and an item has no tracking issue, or two items share one;
      6. the page and the file disagree: a notice without its heading, status line or history, a heading whose title is
         not the file's, a number on the page the file does not have, a hand-typed status line, a summary part whose
         bolded status word differs from the file's, a summary range that stops short of the newest number or whose
         counts ("3 **in progress** and 6 **open**") differ from the file's, or the tables no longer drawn from the file;
      7. .github/labels.yml lacks a label an item needs, or an issue template is missing, allows blank issues, no
         longer points to the private security route, or a form lacks the required "no security detail" checkbox.
      --against REF (needs git history): also fail when an item in REF's copy of the file is gone, or its number now
      belongs to another item (another kind or another opened date), or a history line in REF is gone, so a number is
      never removed or reused. scripts/check-public-docs.sh passes it when CUSTOMERS_AGAINST is set: make check sets
      origin/main, CI the pull request's base or the commit before the push.
  check-customers.py --online
      compare each linked issue with the file through the gh command line: its title must be "[ID] title", it must be
      open exactly while the item is open, carry the item's kind and status labels, be locked (only the owner comments,
      so no one can post detail of an open weakness under it), and hold every one of the item's dated lines, in its
      body or a comment. Needs gh logged in; never run in CI without a token.
  check-customers.py --drafts DIR
      write one tracking-issue draft per item to DIR/<ID>.md: a title line, a labels line, "lock: true" (lock the
      issue right after creating it: gh issue lock N), "---", then the body, which is the page's own public wording for
      the item, with links made absolute. Nothing that is not on the page.
  check-customers.py --self-test
      plant each fault above in a scratch copy and require a refusal for the right reason.

Standard library only: the guard runs with python3 and nothing installed. The file is read in the shape
scripts/build-progress.py reads (two levels at most, JSON scalars), with true, false and null allowed as well.
"""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = "docs/_data/customers.yml"
PAGE = "docs/customers.md"
LABELS = ".github/labels.yml"
TEMPLATES = ".github/ISSUE_TEMPLATE"
SITE = "https://schultzzznet.github.io/schultzzznet/"
PAGE_URL = SITE + "customers.html"

KINDS = {"notice": "SN", "known-issue": "KI"}
KIND_LABEL = {"notice": "security-notice", "known-issue": "known-issue"}
STATUS = {"notice": ("planned", "in progress", "fixed", "no action needed"),
          "known-issue": ("open", "in progress", "fixed", "accepted")}
CLOSED = {"fixed", "no action needed", "accepted"}
COMMON = ("id", "kind", "title", "status", "opened", "updated", "next_update", "issue")
FIELDS = {"notice": COMMON + ("affects", "action"),
          "known-issue": COMMON + ("effect", "workaround", "plan", "read")}
TOP = ("tracking_live", "repo", "items", "history")
HISTORY = ("id", "date", "text")
MAX_TEXT = 600
ID = re.compile(r"^(SN|KI)-(\d{3})$")
ID_ANY = re.compile(r"\b(SN|KI)-\d+\b")
ID_RANGE = re.compile(r"\b((?:SN|KI)-\d{3}) to ((?:SN|KI)-\d{3})\b")
HEADING = re.compile(r"^### ((?:SN|KI)-\d+): (.+?) \{#([a-z0-9-]+)\}\s*$")
INCLUDE = re.compile(r'\{%\s*include (customer-item|customer-history)\.html id="([^"]*)"\s*%\}')
COMMON_LABELS = ("customers-corner", "report")


class Fail(Exception):
    pass


def status_label(status):
    return "status:" + status.replace(" ", "-")


# ------------------------------------------------------------------ reading customers.yml

def parse(text, name=DATA):
    """`key: scalar`, or `key:` followed by a list of maps (`  - key: scalar` then `    key: scalar`). Scalars are JSON:
    whole numbers, double-quoted strings, true, false or null. A repeated key fails: YAML would keep the last silently."""
    data, group, item = {}, None, None

    def val(s, n):
        try:
            v = json.loads(s)
        except ValueError:
            raise Fail(f"{name}:{n}: {s[:40]!r} is not a whole number, a double-quoted string, true, false or null") from None
        if isinstance(v, float) or isinstance(v, (list, dict)):
            raise Fail(f"{name}:{n}: only whole numbers, double-quoted strings, true, false and null are accepted")
        return v

    def put(d, k, v, n):
        if k in d:
            raise Fail(f"{name}:{n}: the key '{k}' appears twice (the last one would silently win)")
        d[k] = v

    for n, raw in enumerate(text.split("\n"), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = re.match(r"^([a-z0-9_]+):(?: (.*))?$", raw)
        if m:
            put(data, m.group(1), val(m.group(2), n) if m.group(2) else [], n)
            group = None if m.group(2) else m.group(1)
            item = None
            continue
        m = re.match(r"^  - ([a-z0-9_]+): (.*)$", raw)
        if m and group:
            item = {}
            data[group].append(item)
            put(item, m.group(1), val(m.group(2), n), n)
            continue
        m = re.match(r"^    ([a-z0-9_]+): (.*)$", raw)
        if m and item is not None:
            put(item, m.group(1), val(m.group(2), n), n)
            continue
        raise Fail(f"{name}:{n}: a line of an unexpected shape")
    return data


def is_date(s):
    if not isinstance(s, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", s):
        return False
    try:
        dt.date.fromisoformat(s)
    except ValueError:
        return False
    return True


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def load(root):
    return parse(read(root, DATA))


# ------------------------------------------------------------------ the data on its own

def text_problems(where, v, table=True):
    if not isinstance(v, str) or not v.strip():
        return [f"{where}: must be a non-empty double-quoted string"]
    p = []
    if table and "|" in v:
        p.append(f"{where}: contains '|', which would split the page's table")
    if "{{" in v or "{%" in v:
        p.append(f"{where}: contains Liquid; type the fact")
    if len(v) > MAX_TEXT:
        p.append(f"{where}: {len(v)} characters (limit {MAX_TEXT}); the detail belongs on the page it links to")
    return p


def validate(d, today):
    p = []
    for k in d:
        if k not in TOP:
            p.append(f"{DATA}: '{k}' is not a key this file knows ({', '.join(TOP)})")
    for k in TOP:
        if k not in d:
            p.append(f"{DATA}: '{k}' is missing")
    if not isinstance(d.get("tracking_live"), bool):
        p.append(f"{DATA}: tracking_live must be true or false")
    if not (isinstance(d.get("repo"), str) and re.match(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$", d["repo"])):
        p.append(f"{DATA}: repo must be \"owner/name\"")
    items = d.get("items") if isinstance(d.get("items"), list) else []
    history = d.get("history") if isinstance(d.get("history"), list) else []
    if not items:
        p.append(f"{DATA}: items must be a list with at least one item")

    by_id, seen_issue, count, last_notice = {}, {}, {"SN": 0, "KI": 0}, None
    for i, x in enumerate(items, 1):
        xid = x.get("id")
        w = f"{DATA}: item {i} ({xid})"
        m = ID.match(xid) if isinstance(xid, str) else None
        if not m:
            p.append(f"{w}: the number is malformed; it must be SN-nnn or KI-nnn with three digits")
            continue
        if xid in by_id:
            p.append(f"{w}: the number {xid} appears twice; a number is never reused")
            continue
        kind = x.get("kind")
        if kind not in KINDS:
            p.append(f"{w}: kind must be one of {', '.join(KINDS)}")
            continue
        if KINDS[kind] != m.group(1):
            p.append(f"{w}: a {kind} is numbered {KINDS[kind]}-nnn, not {m.group(1)}-nnn")
        by_id[xid] = x
        pre, num = m.group(1), int(m.group(2))
        count[pre] += 1
        if num != count[pre]:
            p.append(f"{w}: expected {pre}-{count[pre]:03d} here; numbers run 1, 2, 3 ... in file order, so this one "
                     f"skips, repeats or is out of order (a number is never removed or renumbered)")
        for k in x:
            if k not in FIELDS[kind]:
                p.append(f"{w}: '{k}' is not a field of a {kind} ({', '.join(FIELDS[kind])})")
        for k in FIELDS[kind]:
            if k not in x:
                p.append(f"{w}: '{k}' is missing")
        if x.get("status") not in STATUS[kind]:
            p.append(f"{w}: {x.get('status')!r} is not a status word of a {kind} ({', '.join(STATUS[kind])})")
        dates = ("opened", "updated", "read") if kind == "known-issue" else ("opened", "updated")
        for k in dates:
            if k in x and not is_date(x[k]):
                p.append(f"{w}: {k} must be a quoted real date, \"YYYY-MM-DD\"")
            elif k in x and dt.date.fromisoformat(x[k]) > today:
                p.append(f"{w}: {k} {x[k]} is in the future")
        if is_date(x.get("opened")) and is_date(x.get("updated")) and x["updated"] < x["opened"]:
            p.append(f"{w}: updated {x['updated']} is before opened {x['opened']}")
        if kind == "notice" and is_date(x.get("opened")):
            if last_notice and x["opened"] < last_notice:
                p.append(f"{w}: opened {x['opened']} is before the previous notice's; notices are numbered in date order")
            last_notice = x["opened"]
        for k in FIELDS[kind]:
            if k in ("id", "kind", "status", "issue", "opened", "updated", "read") or k not in x:
                continue
            p += text_problems(f"{w}: {k}", x[k])
        iss = x.get("issue")
        if iss is not None and (not isinstance(iss, int) or isinstance(iss, bool) or iss < 1):
            p.append(f"{w}: issue must be null or a positive whole number")
        elif iss is not None:
            if iss in seen_issue:
                p.append(f"{w}: issue #{iss} is also {seen_issue[iss]}'s; each item has its own tracking issue")
            seen_issue[iss] = xid
        elif d.get("tracking_live") is True:
            p.append(f"{w}: has no tracking issue, and tracking_live is true; open it, or set tracking_live: false")

    newest, last = {}, None
    for i, h in enumerate(history, 1):
        w = f"{DATA}: history {i} ({h.get('id')})"
        for k in h:
            if k not in HISTORY:
                p.append(f"{w}: '{k}' is not a field of a history line ({', '.join(HISTORY)})")
        x = by_id.get(h.get("id"))
        if x is None:
            p.append(f"{w}: names an item the file does not have")
        if not is_date(h.get("date")):
            p.append(f"{w}: date must be a quoted real date, \"YYYY-MM-DD\"")
            continue
        if dt.date.fromisoformat(h["date"]) > today:
            p.append(f"{w}: date {h['date']} is in the future")
        if last and h["date"] < last:
            p.append(f"{w}: dated {h['date']}, before the line above it; history lines are appended, oldest first")
        last = h["date"]
        if x is not None and is_date(x.get("opened")) and h["date"] < x["opened"]:
            p.append(f"{w}: dated {h['date']}, before {h['id']} was opened ({x['opened']})")
        p += text_problems(f"{w}: text", h.get("text"))
        if x is not None:
            newest[h["id"]] = max(newest.get(h["id"], h["date"]), h["date"])
    for xid, x in by_id.items():
        if xid not in newest:
            p.append(f"{DATA}: {xid} has no history line; add at least the day it was listed")
        elif is_date(x.get("updated")) and x["updated"] != newest[xid]:
            p.append(f"{DATA}: {xid} says updated {x['updated']}, but its newest history line is {newest[xid]}")
    return p


def against(d, base_text, ref):
    """Every item in an older copy of the file must still be here, with the same kind: a number is never removed or reused."""
    try:
        base = parse(base_text, f"{ref}:{DATA}")
    except Fail as e:
        return [f"--against {ref}: {e}"]
    now = {x.get("id"): x for x in d.get("items") or []}
    p = []
    for x in base.get("items") or []:
        y = now.get(x.get("id"))
        if y is None:
            p.append(f"{DATA}: {x.get('id')} is in {ref} but gone here; an item is never removed, it is closed with a status word")
        elif y.get("kind") != x.get("kind") or y.get("opened") != x.get("opened"):
            p.append(f"{DATA}: {x.get('id')} was a {x.get('kind')} opened {x.get('opened')} in {ref} and is a {y.get('kind')} "
                     f"opened {y.get('opened')} here; a number is never reused")
    old, new = base.get("history") or [], d.get("history") or []
    key = lambda h: (h.get("id"), h.get("date"))  # a typo in a line's text may be corrected; the line may not go
    for i, h in enumerate(old):
        if i >= len(new) or key(new[i]) != key(h):
            p.append(f"{DATA}: history line {i + 1} of {ref} ({h.get('id')}, {h.get('date')}) is changed or gone here; "
                     f"history lines are only ever appended")
            break
    return p


# ------------------------------------------------------------------ the page against the data

def front_and_body(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return (m.group(1), text[m.end():]) if m else ("", text)


def sections(body):
    """Each ### heading of an item with the text up to the next ## or ### heading."""
    out, lines = [], body.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("### "):
            j = i + 1
            while j < len(lines) and not lines[j].startswith(("## ", "### ")):
                j += 1
            out.append((i + 1, line, "\n".join(lines[i + 1:j])))
    return out


def summary_items(front):
    return [m.group(1) for m in re.finditer(r'^  - "(.*)"\s*$', front, re.M)]


def check_page(d, text):
    p = []
    items = {x.get("id"): x for x in d.get("items") or [] if isinstance(x.get("id"), str)}
    front, body = front_and_body(text)
    off = text[:len(text) - len(body)].count("\n")  # body line n is file line n + off

    for m in ID_ANY.finditer(text):
        if not ID.match(m.group(0)):
            p.append(f"{PAGE}: '{m.group(0)}' is not a well-formed number (SN-nnn or KI-nnn, three digits)")
        elif m.group(0) not in items:
            p.append(f"{PAGE}: names {m.group(0)}, which is not in {DATA}")

    heads = {}
    for n, line, sec in sections(body):
        m = HEADING.match(line)
        if not m:
            if ID_ANY.search(line):
                p.append(f"{PAGE}:{n + off}: an item heading must read '### ID: title {{#id}}': {line!r}")
            continue
        xid, title, anchor = m.groups()
        if xid in heads:
            p.append(f"{PAGE}:{n + off}: {xid} has a second heading")
        heads[xid] = (n + off, title, anchor, sec)
        if anchor != xid.lower():
            p.append(f"{PAGE}:{n + off}: {xid}'s anchor is #{anchor}; it must be #{xid.lower()}, which never changes")
        x = items.get(xid)
        if x and x.get("title") != title:
            p.append(f"{PAGE}:{n + off}: {xid}'s heading says {title!r}, the file says {x.get('title')!r}")
        if re.search(r"\*\*Status:", sec):
            p.append(f"{PAGE}:{n + off}: {xid} has a hand-typed status line; the include draws it from the file")
        found = {k: [i for k2, i in INCLUDE.findall(sec) if k2 == k] for k in ("customer-item", "customer-history")}
        for k, ids in found.items():
            if ids != [xid]:
                p.append(f"{PAGE}:{n + off}: {xid}'s section must hold exactly one {{% include {k}.html id=\"{xid}\" %}}")

    for xid, x in items.items():
        if x.get("kind") == "notice" and xid not in heads:
            p.append(f"{PAGE}: {xid} has no heading '### {xid}: {x.get('title')} {{#{xid.lower()}}}'")
    for k, xid in INCLUDE.findall(body):
        if xid not in items:
            p.append(f"{PAGE}: an include names {xid!r}, which is not in {DATA}")

    for marker, what in (('where: "kind", "notice"', "the notices table"), ('where: "kind", "known-issue"', "the known issues table"),
                         ("cc.history", "the item history")):
        if marker not in body:
            p.append(f"{PAGE}: {what} is no longer drawn from site.data.customers ({marker} not found)")

    for s in summary_items(front):
        p += summary_problems(items, s)
    return p


WORDS = sorted({w for k in STATUS for w in STATUS[k]}, key=len, reverse=True)
BOLD_STATUS = re.compile(r"\*\*(" + "|".join(re.escape(w) for w in WORDS) + r")\*\*")
COUNT_STATUS = re.compile(r"\b(\d+) \*\*(" + "|".join(re.escape(w) for w in WORDS) + r")\*\*")


def summary_problems(items, s):
    """Each part of a summary line, from one number (or range) to the next, is held to the file. A single number's part
    must bold exactly that item's status word. A range "KI-001 to KI-009" must end at the newest number of its kind, and
    its part must give a count before each bolded status word ("3 **in progress** and 6 **open**") that equals the file's
    counts for the items in the range, no word missing and none extra."""
    p, marks, pos = [], [], 0
    for m in ID_RANGE.finditer(s):
        marks.append((m.start(), m.end(), "range", m.groups()))
    taken = [(a, b) for a, b, _, _ in marks]
    for m in re.finditer(r"\b(?:SN|KI)-\d{3}\b", s):
        if not any(a <= m.start() < b for a, b in taken):
            marks.append((m.start(), m.end(), "one", m.group(0)))
    marks.sort()
    for i, (a, b, what, val) in enumerate(marks):
        part = s[b:marks[i + 1][0] if i + 1 < len(marks) else len(s)]
        if what == "one":
            x = items.get(val)
            if not x:
                continue
            said = set(BOLD_STATUS.findall(part))
            if said != {x.get("status")}:
                p.append(f"{PAGE}: the summary says {val} is {', '.join(sorted(said)) or 'nothing in bold'}; "
                         f"the file says '{x.get('status')}' (bold exactly that word after the number): {s[:80]!r}...")
            continue
        lo, hi = val
        if lo[:2] != hi[:2]:
            p.append(f"{PAGE}: the summary range {lo} to {hi} mixes two kinds")
            continue
        newest = max((k for k in items if k.startswith(lo[:2])), default=None)
        if hi != newest:
            p.append(f"{PAGE}: the summary range {lo} to {hi} stops before {newest}, the newest {lo[:2]}-nnn; "
                     f"bring the line up to date")
        want = {}
        for n in range(int(lo[3:]), int(hi[3:]) + 1):
            x = items.get(f"{lo[:2]}-{n:03d}")
            if x:
                want[x.get("status")] = want.get(x.get("status"), 0) + 1
        said = {}
        for c, w in COUNT_STATUS.findall(part):
            said[w] = said.get(w, 0) + int(c)
        if said != want or len(BOLD_STATUS.findall(part)) != len(COUNT_STATUS.findall(part)):
            fmt = lambda c: ", ".join(f"{v} {k}" for k, v in sorted(c.items())) or "no counts"
            p.append(f"{PAGE}: the summary counts {lo} to {hi} as {fmt(said)}; the file has {fmt(want)} "
                     f"(write each as 'N **status**'): {s[:80]!r}...")
    return p


# ------------------------------------------------------------------ labels and issue templates

def label_names(text):
    return set(re.findall(r'^  - name: "([^"]+)"\s*$', text, re.M))


def check_github(d, root):
    p = []
    lp = os.path.join(root, LABELS)
    if not os.path.isfile(lp):
        return [f"{LABELS} is missing; the tracking issues' labels are kept there"]
    try:
        lab = parse(read(root, LABELS), LABELS)
    except Fail as e:
        return [str(e)]
    names = set()
    for i, x in enumerate(lab.get("labels") or [], 1):
        if set(x) != {"name", "color", "description"}:
            p.append(f"{LABELS}: label {i} must have exactly name, color and description")
        if not re.match(r"^[0-9a-f]{6}$", str(x.get("color", ""))):
            p.append(f"{LABELS}: label {i}: color must be six lower-case hex digits")
        if x.get("name") in names:
            p.append(f"{LABELS}: label {x.get('name')!r} appears twice")
        names.add(x.get("name"))
    need = set(COMMON_LABELS) | set(KIND_LABEL.values()) | {status_label(s) for k in STATUS for s in STATUS[k]}
    for n in sorted(need - names):
        p.append(f"{LABELS}: has no label {n!r}, which the items or the forms use")

    cfg = os.path.join(root, TEMPLATES, "config.yml")
    if not os.path.isfile(cfg):
        p.append(f"{TEMPLATES}/config.yml is missing")
    else:
        c = read(root, f"{TEMPLATES}/config.yml")
        if not re.search(r"^blank_issues_enabled: false\s*$", c, re.M):
            p.append(f"{TEMPLATES}/config.yml must say blank_issues_enabled: false, so every issue starts from a form")
        if f"https://github.com/{d.get('repo')}/security/advisories/new" not in c:
            p.append(f"{TEMPLATES}/config.yml has lost the link to the private security route")
    forms = [f for f in sorted(os.listdir(os.path.join(root, TEMPLATES))) if f.endswith(".yml") and f != "config.yml"] \
        if os.path.isdir(os.path.join(root, TEMPLATES)) else []
    if not forms:
        p.append(f"{TEMPLATES}: no issue form")
    for f in forms:
        t = read(root, f"{TEMPLATES}/{f}")
        for n in re.findall(r'"([a-z0-9:-]+)"', (re.search(r"^labels: \[(.*)\]\s*$", t, re.M) or [None, ""])[1]):
            if n not in names:
                p.append(f"{TEMPLATES}/{f}: uses label {n!r}, which {LABELS} does not have")
        if "SECURITY.md" not in t or "security/advisories/new" not in t:
            p.append(f"{TEMPLATES}/{f}: must warn, at the top, not to post security details, and link the private route")
        box = re.search(r"^  - type: checkboxes\n    id: not-security\n(.*?)(?=^  - type:|\Z)", t, re.M | re.S)
        if not box or not re.search(r"^\s+required: true\s*$", box.group(1), re.M):
            p.append(f"{TEMPLATES}/{f}: must ask for the required 'not-security' checkbox, so no one files it without "
                     f"reading the warning")
    return p


def check(root, today, against_ref=None):
    try:
        d = load(root)
    except (Fail, OSError) as e:
        return [str(e)]
    p = validate(d, today)
    try:
        p += check_page(d, read(root, PAGE))
    except OSError as e:
        p.append(str(e))
    p += check_github(d, root)
    if against_ref:
        r = subprocess.run(["git", "-C", root, "show", f"{against_ref}:{DATA}"], capture_output=True, text=True)
        if r.returncode == 0:
            p += against(d, r.stdout, against_ref)
        elif "exists on disk, but not in" in r.stderr or "does not exist in" in r.stderr:
            pass  # the file is new since that ref: nothing to compare
        else:
            p.append(f"--against {against_ref}: git could not read the file there: {r.stderr.strip()}")
    return p


# ------------------------------------------------------------------ the tracking issues

def labels_for(x):
    return ["customers-corner", KIND_LABEL[x["kind"]], status_label(x["status"])]


def squash(s):
    return re.sub(r"\s+", " ", s or "").strip()


def issue_problems(d, x, i, comments):
    """One item against its issue, as the API returns it (i) and its comments' bodies: pure, so the self-test can plant
    faults without a network."""
    p, tag = [], f"{x['id']}: issue #{x['issue']}"
    if "pull_request" in i:
        p.append(f"{x['id']}: #{x['issue']} is a pull request, not an issue")
    want = f"[{x['id']}] {x['title']}"
    if i.get("title") != want:
        p.append(f"{tag} is titled {i.get('title')!r}, want {want!r}")
    state = "closed" if x["status"] in CLOSED else "open"
    if i.get("state") != state:
        p.append(f"{tag} is {i.get('state')}, but the item is '{x['status']}', so it should be {state}")
    if i.get("locked") is not True:
        p.append(f"{tag} is not locked; lock it (gh issue lock {x['issue']}) so only the owner comments")
    have = {lb["name"] for lb in i.get("labels", [])}
    for lb in labels_for(x):
        if lb not in have:
            p.append(f"{tag} lacks the label {lb}")
    for lb in sorted(have):
        if lb.startswith("status:") and lb != status_label(x["status"]):
            p.append(f"{tag} carries {lb}, but the item is '{x['status']}'")
    said = squash(" ".join([i.get("body") or ""] + list(comments)))
    for h in d["history"]:
        if h["id"] != x["id"]:
            continue
        line = f"{h['date']}: {h['text']}"
        if squash(line) not in said and squash(absolute(line)) not in said:
            p.append(f"{tag} lacks the dated line of {h['date']} in its body or a comment; post it: {line[:60]!r}...")
    return p


def online(root):
    d = load(root)
    p, n = [], 0
    for x in d["items"]:
        if x.get("issue") is None:
            continue
        n += 1
        r = subprocess.run(["gh", "api", f"repos/{d['repo']}/issues/{x['issue']}"], capture_output=True, text=True)
        c = subprocess.run(["gh", "api", "--paginate", f"repos/{d['repo']}/issues/{x['issue']}/comments",
                            "--jq", ".[] | .body"], capture_output=True, text=True)
        if r.returncode != 0 or c.returncode != 0:
            p.append(f"{x['id']}: gh could not read issue #{x['issue']} or its comments: {(r.stderr or c.stderr).strip()}")
            continue
        p += issue_problems(d, x, json.loads(r.stdout), [c.stdout])
    missing = [x["id"] for x in d["items"] if x.get("issue") is None]
    return p, n, missing


def absolute(md):
    """Links as the page writes them (page.html, #anchor) made absolute, so they work inside an issue."""
    md = re.sub(r"\]\(#", "](" + PAGE_URL + "#", md)
    return re.sub(r"\]\((?!https?://)([a-z0-9-]+\.html)", lambda m: "](" + SITE + m.group(1), md)


def unwrap(md):
    """Join the page's hard-wrapped lines: an issue renders every newline as a line break, a page does not."""
    out = []
    for block in md.split("\n\n"):
        lines = block.split("\n")
        if lines[0].startswith("|"):
            out.append(block)
            continue
        joined = []
        for line in lines:
            if joined and not line.startswith(("- ", "#")):
                joined[-1] += " " + line.strip()
            else:
                joined.append(line)
        out.append("\n".join(joined))
    return "\n\n".join(out)


def status_line(d, x):
    s = (f"**{x['id']}. Status: {x['status']}.** Opened {x['opened']}, last update {x['updated']}. "
         f"Next update: {x['next_update']}.")
    return s


def history_lines(d, xid):
    return "\n".join(f"- {h['date']}: {h['text']}" for h in d["history"] if h["id"] == xid)


def draft(d, page, x):
    _, body = front_and_body(page)
    anchor = f"{PAGE_URL}#{x['id'].lower()}"
    head = (f"This issue follows **{x['id']}** on the Customers' corner: {anchor}\n\n"
            f"The page is the record. This issue repeats what the page says and no more, gets a comment from the owner "
            f"for each dated line the item gets there, and is closed when the item is closed. Subscribe to it to be told "
            f"of each change.\n\n"
            f"Comments are locked, so only the owner posts here. A question goes in the Question form: "
            f"https://github.com/{d['repo']}/issues/new/choose. A security problem goes only through the private route "
            f"in https://github.com/{d['repo']}/blob/main/SECURITY.md.\n")
    if x["kind"] == "notice":
        sec = next(s for _, line, s in sections(body) if line.startswith(f"### {x['id']}:"))
        sec = INCLUDE.sub(lambda m: status_line(d, x) if m.group(1) == "customer-item" else "", sec)
        text = unwrap(re.sub(r"\n{3,}", "\n\n", sec).strip())
        main = (f"## {x['title']}\n\n**Affects:** {x['affects']}. **What you should do:** {x['action']}.\n\n{text}\n\n"
                f"## Dated lines\n\n{history_lines(d, x['id'])}\n")
    else:
        main = (f"## {x['title']}\n\n{status_line(d, x)}\n\n"
                f"- **Effect:** {x['effect']}.\n- **Workaround:** {x['workaround']}.\n- **Plan:** {x['plan']}.\n"
                f"- **Source last read:** {x['read']}.\n\n## Dated lines\n\n{history_lines(d, x['id'])}\n")
    body_md = absolute(head + "\n" + main)
    return f"title: [{x['id']}] {x['title']}\nlabels: {', '.join(labels_for(x))}\nlock: true\n---\n{body_md}"


def write_drafts(root, out):
    d = load(root)
    page = read(root, PAGE)
    os.makedirs(out, exist_ok=True)
    for x in d["items"]:
        with open(os.path.join(out, f"{x['id']}.md"), "w", encoding="utf-8") as fh:
            fh.write(draft(d, page, x))
    return [x["id"] for x in d["items"]]


# ------------------------------------------------------------------ proof that the check can fail

def self_test():
    real = ROOT
    d = load(real)
    today = max(dt.date.fromisoformat(h["date"]) for h in d["history"])
    base = check(real, today)
    if base:
        sys.exit("self-test: the real tree does not pass, so no planted fault can be judged:\n  " + "\n  ".join(base))
    files = [DATA, PAGE, LABELS] + [f"{TEMPLATES}/{f}" for f in os.listdir(os.path.join(real, TEMPLATES))]
    n = 0

    def case(label, edits, want, when=None):
        nonlocal n
        with tempfile.TemporaryDirectory() as tmp:
            for rel in files:
                os.makedirs(os.path.join(tmp, os.path.dirname(rel)), exist_ok=True)
                shutil.copy(os.path.join(real, rel), os.path.join(tmp, rel))
            for rel, old, new in edits:
                pth = os.path.join(tmp, rel)
                t = read(tmp, rel)
                if old not in t:
                    sys.exit(f"self-test: {old!r} is not in {rel}, the planted fault would change nothing")
                with open(pth, "w", encoding="utf-8") as fh:
                    fh.write(t.replace(old, new, 1))
            got = check(tmp, when or today)
            if not any(want in g for g in got):
                sys.exit(f"self-test FAILED: '{label}' was not refused with '{want}'; got: {got}")
            n += 1

    case("a number used twice", [(DATA, 'id: "KI-002"', 'id: "KI-001"')], "appears twice")
    case("a skipped number", [(DATA, 'id: "KI-009"', 'id: "KI-010"')], "expected KI-009 here")
    case("a malformed number", [(DATA, 'id: "KI-003"', 'id: "KI-03"')], "malformed")
    case("a notice numbered as a known issue", [(DATA, 'id: "SN-002"\n    kind: "notice"', 'id: "SN-002"\n    kind: "known-issue"')],
         "is numbered KI-nnn")
    case("a status word that is not defined", [(DATA, 'status: "open"', 'status: "done"')], "is not a status word")
    case("a known-issue word on a notice", [(DATA, 'status: "planned"', 'status: "open"')], "is not a status word of a notice")
    case("tracking live with an item untracked", [(DATA, "issue: 52", "issue: null")], "has no tracking issue")
    case("two items on one issue", [(DATA, 'issue: 52', 'issue: 7'), (DATA, 'issue: 53', 'issue: 7')], "also SN-001's")
    case("an issue that is not a number", [(DATA, 'issue: 52', 'issue: "7"')], "positive whole number")
    case("a stray key", [(DATA, '    action: "Nothing"', '    action: "Nothing"\n    owner: "x"')], "is not a field of a notice")
    case("an unquoted string", [(DATA, 'status: "planned"', "status: planned")], "is not a whole number")
    case("a field that splits the table", [(DATA, 'workaround: "None"', 'workaround: "None | maybe"')], "would split")
    case("a date in the future", [], "is in the future", when=today - dt.timedelta(days=1))
    case("updated not the newest history line", [(DATA, 'updated: "2026-12-07"', 'updated: "2026-12-06"')], "newest history line")
    case("a history line for no item", [(DATA, 'id: "KI-009"\n    date:', 'id: "KI-099"\n    date:')], "names an item the file does not have")
    case("history out of order", [(DATA, 'id: "SN-001"\n    date: "2026-12-07"', 'id: "SN-001"\n    date: "2026-12-05"')],
         "before the line above")
    case("a notice without its heading", [(PAGE, "### SN-002: Post-quantum readiness review {#sn-002}", "### Post-quantum readiness review")],
         "SN-002 has no heading")
    case("a heading whose title drifted", [(PAGE, "### SN-002: Post-quantum readiness review", "### SN-002: Post-quantum review")],
         "heading says")
    case("an anchor that changed", [(PAGE, "{#sn-002}", "{#pq-review}")], "must be #sn-002")
    case("a number on the page the file does not have", [(PAGE, "## Item history\n", "## Item history\n\nSee KI-010.\n")],
         "names KI-010, which is not in")
    case("a malformed number on the page", [(PAGE, "## Item history\n", "## Item history\n\nSee KI-10.\n")], "not a well-formed number")
    case("a hand-typed status line", [(PAGE, '{% include customer-item.html id="SN-002" %}', "**Status: planned.**")],
         "hand-typed status line")
    case("a notice without its history", [(PAGE, '{% include customer-history.html id="SN-001" %}', "")],
         "exactly one {% include customer-history.html")
    case("a table typed by hand", [(PAGE, 'where: "kind", "known-issue"', 'where: "kind", "issue"')], "known issues table")
    case("a summary whose status drifted", [(PAGE, "SN-002, a post-quantum readiness review (2026-12-07), **planned**",
                                             "SN-002, a post-quantum readiness review (2026-12-07), **fixed**")], "the summary says SN-002")
    # A status changed in the file alone, the summary left as it was: the word sits elsewhere on the same line, so only
    # holding each number's own part of the line to the file catches it.
    case("a notice's status changed in the file, not the summary", [(DATA, 'status: "planned"', 'status: "in progress"')],
         "the summary says SN-002 is planned")
    case("a known issue's status changed in the file, not the summary's counts", [(DATA, 'status: "open"', 'status: "in progress"')],
         "the summary counts KI-001 to KI-009")
    case("a summary range that stops short", [(PAGE, "KI-001 to KI-009", "KI-001 to KI-008")], "stops before KI-009")
    case("a form without the required checkbox", [(f"{TEMPLATES}/question.yml", "id: not-security", "id: ack")],
         "'not-security' checkbox")
    case("a missing status label", [(LABELS, '  - name: "status:accepted"', '  - name: "status:closed"')],
         "has no label 'status:accepted'")
    case("blank issues allowed", [(f"{TEMPLATES}/config.yml", "blank_issues_enabled: false", "blank_issues_enabled: true")],
         "blank_issues_enabled: false")
    case("a form without the security warning", [(f"{TEMPLATES}/report-a-problem.yml", "security/advisories/new", "issues")],
         "must warn")

    gone = against(d, read(real, DATA), "base")
    if gone:
        sys.exit(f"self-test FAILED: the file compared with itself is refused: {gone}")
    less = {**d, "items": [x for x in d["items"] if x["id"] != "KI-009"]}
    if not any("KI-009 is in base but gone" in g for g in against(less, read(real, DATA), "base")):
        sys.exit("self-test FAILED: a removed item was not refused by --against")
    n += 1
    reused = {**d, "items": [{**x, "opened": "2026-12-08"} if x["id"] == "KI-009" else x for x in d["items"]]}
    if not any("KI-009 was a known-issue opened" in g for g in against(reused, read(real, DATA), "base")):
        sys.exit("self-test FAILED: a number reused for a new item was not refused by --against")
    n += 1
    cut = {**d, "history": d["history"][:-1]}
    if not any("is changed or gone here" in g for g in against(cut, read(real, DATA), "base")):
        sys.exit("self-test FAILED: a removed history line was not refused by --against")
    n += 1

    # --online, without a network: an issue as the API would return it, then one fault at a time.
    x = next(i for i in d["items"] if i["id"] == "SN-001")
    x = {**x, "issue": 1, "status": "in progress"}  # set here, so the test holds whatever the item's real status is
    good = {"title": f"[SN-001] {x['title']}", "state": "open", "locked": True, "labels": [{"name": lb} for lb in labels_for(x)],
            "body": "\n".join(f"- {h['date']}: {h['text']}" for h in d["history"] if h["id"] == "SN-001")}
    if issue_problems(d, x, good, []):
        sys.exit(f"self-test FAILED: a correct issue is refused: {issue_problems(d, x, good, [])}")
    for label, bad, want in (("an unlocked issue", {**good, "locked": False}, "is not locked"),
                             ("an issue missing a dated line", {**good, "body": good["body"].split("\n")[0]}, "lacks the dated line"),
                             ("a closed issue for an open item", {**good, "state": "closed"}, "should be open"),
                             ("a title without the number", {**good, "title": x["title"]}, "want '[SN-001]")):
        if not any(want in g for g in issue_problems(d, x, bad, [])):
            sys.exit(f"self-test FAILED: '{label}' was not refused with '{want}'")
        n += 1
    if not any("should be closed" in g for g in issue_problems(d, {**x, "status": "fixed"}, good, [])):
        sys.exit("self-test FAILED: an open issue for a fixed item was not refused")
    n += 1
    if issue_problems(d, x, {**good, "body": ""}, [good["body"]]):
        sys.exit("self-test FAILED: dated lines posted as comments are not found")
    print(f"ok: check-customers.py self-test, {n} planted faults each refused")


def main(argv):
    try:
        if argv[:1] == ["--self-test"]:
            self_test()
            return 0
        if argv[:1] == ["--check"]:
            today = dt.date.today()
            if "--today" in argv:
                today = dt.date.fromisoformat(argv[argv.index("--today") + 1])
            ref = argv[argv.index("--against") + 1] if "--against" in argv else None
            # The guard runs from the tree it checks, which may be a scratch copy (test-guard.sh), so the current
            # directory is the root, as for build-progress.py and build-now.py.
            root = os.getcwd()
            problems = check(root, today, ref)
            if problems:
                print("\n".join(problems))
                return 1
            d = load(root)
            tracked = sum(1 for x in d["items"] if x.get("issue") is not None)
            print(f"ok: {len(d['items'])} items numbered and in step with the page; {tracked} tracked; "
                  f"tracking_live: {str(d['tracking_live']).lower()}")
            return 0
        if argv[:1] == ["--online"]:
            if not shutil.which("gh"):
                sys.exit("check-customers: --online needs the gh command line, logged in")
            problems, n, missing = online(os.getcwd())
            if problems:
                print("\n".join(problems))
                return 1
            print(f"ok: {n} tracking issues agree with {DATA}" + (f"; not tracked yet: {', '.join(missing)}" if missing else ""))
            return 0
        if argv[:1] == ["--drafts"] and len(argv) == 2:
            ids = write_drafts(os.getcwd(), argv[1])
            print(f"wrote {len(ids)} drafts to {argv[1]}: {', '.join(ids)}")
            return 0
    except Fail as e:
        sys.exit(f"check-customers: {e}")
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
