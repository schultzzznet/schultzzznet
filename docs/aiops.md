---
title: "Alerting and monitoring: two models, one human"
tldr_what: "The AI next to the platform. A read-only agent outside the cluster answers questions about it, a small hosted model gives a second answer on the owner's click, four alerts watch the agent, and nine daily guards check the live site."
tldr_why: "An agent near production is only as good as what it may do and what watches it. This one reads and answers, and changes nothing. On 2026-12-12 it was blind for 14 hours and no alert fired; that taught us that a healthy process is not a working reader."
tldr_use: "A design to borrow for an AI near production: read-only first, a filter in code before anything leaves the house, hard spend caps, test questions kept out of tuning, and an alert on the agent's last good read, not only on its process."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** a read-only operations agent since 2026-11-25, on a machine outside the cluster. It cannot read secrets and changes nothing. V1.0's agent could act after a click in chat; that was dropped on 2026-11-22, because git is the only way a change gets in."
  - "**The second answer (since 2026-12-07):** one click asks a small hosted model as well. Code removes addresses and versions first, and refuses secrets, raw log lines and login data. Spending has hard caps. Nothing goes out by itself ([below](#the-second-answer-live-7-december-2026))."
  - "**What watches it:** four alerts on the agent, and nine daily guards on the live site. The guards were all green on 2026-12-13, 14 and 15. The alarm for a missed run was proven on 2026-12-14."
  - "**Known gaps (2026-12-28):** nothing pages a person, a scheduled CI job that fails does not reach the chat channel yet, and an all-clear message can be missed. The monthly graded sample has not been run."
  - "**V1.0's agent**, with its narrow write path and its grader, is kept whole on [History](history.html#v10-operations-agent-a-narrow-audited-write-path)."
---

# The operations agent: read-only, watched, outside the cluster

{% include tldr.html %}

{% include in-short.html %}

This is the AI that runs next to the platform. The AI that helps to build it is another model in another place:
[AI in development](ai-dev.html).

## How it works today {#the-ai-brain-on-the-new-platform-december-2026}

*Read 2026-12-28.*

- **It reads.** Nodes, pods, workloads, backups, metrics, alerts, and the state of pull requests and CI runs. Its tokens are
  read-only and cannot read secrets. It sees logs only as summaries written by code: counts, levels and error names. It never
  reads the login service's logs.
- **It answers.** A small local model answers in one chat channel: when asked, once a day, and when an hourly look finds a change.
  Code writes the status line, not the model.
- **It says when it does not know.** A source that cannot be read is reported as *unknown*, never as healthy.
- **It changes nothing.** A person reads, decides, and changes the platform through git.

**How good is it?** We ask seven fixed questions with known answers, five times each. Three of them are kept out of tuning.
On 2026-12-05 the local model scored 31 of 35, and 14 of 15 on the held-out ones. The small hosted model scored 33 of 35 and
14 of 15, after one wrong verdict of our own checker was corrected. It took about 2 seconds a call against 46, and cost about one cent in all.
The two runs differ in more than the model, so this shows "at least as good, and much faster", not "better".
Bigger local models are on [Local models, measured](local-models.html).

### The second answer, live (7 December 2026)

Every question is answered at home first. Since 7 December the owner can click a cloud under any home answer, and a small
hosted model answers in the same thread. Only listed people can ask.

**What may leave is decided in code**, on every message, the results of the agent's own tools included:

- addresses, host names with ports, private links and versions are removed or replaced;
- anything shaped like a secret stops the whole call;
- questions about login data are refused, and raw log lines never leave.

Each decision is one line in a log: what kind of data, sent or not, what was replaced, the cost and the seconds. Never the text.

**Hard caps:** one dollar and 60 calls a day, twenty dollars a month, and a size limit per call. If the ledger cannot be read, the
call is refused. An off switch is read before every call.

**A real example (7 December).** The owner asked whether the warning app's logs held errors. The home answer said: 20 lines, all
informational. The hosted answer said the same, with more context. Before it left, the filter replaced 12 addresses and
25 versions. It cost about a tenth of a cent and took 2.4 seconds.

**Not decided:** whether a weak home answer may go out by itself. It stays off. The agent logged for a week when it *would* have asked,
and the comparison of the two models' answers waits until the apps are done (2026-12-28).

**Not shown on the live machine:** a secret refused, a login question refused, a cap stopping a call, or the off switch flipped.
These are tested in code only. A warning at 80 percent of the month's budget is written and cannot fire yet; the cap itself does not depend on it.

## Who watches the watcher

| Alert | Fires when | Shown |
|---|---|---|
| The agent is gone | it cannot be reached | on purpose, 2026-12-06, after about 10 minutes |
| Its model is gone | the model server stops answering | on purpose, 2026-12-06, after about 10 minutes |
| It is stuck | no good poll for two hours, across restarts too | on purpose, 2026-12-06 |
| It is blind | no good read of the cluster for two hours | tested on recorded data, not seen live |

**Why the fourth exists.** On 2026-12-12 an update cut the agent off from the local network. For 14 hours every read of the
cluster failed. The agent kept finishing its polls, so the first three alerts stayed quiet. A healthy process is not a working reader.

**Nine guards check the live site every day.** They began as seven on 2026-12-12, with a reader of their own that cannot read secrets.
They look for drift from git, broken alert rules and dashboards, stale figures, endpoints, the balance between the nodes, and the
result of the nightly attack test on the public entrance. Since 2026-12-28 they also warn about dates that come near, such as a
credential about to expire; before, such a date stopped every change.

The first run found three faults, all in the checks and none in the site. All guards were green on 2026-12-13, 14 and 15. On
2026-12-14 we skipped a run on purpose: the alarm fired on time, 26 hours after the last run, and cleared 35 seconds after the next.

**The second copy of the secrets is watched too.** Since 2026-12-28 an hourly job copies them to a password manager outside
the house. If no copy has succeeded for 24 hours, an alert goes to the chat channel. The owner read one back and it was the same.

## Honest limits

- **Nothing pages a person.** Alerts reach a chat channel, and an outside service notices if the alerting itself goes silent. An outage
  can still last longer than it should. No date yet ([KI-003](customers.html#ki-003)).
- **A scheduled CI job that fails does not reach the chat channel yet.** The failure can sit unseen: one did for four days in November. The plan:
  every failed scheduled job reaches a person the same day.
- **An all-clear message can be missed.** An alert may look open after it is solved. It is on the work list.
- **It is one instance.** Losing it costs answers and the daily guards, not the apps.
- **Few answers have a human grade.** The vote buttons were broken for almost six weeks and nobody noticed; the first vote on the new
  platform came on 2026-12-07. A monthly sample of 20 graded posts is built and has not been run.
- **None of our eight rules for AI in production is built in full.** Four are partly built.
- **The stuck alert misses its own target.** It needs about 2 hours and 5 minutes, and the target is under 2 hours. Moving the target waits for the owner.
- **A small model is not an engineer.** It can say "these three facts belong together". It cannot decide whether they justify an outage.

## How the design was found

Writing the decision down in early December was itself a test. Checking each option against the code found four things nobody
had written down: the agent went past the gate that was built to cap it, anyone in the channel could ask it, its answers carried internal
addresses, and nobody had graded an answer for weeks. Each one changed the design.

Review earned its place as well. The first version of the "stuck" alert would have fired falsely after an outage that ended in a restart.
Two reviewers, asked to prove the rule wrong, found it. And stopping the model server on purpose showed that an update had quietly
dropped its memory limits; the setup now owns that file.

---

## Read next

- **[V1.0's agent](history.html#v10-operations-agent-a-narrow-audited-write-path)**: the write path, the grader and the review of 26 October.
- **[High availability, audited](reliability.md)**: the failure scenarios and the single points.
- **[DevSecOps, end to end](devsecops.md)**: every gate, and what it proves.

---

<sub>Written for publication. No hostnames, addresses, credential locations or channel
identifiers appear here, and a guard fails the build if they ever do.</sub>
