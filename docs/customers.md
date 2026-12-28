---
title: "Customers' corner"
description: "Security notices, known issues with their fix plans, how updates arrive, and how to report a problem, for anyone who uses what the platform builds. There are no customers yet."
tldr_what: "The page for anyone who uses what this platform builds: dated security notices, known issues with their fix plans, how updates arrive, and how to report a problem. There are no customers yet; the page exists so the answers are ready when the first one comes."
tldr_why: "Customers ask the same things: is my data safe, what is broken and when is it fixed, what should I update, and who do I tell. Here each answer is dated and says planned, in progress or fixed, like the rest of the site."
tldr_use: "A pattern for a customer page started before the first customer: numbered notices and known issues, each with a status word and a next-update date, drawn from one checked data file, and no detail of an open weakness."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** started 2026-12-07, before there are any customers. No app is released; Warn, Loc8 and Talk are used by their owner only, and none is end-to-end encrypted yet. Each security notice (SN-nnn) and known issue (KI-nnn) has a number that is never reused, a status word and a dated history, drawn from one data file a check holds to the page."
  - "**Notices:** SN-002, a post-quantum readiness review (2026-12-07), **planned**, nothing for anyone to do; SN-001, High-severity findings in a TLS library inside internal tools (2026-12-06), **fixed**: two of our images since 2026-12-06 and a third component since 2026-12-17, confirmed by a scan of everything that runs on 2026-12-22."
  - "**Known issues,** KI-001 to KI-009, 3 **in progress** and 6 **open**: losing one machine can still stop an app for a while, a database failover took about 74 s against a 30 s target, only the newest backup is shown to restore, alerts reach a chat channel and page nobody, and the off-site backup copy is untested. Each has its plan and a link."
  - "**Updates:** every image of ours is scanned before it is signed, our images pinned to one exact build are scanned again every day, and so is every running image since 2026-12-15 (weekly before); a fixed High or Critical finding fails unless a dated loan accepts it. Recent upgrades were rehearsed on a test cluster first. No response time or certification is promised."
  - "**Following and reporting:** each item has a public issue titled with its number, comments locked so only the owner posts (since 2026-12-07). Following an issue or using a form needs a free account where the repository is hosted. A problem with a known issue or the site goes in a public form; a security problem, or anything about a security notice, only through the private route its security policy names."
---

# Customers' corner

{% include tldr.html %}

{% include in-short.html %}

*Started 2026-12-07. Every notice and issue below has a number, a date and one status word. A notice is **planned**,
**in progress**, **fixed** or **no action needed**; a known issue is **open**, **in progress**, **fixed** or
**accepted** (closed without a fix, with the reason in its history). Nothing here
names a machine, an address, a key or an exact software version, on purpose, and an open weakness is described only by
its effect and its plan.*

## What this page is

There are no customers yet. No app on the platform is released and none is in an app store. Warn, Loc8 and Talk run for one
user, their owner, on two phones, at home and away ([the apps](apps.html), read 2026-12-28). The point of the platform is to make an app and
keep it running for years. When that app has users, they will want to know what is wrong, what is being done about it,
and what they should do. This page is where that goes, so it is in place before anyone asks.

What goes here: security notices, known issues with their fix plans, how updates reach the platform, and how to report a
problem. What does not: anything that would help someone attack the platform. An open weakness appears only as its
effect and its plan, or not at all until it is fixed. Where a full account exists elsewhere on the site, this page links
to it instead of repeating it.

**How often it is reviewed.** When a notice is added or changes status. Apart from that, the site's own guard fails the
build if this page's summary has not been checked again within 45 days, or its body within 60, so it cannot quietly go
stale.

## Who can see your data

As of 2026-12-28, with one user, the owner:

- **None of the apps is end-to-end encrypted yet.** The server can read messages and positions. For Talk the encryption is planned, and nobody else gets in
  before it is there.
- **An admin page for support** cannot be opened yet. It will never show messages or places ([its limits](apps.html#one-admin-page-and-what-it-cannot-see)).
- **What is kept, for how long, and what goes when you delete your account** is on [Compliance](compliance.html), app by app, with what is missing.

## Numbers, and how to follow an item

Each item has a number of its own: **SN-001**, SN-002 and on for security notices, **KI-001**, KI-002 and on for known
issues, in the order they were added. A number is never reused or changed. An item is never taken off the page: when it
is fixed or closed it keeps its number and its row, with the closing status word. Each number is also a link that stays
the same, for example [customers.html#sn-001](#sn-001), so it can be quoted in a report or a message.

The tables, each notice's status line and the [item history](#item-history) are drawn from
[one data file](https://github.com/schultzzznet/schultzzznet/blob/main/docs/_data/customers.yml). A check in the site's
guard fails the build when a number is malformed, repeated or skipped, when an item on the page is not in the file or
the other way round, or when a status word is not one of the words above.

**Following an item.** Each item has an issue in
[the public repository](https://github.com/schultzzznet/schultzzznet/issues), titled with its number, for example
"[SN-001] High-severity findings in a TLS library inside internal tools". Its labels give its kind and its status, the
owner posts each of the item's dated lines there as a comment, and it is closed when the item is. A check run by hand
before and after each update fails when an issue lacks one of the item's dated lines, or has the wrong title, status or
state. Comments are locked, so only the owner posts there and the issue repeats what this page says and no more; this
page stays the record. A question goes in the *Question* form (see [below](#reporting-a-problem)). Subscribing to an
issue, to be told of each change, needs a free account where the repository is hosted; without one, watch this page.
Since 2026-12-07 every item has its tracking issue, and each number below links it.

## Security notices

Newest first. "Next update" says when the notice gets its next dated line. Where it gives a date, that date is the
page's 45-day re-check limit (see above), which the site's guard enforces for the page as a whole, not for each notice.

{% assign cc = site.data.customers %}
{% assign notices = cc.items | where: "kind", "notice" | reverse %}
| No. | Date | Notice | Status | Affects | What you should do | Next update |
|---|---|---|---|---|---|---|
{% for x in notices %}| [{{ x.id }}](#{{ x.id | downcase }}){% if x.issue %} ([issue #{{ x.issue }}](https://github.com/{{ cc.repo }}/issues/{{ x.issue }})){% endif %} | {{ x.opened }} | [{{ x.title }}](#{{ x.id | downcase }}) | {{ x.status }} | {{ x.affects }} | {{ x.action }} | {{ x.next_update }} |
{% endfor %}

### SN-002: Post-quantum readiness review {#sn-002}

{% include customer-item.html id="SN-002" %}

Not started. What you should do: nothing.

**Why now.** A large enough quantum computer would break the public-key methods most of the internet uses today, the
ones this platform uses included. None is known to exist. Two things changed in early December 2026: on 2026-12-03
OpenSSH's development tree made a different key type (ECDSA P-384) the default for new keys and put a hybrid
post-quantum signature first, and a US government advisory of 2026-12-01 left EdDSA, the family of the Ed25519 keys used
here for logins, out of its approved suites. No break of Ed25519, or of X25519 (the key exchange behind the encrypted
secrets), has been published (read 2026-12-07, from secondary sources). Existing keys keep working.

**Where the risk sits, highest first.** What a future break could still harm comes first.

| Risk and what will be done | Why it ranks here | Status |
|---|---|---|
| Secrets kept encrypted in git. They are encrypted with a method based on X25519, and git keeps every old copy. A post-quantum hybrid recipient is added beside the present one if the tooling allows it, and a restore from it is shown before the old key goes. | Data stored now could be decrypted later, so this is the highest risk. | planned |
| The key exchange each link really uses is recorded, in a dated record. The workstation's SSH already uses a hybrid post-quantum key exchange by default (read 2026-12-07); what the other machines negotiate has not been read. | A link's recorded traffic could be decrypted later too. | planned |
| Login keys move off Ed25519 one machine at a time, through the same configuration tooling that manages the machines. The old key stays until the new one is shown working. | A login key matters only at the moment of login, so a later break cannot replay an old session. Lowest of the three. | planned |

The order of work is not the order of risk. The review starts with an inventory: every key and what uses it, and the
key exchange each link negotiates, recorded with dates; a key nothing needs any more is retired. Then the secrets, then
the login keys. This notice gets a dated line as each step is done. The review starts after the current work queue. It
is not urgent: nothing is known to be broken.

{% include customer-history.html id="SN-002" %}

### SN-001: High-severity findings in a TLS library inside internal tools {#sn-001}

{% include customer-item.html id="SN-001" %}

Fixed on 2026-12-17 and confirmed by a scan on 2026-12-22. What you should do: nothing.

**What happened.** The scans described [below](#how-the-platform-itself-is-kept-up-to-date) found High-severity
findings that already had a fix in the TLS library (the code that encrypts network connections) inside two of the
platform's own internal images: the image scanner itself, and a read-only view of the delivery line. Neither is an app a
user runs. The daily rescan of the running images failed on them on 2026-12-05 and 2026-12-06, and the weekly scan of
everything that runs failed on 2026-12-06.

**What was done.** On 2026-12-05 both images were rebuilt with the fixed library. The base image they start from did not
carry the fix yet, so their build files upgrade the library on top of it; that upgrade is to be dropped once the base
image ships the fix. On 2026-12-06 the rebuilt, signed images replaced the ones that ran.

**The third component.** One more internal component ran a vendor's base image unchanged, with nothing built on top, so
it had to wait for that base image. The vendor shipped the fix, and the component has run it since 2026-12-17. It was
neither an app a user runs nor reachable from the internet.

**How we know.** The daily rescan of our running images passed on 2026-12-07, the first time after the fix. The scan of
every running image on 2026-12-22 no longer finds the flaw in any of the three.

**What this notice does not cover.** Images made by other vendors, which the platform runs as they come. They get a fix
when their vendors ship it, and the daily scan's list drives the next updates ([below](#how-the-platform-itself-is-kept-up-to-date)).

{% include customer-history.html id="SN-001" %}

## Known issues and fix plans

Problems that would affect a user, once there are users: availability, data and correctness. A fixed or accepted
issue stays in the table, with that status word. Each is stated
briefly, the effect a user would see first and the technical detail after it; the link goes to the page with the
detail and the evidence. Dates inside a row are when something happened; the Read column is when the row's source was
last read. The list is in the order the issues were added.

{% assign issues = cc.items | where: "kind", "known-issue" %}
| No. | Issue | Effect | Workaround | Plan | Status | Next update | Read |
|---|---|---|---|---|---|---|---|
{% for x in issues %}| <a id="{{ x.id | downcase }}" href="#{{ x.id | downcase }}">{{ x.id }}</a>{% if x.issue %} ([issue #{{ x.issue }}](https://github.com/{{ cc.repo }}/issues/{{ x.issue }})){% endif %} | {{ x.title }} | {{ x.effect }} | {{ x.workaround }} | {{ x.plan }} | {{ x.status }} | {{ x.next_update }} | {{ x.read }} |
{% endfor %}

## Patching and updates

### How the platform itself is kept up to date

Each line says how far it goes and when it was read.

- **Every image of ours is scanned before it is signed** (since 2026-11-13). The scan fails on any High or Critical
  finding that has a fix, unless a triage file in git accepts it. An entry there is a loan, not a decision: it names
  the finding and the image, gives a reason, and expires within 90 days, after which it fails the check again. A
  finding with a fix that is known to be exploited fails at any severity, unless a dated loan accepts it.
- **Every image of ours that runs is scanned again every day,** with that day's vulnerability database, and its
  signature is checked again, so a flaw published after an image was built shows up the next day. **Every image that
  runs,** vendor images included, is scanned in the cluster every day since 2026-12-15 (once a week before). Both scans found real problems on their first
  runs, on 2026-11-29; the fixable ones were fixed the same day ([one of them in full](near-miss.html)). A vendor image's High or Critical
  finding without a known exploit does not fail that scan; it goes into a ranked list that drives the next update.
- **Dependency updates** arrive as pull requests from Renovate, an update bot, and pass the same checks as any change.
  Since 2026-11-28 patch and digest updates of ordinary dependencies are set to merge themselves, after a three-day wait
  and only once every check is green. For digests, which are rebuilt base images, that did not work until 2026-12-28: they waited for a person ([what was wrong](lessons.html#20-a-rule-that-was-on-and-never-acted)). Security tools, platform infrastructure such as the database and the login
  service, monitoring (except patches of the dashboard, log and trace services since 2026-12-15), the machines' own pins and anything the owner approves never merge themselves; they wait for
  the owner. Security updates are not held back by the schedule, which is every night since 2026-12-15
  (weekly before). The platform's own images are rebuilt and
  re-pinned by the signed delivery pipeline, not by Renovate. The first Renovate update was merged on 2026-12-07, by
  hand; the first one merged itself on 2026-12-08, the first rebuilt image on 2026-12-28. The rule is to go up a version: a pin needs a
  stated reason and an expiry ([How we work](how-we-work.html)).
- **Vendor images** may run only from a closed list, each fixed to one exact build. Their vendors' signatures are
  checked when they are admitted since 2026-12-03. A failed check is only reported so far; refusing the image is the next step
  ([DevSecOps](devsecops.html)).
- **Upgrades are rehearsed before they run live, more and more.** The Kubernetes minor upgrade of 2026-11-18 was dry-run
  first; it went through in part, and a network policy gap showed after it. The edge router and the admission engine
  are installed and upgraded from git, each rehearsed on a test cluster first (2026-12-01), and the recent database
  changes were tried on a test cluster first (2026-12-02 and 2026-12-03). Since 2026-11-20 the rule is that a failure
  scenario is rehearsed on a simulated cluster before it runs live; the nightly suite on a cluster shaped like home is
  planned, not built ([How we work](how-we-work.html)). The order of work is
  build, then break, then upgrade: an upgrade runs only on a cluster that has survived losing a machine
  ([Progress](progress.html)).
- **Not there yet.** Updates of the cluster machines' operating systems on a fixed schedule are planned
  ([Compliance](compliance.html)).

### What users should do

No app is released yet, so today there is nothing to update. When one is:

- Keep the app updated from the store it came from. A fix to the app only reaches you through an update.
- Watch this page. A fixed security issue that affects a released app, a known issue a user would see, and any change
  that needs something from you (for example signing in again) will be posted here, with a date and what to do.
- There is no mailing list or feed. Subscribing to an item's issue gives a notification on each change, with a
  free account where the repository is hosted ([above](#numbers-and-how-to-follow-an-item)). Without an account, watch
  this page. The page's full history is in
  [the public repository](https://github.com/schultzzznet/schultzzznet/commits/main/docs/customers.md).

There is no promised response time, no support contract and no certification. This is a personal platform, and the
page says so rather than imply otherwise.

## Reporting a problem

- **A security problem**, such as something published on this site that should not be, a flaw in the published
  scripts or examples, or anything about a security notice (SN-nnn): [the security policy](https://github.com/schultzzznet/schultzzznet/blob/main/SECURITY.md) names a
  private way to report it (GitHub's private vulnerability reporting, with a fallback) and what to expect. Please do not
  open a public issue with the details. The platform the site describes is private and is not offered for testing.
- **Anything else**, such as something that does not work the way this site says, or a known issue (KI-nnn) you see
  in a way not listed here: the [*Report a problem*](https://github.com/schultzzznet/schultzzznet/issues/new/choose)
  form in the public repository asks what you used, what happened, what you expected, and when. Name the known issue's
  number if it is about one. A report is public: leave out anything personal and any security detail. The same page has
  a form for a question, one for an idea, one for a drawing for the robot, and the private security route. The forms need a free account where the repository is hosted;
  without one, email **support@schultzzz.net** (never with security details: those go to the private route). A report is read; no
  reply and no response time are promised.

## Item history

Every dated line of every item, newest first. The owner posts each line in the item's tracking issue
as a comment, and the hand-run check above fails when one is missing.

| Date | No. | What changed |
|---|---|---|
{% assign lines = cc.history | reverse %}{% for h in lines %}| {{ h.date }} | [{{ h.id }}](#{{ h.id | downcase }}) | {{ h.text }} |
{% endfor %}

## Questions other pages already answer

Each page carries its own dates and says what is proven and what is not.

| Question | Page |
|---|---|
| How is it secured, from a change to a running app? | [DevSecOps](devsecops.html): the security chain from commit to running pod, control by control, with what each control proves and what it does not. |
| What happens when a machine fails? | [High availability](reliability.html): which pieces survive losing a machine and which do not, with the drills that tested them. No uptime is claimed. |
| Are the numbers real? | [Status](status.html): figures read off the running platform by a script, with the method beside each one. A guard fails the build when they are more than three weeks old. |
| Where does the work stand? | [Progress](progress.html): the build order, the drills and the single points of failure, as counts on a stated day. |
| How are changes made, checked and recovered? | [How we work](how-we-work.html): how changes are made, checked, approved, broken on purpose and recovered, each marked proven, built, planned or open. |
| What about the law: GDPR, the EU Cyber Resilience Act, licences? | [Compliance](compliance.html): graded against a stated target in public, including where it falls short. It says for each app what goes when an account is deleted, what was seen working, and what is missing. |
| How is AI used, and what data may leave? | [Alerting and monitoring](aiops.html): the operations agent reads the platform and acts on nothing. Since 2026-12-07 the owner can ask a small hosted model for a second answer, one chosen question at a time; nothing is sent automatically. Before anything leaves, a filter in code replaces addresses and removes versions, and secrets, raw log lines and questions about login data never go out; the agent never reads the login service's logs. Hard caps hold the spend, and every call is logged. |
| How is AI used to build it? | [AI in development](ai-dev.html): AI-written changes walk through the same checks as anyone's, and merge only when the owner asks. |
