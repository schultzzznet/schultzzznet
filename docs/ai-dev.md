---
title: AI in development — the other half of the story
tldr_what: "How a frontier AI model is used as an engineering peer on every repository behind this site, including the words on it, and how that is kept honest. The AI-at-build-time half of the platform."
tldr_why: "It gets no exemption from the rules: its changes walk through the same checks as anyone's, and it merges only when the owner asks. On the first version an AI review called required had in fact run on none of 41 pull requests, and the page says so."
tldr_use: "Ground rules you can adopt for working with an AI coding agent: what it may and may never touch, why a second AI identity is not independent review, and where the effect on quality is still not measured."
reread: 2026-11-26
body_read: 2026-11-26
summary:
  - "**What it is:** a cloud model used as an engineering peer on every repository, including the words on this site. It gets one exemption from the rules: none. Its changes walk through the same checks as anyone's."
  - "**Who reviews, honestly (2026-11-26):** one human login authors and merges in the new platform repository, and the AI co-author trailer is on its commits. Required approvals are 0. A proposal routes review by risk, the owner on rules, secrets and anything live and a reviewer agent with its own identity on the rest; it is Proposed, and the reviewer identity does not exist."
  - "**What the rules say:** agents merge only when the owner asks, never with the admin override, and never change protection, rulesets, environments or secrets. A second AI identity would not be independent judgement."
  - "**How much is AI-assisted:** the effect on quality is still not measured. Old repository history (before 2026-11-10) is kept, dated, further down."
  - "**Local models (2026-12-21):** on one 32 GB desktop Mac, a 30B model solved every task of a hard repository test, as Claude Sonnet did, at about nine times the time. A faster 35B model missed 2 of 12. [The results](#local-models-against-a-cloud-model-on-our-kind-of-code-december-2026)."
  - "**The point of the page:** AI accelerates the work and verification is still the job."
---

{% assign s = site.data.stats %}
# AI in development, held to the same bar as AI in production

{% include tldr.html %}

{% include in-short.html %}

![review](https://img.shields.io/badge/PR%20review-no%20independent%20reviewer%20yet%20(2026--11--26)-orange?logo=github&logoColor=white)
![measured](https://img.shields.io/badge/effect%20on%20output-not%20yet%20measured%20(as%20of%202026--11--26)-orange)

[The run-time half of this story](aiops.md) — the **run-time edge** — is a small local
model. On V1.0 it had a narrow write path to the live cluster and a cloud model graded its posts once a day.
On the new platform it runs read-only since 2026-11-25: it answers questions and executes nothing, and the
grading is not built (2026-11-26). This is the other half, the
**development edge**: the cloud model used to *build* the estate in the first place — which
repository, which line, which architecture call. It gets exactly one exemption from the
rules below: none.

---

## Where it sits in the loop

Not a chat window on a second monitor. The model works from the editor and from a terminal
agent, against the same backlog and repository a human contributor would use. The loop it
sits in:

```mermaid
flowchart LR
  B["backlog item"] --> PR["pull request"]
  PR --> GATE["checks: tests, secret scan, signing"]
  GATE --> MERGE["merge"]
  MERGE --> ART["signed images, signed artifact"]
  ART --> FLUX["Flux pulls the published artifact built from Git"]
  FLUX --> ADM["admission checks the signature"]
  ADM --> HEALTH["health check, alerts to a chat channel"]
  HEALTH -.->|"by hand today"| B
```

The last arrow is dashed because it is not wired. Nothing turns a recurring anomaly into a
backlog item automatically; the author notices it and writes the item (2026-11-26). No issue-tracker link is
recorded in this loop on the new platform, and the old issue-tracker backlog was retired by the owner on 2026-11-22:
delivery is a pull request, the checks, signed images, and Flux applying the published artifact built from Git.
The artifact Flux pulls was itself unsigned on 2026-11-26; it is signed since 2026-12-08, and Flux checks that signature since 2026-12-13. Monitoring is built: it was merged on 2026-11-11, and alerts reach a
chat channel since 2026-11-16. Nothing pages a person, and nothing files an alert as a backlog item. *V1.0 (retired 2026-11-10):*
the loop also had an issue-tracker item, a code-quality server and auto-deploy for three apps.

**The rulebook the model reads first.** The platform repository (a new private repository
since 2026-11-05) carries an `AGENTS.md` of working agreements that every AI session reads
before it touches anything. One of them is: read the whole output. A filter that matches
nothing reads as a confident zero, and that has produced a false all-clear twice, so use a
command's own filters, or save the output and read it. (*V1.0:* this was called
Rule Zero and banned `head`, `tail` and `grep` outright.) Another is that a green status line
is a claim, not evidence. That is
checkable, which is more than can be said for a sentence about "governed connections".

---

## No exemption, and that is the whole design

A change proposed by the cloud model walks through [the same gate table](devsecops.md) as any
other: static analysis, secret scan, tests, signing. Nothing merges on the model's say-so.
It cannot be a shortcut past review, because it has no review powers to shortcut with.

"Same gates" is not "all green". On the new platform, first-party images are signed in CI and
signature enforcement is configured and Ready on the live cluster (checked 2026-11-11), and the running Warn image passes it. A refusal of an unsigned image was shown on a local test cluster on 2026-11-07, and on the home site on 2026-11-20: during a live upgrade of the admission engine an unsigned image of ours was sent 72 times and refused every time. The admission check reads new pods only; it does not judge running ones again (read 2026-11-22). How many running images verify:
not measured (2026-11-26). [The status page](status.md) shows what else is measurable. The rule is that
nothing is exempt, not that nothing is red.

### Who reviews, honestly

**New platform repository, measured 2026-11-11, with a recount on 2026-11-26.**

- **101 of 101 commits on the main branch carry the AI co-author trailer**, counted at the time of writing, 2026-11-11. The repository is six days old.
- **100 of those 101 commits carry a pull request number.** The one
  exception is the first commit, the charter. Whether branch protection is on was not checked for this page.
- **Recount, 2026-11-26:** 318 of 318 commits on the main branch carry the AI co-author trailer, all under the
  same human login, and 317 of them carry a pull request number.
- **Every commit is under one human login**, so git alone does not show whether the owner
  approved an important change. A bot or an agent committing under that login looks the same as the person.
- **The merge-approval scheme is a decision record, accepted on 2026-11-23** (owner approves important
  changes, a separate reviewer agent handles the rest). The reviewer identity does not exist, and
  required approvals are 0 per the decision record. Until that exists, the owner reads the important pull requests by hand;
  that is a practice, not something the repository enforces.
- **The agent working rules are stricter than that record.** An agent merges only when the owner has
  asked, never with the admin override, and never changes branch protection, rulesets, environments or
  secrets. Review by an agent would be a second identity, not independent judgement.
- **Dependency updates:** Renovate runs. Since the owner's decision of 2026-11-27, patches and digests merge themselves
  once every check is green, after a 3-day cooldown; everything else waits for the owner's tick. The first such merge
  was on 2026-12-08 (read 2026-12-13). *Update 2026-12-15:* more kinds merge themselves now ([how an update gets in](update.html)). *Update 2026-12-28:* a rebuilt image (a digest) did not until this day ([why](lessons.html#20-a-rule-that-was-on-and-never-acted)).

*V1.0 repository (retired 2026-11-10), kept as history.* This was a one-person repository, so the gate was CI, not a second human. One person read and
pushed every change and was accountable for it. **That changed on 2026-10-18, in form but not in
substance.** Until then almost nothing went through a pull request (3 merge commits in the history,
and an outside review on 2026-10-14 counted 303 of 323 recent commits straight to the main
branch). Since then the practice is pull requests: 112 of the 133 commits made between
2026-10-18 and 2026-10-27 carry a pull request number (27 of the 133 are bots). They are
merged by the person who wrote them, and the code owner file naming that person as required
reviewer cannot be enforced: on this private repository, on the plan in use, the branch protection
and ruleset APIs both answer 403. A pull request without a second pair of eyes still gives a
named point for CI to gate on, a diff that is read before it merges, and a number to cite.

> **Retraction, 2026-10-09 (about the previous repository).** This page used to say that every non-draft pull request gets the
> model requested as a reviewer automatically, and that both the human and the model were
> required. Neither was true. A workflow does ask for an AI reviewer on each non-draft pull
> request. GitHub rejects the request with HTTP 422, because the reviewer is not something it
> will accept for this repository. The step ends in `|| echo`, so the job still reports
> success. Of the 27 runs it has had, 11 failed outright and 15 of the 16 green ones show the
> same 422 in their log. Of the 41 pull requests ever opened, none has a review or a review
> request. A review that cannot be requested cannot be required, and a non-fatal step cannot
> gate a merge. I found it by reading the logs, not by trusting the green tick, which is the
> thesis of this site pointed at itself. The fix is to make the failure fatal, or to remove
> the claim; until then, an AI review is not part of the process.

So the real review process on the previous repository was one accountable human, the CI gates,
and the model in the session where it wrote the change, which is not independent of the change.
On the new repository (2026-11-26) it is the same in substance: CI gates, one human login, and no
independent reviewer yet.

> *Pure vibe coding remains an aspirational dream for professional work for me, for now.
> Supervised collaboration, though, is here today.*
> — DHH, [Promoting AI agents](https://world.hey.com/dhh/promoting-ai-agents-3ee04945), 7 January 2026

Weeks after writing that, DHH's team tried the opposite. In his account, from around
February, designers were to ship through agents with no programmer in the loop:

> *We let them vibe. And we ended up with a lot of PRs that individually perhaps could have
> been justified for a hot moment, but taken all together, destroyed the architecture of the
> system. And we actually had to clean up manually, mop it up by hand.*
> — DHH, [Lex Fridman Podcast #501](https://lexfridman.com/dhh-2-transcript/) (transcript, published August 2026)

He adds, in the same answer: "that was February, by the way. Things are quite different now."
So the claim is narrower than "agents fail". Unsupervised agents fail in ways that no single
pull request shows, and that is why the rule here is supervision, not a verdict on the tools.

---

## What "does it actually work" looks like when you ask it honestly

**What it clearly does well, on the evidence.** As of 2026-11-11 the new platform repository
holds 8 architecture decision records (3 accepted, 5 proposed) in 101 commits over 6 days,
all by one login, all with a `Co-Authored-By` Claude trailer (counted 2026-11-11 with `git log`).
That is the checkable credit, and it shows volume, not quality.

*V1.0 repository, counted 2026-10-27 (retired 2026-11-10):* 41 decision records in 1,943
commits over 309 days, 1,897 of them by one person; the other 46 were bots. One of its four
post-mortems named its AI assistant in the byline (a draft, not the post-mortem published on [the incident
page](incident.html)). 123 of its commits carried the trailer.

**What it has not been made to prove.** As of 2026-11-26 there is no acceptance-rate metric,
no measured defect-escape delta, no before/after quality comparison. The trailers do not fill
the gap: 101 of 101 (318 of 318 on 2026-11-26) says the AI took part in every commit, not whether the result is better.
On the old repository 123 of 1,943 undercounted early use. The cheapest measurement to try
first is the share of commits co-authored by AI against the revert and fix-up rate. Until then the honest claim is *"this
clearly helps"*, not *"this improves output by a stated percentage."*

**The most useful failures, because they prove the discipline is needed.** Two, and neither
was the model's alone.

- The review request above: the flagship control was inert, configured and plausible, and
  reported success.
- *V1.0, before 2026-11-10:* during one self-review pass the model reported stale and partly wrong facts about the
  platform it was describing: that a piece of autoscaling configuration was absent when it was
  live, and that no restore drill existed when one already did. Neither survived a query
  against the live system.

Neither is an indictment of the tool. It is the failure mode every engineer using one should
expect and check for.

> **AI accelerates the work. Verification is still the job.** The same rule this whole site
> applies to chaos controllers and reboot daemons applies to the model that helps write about
> them: read the value back off the live system before you believe the report, including the
> report the model just gave you. The page you are reading was itself corrected on
> 2026-10-09, again on 2026-11-11, and again on 2026-11-26, by a fact audit against the live system and the repositories.

---

## One hard job, start to finish

The best example so far (2026-12-29): a Linux image of our own for a new robot computer, across three machines, started on the real board at
the first try. [The whole story](one-image.html), with eight mistakes and what caught each.

---

## Local models against a cloud model, on our kind of code (December 2026)

*Added 2026-12-21; measured 18 to 21 December 2026.* Can a model that runs at home do real engineering work here? Three tests
were written for this platform's kind of code and run on one desktop Mac (M2 Max, 32 GB) with nothing else running. The Claude
models ran in the cloud, for scale.

- **The code test:** one question at a time. 15 to write, 12 to fix, and 9 reviews with 27 planted faults.
- **The hard repository test:** the model gets tools (read, search, edit, run the tests) in a small repository. The tasks are a
  bug with two faults, a feature with a database upgrade, a refactor, a review with 12 planted faults, and a real bug from our own
  Go code, three tries each. Hidden tests grade the work, and each task was first shown to fail on deliberately wrong solutions.

| Model | Runs | Code test: write, fix, review | Hard test: code runs, review faults | Hard test time |
| --- | --- | --- | --- | --- |
| Claude Sonnet 5.5 | cloud | 13/15, 12/12, 26/27 | 12/12, 27/36 | 18 min |
| Glimmer 1.5, 30B | at home | 11/15, 11/12, 27/27 | 12/12, 28/36 | 2 h 38 |
| Qwen4 35B-A3B, 4-bit | at home | 12/15, 11/12, 22/27 | 10/12, 19/36 | 2 h 16 |
| Qwen4 35B-A3B, 3-bit | at home | 9/15, 10/12, 21/27 | not run | – |
| KAT-Coder V2.5 | at home | 2/15, 8/12, 11/27 | not run | – |
| qwen3, 4B (the operations agent's model) | at home | 0/15, 0/12, 9/27 | not run | – |

What it shows:

- **A 30B model at home did the hard tasks as well as the cloud model**, about nine times slower. It writes about 16 tokens a second.
- **The faster 35B model (about 51 tokens a second) is fine for single questions.** On the hard test it missed 2 of 12 code
  runs and found clearly fewer review faults, and it used the machine's memory almost to the limit.
- **Every model, the cloud one included, missed some planted faults.** Sonnet missed the same three in every try: a password on
  the command line, a cookie without its safety flags, and reading a whole video into memory for each request.

What it does not show:

- It is one machine, three tries per task, and tests we wrote ourselves; an AI wrote the harness and the tasks, as with everything here.
- One of the 35B model's two misses is partly the test's fault: the task only implied the rule its hidden test checks.
- No local model has yet run the operations agent's own checks, so [the daily model](aiops.md) does not change.

Every run, every miss and how the tests work: [Local models, measured](local-models.html).

---

## Where the line still sits

- **Nothing it proposes reaches production without a human accountable for it.** The human is
  the owner who asks for the merge, not a review click; the repository itself cannot yet show
  who approved what (2026-11-26).
- **Its changes reach the cluster through the same gates.** [The pipeline](platform.md) does not
  know or care who authored a diff. Host changes go only through playbooks run from a merged commit.
  The development agent does run plays, upgrades and drills against the live site, but only on the
  owner's go, and each run leaves a dated run record (agent rules and records, read 2026-11-26).
- **It is a different model, in a different place, for a different reason** than
  [the one that watches the cluster](aiops.md). Development-time judgement and run-time watching
  are not the same risk, and they are not given to the same system. On the new platform the run-time
  agent has no write path at all: it reads with a read-only token (2026-11-25). Using both,
  a frontier cloud model and a small local one, is also on purpose: the aim is to learn AI at both ends.

---

## Read next

- **[The operations agent](aiops.md)** — the run-time half: a local model, read-only on the
  new platform since 2026-11-25 (on V1.0 it had a narrow, audited write path).
- **[DevSecOps, end to end](devsecops.md)** — the gate table every change walks through,
  regardless of who or what proposed it.
- **[Testing, quality gates, and grading our own maturity](quality.md)** — the same
  no-exemption principle applied to code quality: fast lane, slow lane, and an honest score.

---

<sub>Written for publication. No hostnames, addresses, credential locations or internal tool
identifiers appear here, and a guard fails the build if they ever do.</sub>

<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  mermaid.initialize({ startOnLoad: false, theme: 'neutral' });
  document.querySelectorAll('pre > code.language-mermaid').forEach((el) => {
    const div = document.createElement('div');
    div.className = 'mermaid';
    div.textContent = el.textContent;
    el.parentElement.replaceWith(div);
  });
  mermaid.run();
</script>
