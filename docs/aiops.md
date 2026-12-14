---
title: Alerting and monitoring — two models, one human
tldr_what: "The first version's AI operations agent (retired 2026-11-10 with it): a small local model that answered questions and proposed fixes, a cloud model that graded its posts daily, and a person who approved every action."
tldr_why: "A review of its first 96 summaries found critical in 79, with no critical alert firing in 69, and a model-supplied name passed into a command run as root. Both were fixed with argument validation, an approver list and an audit trail."
tldr_use: "A design to borrow if you want an AI near production: proposals only, a narrow allowlisted write path, a person on every action, and a monthly graded sample with a guard that goes red when nobody grades."
reread: 2026-12-07
body_read: 2026-11-26
summary:
  - "**New, December 2026:** since 7 December the owner can ask a small hosted model for a second answer to any home answer, with one click. A filter in code removes addresses and versions and refuses secrets, raw log lines and login data before anything leaves; hard caps hold the spend; each call is logged; the automatic path stays off for a measuring week ([below](#the-second-answer-live-7-december-2026))."
  - "**Mostly V1.0 (retired 2026-11-10):** the page describes the operations agent and alerting loop as measured up to 2026-10-30. **On the new platform (2026-11-26):** alerts reach a chat channel since 2026-11-16, and nothing pages a person. An operations agent is back since 2026-11-25, read-only: deployed from a merged commit on a machine outside the cluster, with a read-only token."
  - "**What V1.0's agent was:** alerts went straight to chat; a small local model answered questions, wrote a morning digest and *proposed* fixes; a cloud model graded its posts daily. Nothing either said was executed: an allowlisted guardrail layer disposed, and almost every action waited for a named person's click."
  - "**Where the people were:** a click on every action, a monthly graded sample of eight posts, and a guard that went red after 35 days without one. The cloud model's grades were drafts and could not satisfy that guard."
  - "**What changed on 26 October:** a review of its first 96 summaries found inflated severity and a blind data source it never mentioned, and a model-supplied name placed into a command run as root. Arguments were then validated, only approvers counted, every executed action was audited, and a quality loop measured what it said."
  - "**Open (2026-12-07):** the new agent can read and answer, and do nothing else. Decided 2026-11-22: the approved actions are not carried over, and the grading of its posts is kept. The first vote on a post arrived on 2026-12-07; the monthly graded sample is not built yet. Three alerts watch the agent, and all three have fired once."
---

# An AI ops agent with a narrow, audited write path

{% include tldr.html %}

{% include in-short.html %}

> **V1.0 (retired 2026-11-10).** Everything on this page describes the operations agent
> and its alerting loop **as built and measured on V1.0, up to 2026-10-30.** The
> loop depended on that cluster's alert rules, metrics and chat routing. V1.0 was
> retired on 2026-11-10 and those went with it. The new cluster has its own, built since
> 2026-11-11 (below, as of 2026-11-26).
>
> - **Alerts from the new cluster reach a chat channel since 2026-11-16; nothing pages a person**
>   (2026-11-26). Nothing rings through silent mode, waits for an acknowledgement or escalates. One
>   outside dead-man's switch watches the alert heartbeat since 2026-11-16. Its monitoring (rules,
>   configuration and 12 unit tests under the real rule tool) was merged into the platform
>   repository on 2026-11-11 with its secrets encrypted. Its first live run failed on a missing
>   namespace in the node exporter manifests; the fix landed the same day, and at 07:00 UTC its
>   pods were Running. It was read on 2026-11-11 with 18 of 18 scrape targets up and 12 alert rules.
> - **An operations agent runs again since 2026-11-25, read-only.** It is deployed from a merged
>   commit on a machine outside the cluster and reads the new cluster with a read-only token. It
>   answers questions and executes nothing: its action switches are off. Logs and the identity
>   provider are not wired to it (2026-11-26). The objective for AI in production (eight rules:
>   approval before change, a closed action list, facts written by code, blind sources reported as
>   unknown, a monthly graded sample, and so on) has 0 of 8 built as of 2026-11-26.
> - **The home CI runner's liveness check.** It was shown to raise and clear an alert on 2026-11-10
>   (about three minutes after the controller was stopped), but it posted to V1.0's alert manager,
>   which was torn down that day. The script in git now posts to the new cluster's alert manager
>   (built); the copy installed on the always-on machine has not been read, so whether it reaches
>   anyone is open (2026-11-26).
> - **Policy on the new platform:** the agent holds one standing cluster credential since
>   2026-11-25, a read-only token that can read nodes and workloads but not secrets. Decided
>   2026-11-22: the agent's approved actions are not carried over, because an agent acting through
>   chat approvals conflicts with "git is the only way". The rules for AI in production are not
>   built (2026-11-26).
> - The numbers below are dated measurements (2026-10-26 to 2026-10-29) of V1.0.
>   They stay true as such and say nothing about the new one.

{% assign skills = 6 %}{% assign rules = 5 %}{% assign restarts = 3 %}{% assign additive = 2 %}{% assign refused = 16 %}{% assign tests = 690 %}
{% capture rr %}{{ rules }} mapped, {{ refused }} refused{% endcapture %}
![model](https://img.shields.io/badge/model-local%2C%20on--prem-black?logo=ollama&logoColor=white)
![skills](https://img.shields.io/badge/skill%20vocabulary-{{ skills }}%20named%2C%20closed-2EA44F)
![rules](https://img.shields.io/badge/alert%20rules-{{ rr | uri_escape }}-24A1C1)
![autoapply](https://img.shields.io/badge/unattended%20auto--apply-off-orange)
![failclosed](https://img.shields.io/badge/chaos%20safety-fail--closed-critical)

There is a lot of "AI for ops" that is a chat window in front of a dashboard. This one has a
write path to a live cluster, which makes the interesting question not *what can it
do* but **what is it allowed to do without asking.**

This is the run-time half of a two-part practice. [The dev-time
half](ai-dev.html) is a cloud model as a reviewed engineering peer, deliberately a different
model, in a different place, for a different reason.

*Counts below are read from the agent's source as of 2026-10-27 and will move; they are
typed here, not generated, which is the one weakness of this page. The page was first
written against the agent as it stood on 2026-10-09; the section
[The agent since 2026-10-26](#the-agent-since-2026-10-26) is what changed.*

---

## The loop: two models, one human

Alerting is not one thing, and the models are in only part of it. *V1.0.* As read
from the deploy configuration and the host on 2026-10-30:

```mermaid
flowchart LR
  SRC["metrics · logs · workload state"] --> RULES["alert rules"]
  RULES -->|"the moment one fires<br/>no model involved"| CH["chat channel"]
  SRC --> POLL["hourly poll<br/>the post is composed by code"]
  POLL -->|"only if something changed;<br/>repeated after 24 h"| CH
  SRC --> DIG["07:00 digest<br/>written by the local model"]
  DIG --> CH
  CH --> P1["a person: approves or rejects<br/>every action, thumbs a post"]
  POLL --> REC["every post recorded"]
  REC -->|"daily, up to 12 posts"| CLOUD["cloud model<br/>grades them, no tools"]
  CLOUD -.->|"drafts only"| P2
  REC --> P2["a person, monthly:<br/>grades 8 random posts"]
```

- **Alerts** go from the alert rules to chat directly, as they fire and as they resolve. No model
  is in that path; it is the part that must work when everything else does not.
- **The hourly post** is composed by code from the findings: a line saying how urgent it is,
  grouped logins, job ages, a one-line workload count. It is posted only when something
  changed, and repeated after a day. Until 2026-10-28 a local model wrote its headline; it no
  longer does, because it kept repeating what the code had already said. One real post went
  from about 70 lines to 15.
- **The local model** (a small one, on the same machine as the agent) answers questions asked in
  chat, writes the 07:00 digest from a metrics snapshot and phrases proposals. It cannot run
  anything. **The digest is not recorded in the quality loop below, so nobody has graded it**,
  which makes it the weakest-measured thing the model still does.
- **The cloud model** reads, once a day, up to twelve of the agent's recent posts and drafts a
  grade for each: right or wrong, noisy or missed, and separately whether it was clear and
  something a person could act on. It has no tools, so text inside a post can change a grade at
  most. Its drafts go to a separate file on purpose: the guard that insists a person has graded
  a sample counts only a person's grades, **so a model reading another model can never satisfy
  it.** A person adopts a draft by grading the post, or ignores it. It costs roughly $0.12 to
  $0.63 a day.
- **The people** approve or reject every action (a named approver list; an empty list means
  nobody), thumb posts up or down, and about monthly grade eight random posts. A guard goes
  red after 35 days without a graded sample. No sample had been graded as of 2026-10-30, and
  none was graded before V1.0's agent was retired on 2026-11-10. The new agent posts again since
  2026-11-25; no graded sample of its posts exists yet (2026-11-26).

**What the second reader has shown so far.** Its first run, on 2026-10-28, graded twelve posts
written before the layout change: it called eleven wrong and one noisy, and seven of the eleven carried
no automatic flag, so the cheap checks had missed them. Five were invented causes. The posts were then redesigned, which is
the intended use: a stronger model finds the failure once, and a rule or a line of code keeps it
fixed. Separately, on five golden prompts run twice each (2026-10-27), the local model passed 8
of 10 and two cloud models passed 10 of 10 each. Those cases test rule-following, not
engineering judgement, so they do not show the cloud models to be better at running a cluster,
and they do not rank one cloud model over the other.

**The same discipline applied to the alerts themselves.** On 2026-10-29 a DNS-slowness alert was
retuned to fire on a share of slow lookups (above 10 percent for ten minutes; the usual level is
about 2) after a raw probe showed the packet loss was not everywhere. Measured over four hours on
2026-10-30, the two oldest machines lose about 7 percent of lookups sent to the service address and the
other four lose under 0.3, while direct queries to the DNS pods from the same two machines are almost
clean. A kernel upgrade on one of them made no difference (7.9 against 7.3 percent), which retired my
first theory. Its cause was still open when the platform was torn down. That was measured on the previous
network and has **not been re-measured** on the new one (2026-11-26). The new cluster has a probe on
every node that counts slow and failed lookups, but this figure has not been read from it. A memory alert that fired on a figure including the kernel's file
cache now compares the process's own memory; that change was applied to the cluster the same day, and the
daily drift check that had been failing because it was merged but not applied went green. An alert that cries wolf teaches people to ignore the next one, which is the cost
the quality loop exists to put a number on.

**What this does not show.** It shows the output is measured and the input path is safer. It does
not show that either model reasons well about an incident, and the cloud model's grades are a
second opinion, not ground truth. The model-to-model step adds a third party that sees alert
text; that is a choice I made on 2026-10-27, and it is the reason for the correction below.

---

## It runs outside the cluster, deliberately

*V1.0 (retired 2026-11-10), as last read 2026-10-30.*

> A monitor that dies with the thing it monitors is not a monitor.

The agent did not run as a workload on the cluster it watched. It ran on a separate small
machine, supervised by the host's own service manager, reaching the cluster over the network
like any other client. When the cluster is unhealthy, which is the only time the agent
matters, the agent is still up, still has its history, and can still say so.

The model that does the live work is **local**. Nothing in the alert path, the hourly post, the
digest or an approval calls a vendor's API, so the ops brain does not stop working because
someone else's API is down or has changed its terms. That is a dependency property, and it
used to be a privacy claim as well. **Correction, 2026-10-30:** this page said no cluster
state, logs or alert payloads left the house. That stopped being true on 2026-10-28, when the
daily cloud reader began ([next section](#the-loop-two-models-one-human)): it is sent alert
text and node names (trimmed to 300 characters each), the facts the code computed and the
local model's wording, for up to twelve posts a day. It is not sent logs, credentials or
manifests.

---

## What it read

*V1.0, up to 2026-10-30. The new agent (read-only since 2026-11-25) reads metrics, active alerts and
node and workload state on the new cluster; logs, the identity provider and pull-request health are
not wired to it (2026-11-26).*

```mermaid
flowchart LR
  subgraph IN["read-only inputs"]
    M["metrics"]
    L["logs"]
    A["active alerts"]
    K["node / workload state"]
    C["identity-provider state"]
    P["pull-request health"]
  end
  IN --> AG["correlate · summarise · propose"]
  AG --> ADD["additive action<br/>runs unattended once armed"]
  AG --> DIS["disruptive action<br/>waits for a human"]
  AG --> REP["digest + escalation"]
```

Correlation across those sources was the intent: a pod restart is noise; a pod restart *plus*
a node's disk latency climbing *plus* a recent merged change is a hypothesis worth a human's
attention. Whether the local model actually did that well is a claim I never measured.

Two things I had listed here and took out as of 2026-10-09. Vulnerability findings were
synced to a ticket tracker and announced in chat, but nothing in the code fed them into the
correlation. The cluster's API audit trail was in the log store, but I found no agent code
that queried it. Specialist collectors fed the rest, and the job was a short list, not a
longer dashboard.

---

## Two paths in, one guardrail authority

A cluster action reaches execution through exactly one of two entry points, and both are
forced through the same builder before anything is allowed to run.

> *I had to be in the driver’s seat. I had to tell it what I wanted, and I had to be the
> reviewer, the auditor of what was coming out.*
> — DHH on the first phase of agentic development, [Lex Fridman Podcast #501](https://lexfridman.com/dhh-2/) (2026)

For this agent that is the permanent design, not a transitional one. The guardrails are not
a stepping stone toward a model that runs unsupervised; they are the point.

### Chat path

A deterministic parser handles ordinary phrasing; an LLM router only takes over when the
parser misses and the text looks like it wants a mutation. Neither one ever produces a
command. Both can only emit a skill name plus typed parameters, chosen from a **closed
vocabulary of {{ skills }}**: scale, restart, drain, activate, rebalance, backup. **Every
chat-triggered action, all {{ skills }} skills with no exceptions, is posted as a dry run and
waits for an explicit human approval.** There is no unattended path from a conversation,
however additive the request looks. An approval that nobody clicks expires after ten minutes. Since 2026-10-26 only people on a named approver list can request or approve one; an empty list means nobody.

### Alert path

*V1.0, as last read 2026-10-30.*

A firing alert triggered a lookup, and the model was not in this loop at all. A small,
hand-written table maps specific alerts to one of the same {{ skills }} skills. An alert is
untrusted input, and routing it through an LLM before acting would add exactly the
prompt-injection surface the rest of this design exists to avoid. A lookup is deterministic,
testable, and cannot be talked into anything.

As of 2026-10-27 the table holds **{{ rules }} rules, and {{ refused }} further alert types are explicitly
declared un-actionable, each with a written reason**: a level-based alert that would loop
forever if acted on, a symptom whose "fix" would erase the evidence, a physical fault no
command can touch. Absence is an oversight; a name on that second list is a decision.

Only **{{ additive }} of the {{ rules }}** are additive (an on-demand backup, which adds an
object and touches nothing live). Only those are *eligible* to run unattended, and only once
a separate switch has been deliberately armed. **That switch is still off.** The other
{{ restarts }} are restarts, which are correct but disruptive: a restart can erase the
evidence of what crashed, or cycle replicas that were still serving. They queue through the
identical approval card as the chat path. The fifth rule, a restart for a backup component
that had ended up on the same node as its database primary, was added on 2026-09-16; it
touches no database and is still gated.

> A silent self-heal is not one. Even the unattended path always announces what it did.

### Shared guardrails

Every guardrail lives in the single shared builder, so neither entry point can route around
it by construction: the skill vocabulary, a rule that no service can be scaled to zero, one
permanently protected control-plane node, a five-minute rate limit between any two
executions, and the approval timeout. Even a worst case stays bounded. A hostile instruction
smuggled into a log line the model is summarising can, at most, produce a structured request
like *scale to zero*; the guardrail refuses it, and a human would still have had to click
approve. Three independent stops between suggestion and effect.

Draining a node is instructive on its own: it is frequently *safe* by the quorum arithmetic,
and it is still always on the gated side. Safety is not the criterion, **reversibility** is.
An unnecessary on-demand backup costs one wasted object. A node drained that should not have
been costs an incident.

A third category sits outside even this: whole-cluster operations live behind a flag that
defaults to off and is documented as *leave it there*. Some capabilities should require
editing configuration and thinking about it, not clicking a button while distracted.

Every gated action shows the exact command, who asked for it, and a dry run of its effect
before anyone can approve it, and every executed action is appended to an audit file that survives a restart (since 2026-10-26; before that the log lived in memory). An approval that does
not show you what you are approving is a rubber stamp.

### The refusal list is the load-bearing half

The mapping from alert to action is a **plain dictionary, not a model decision**; the local
model is weakest at exactly the structured extraction that routing requires, so routing
never reaches it. What is more interesting is the second table, which is longer. This is an
abridged excerpt, with the names shortened, the labels left out and the reasons paraphrased:

```python
# Eligible to run unattended: additive only. Creates an object, destroys nothing.
REMEDIATIONS = {
    "BackupStale":      Rule(skill="backup",  auto=True),
    "LastBackupFailed": Rule(skill="backup",  auto=True),
    # Correct, but disruptive: a restart erases the evidence of what crashed.
    "AppPodDown":            Rule(skill="restart", auto=False),
    "AppDeploymentDegraded": Rule(skill="restart", auto=False),
    # ... and the backup-component co-location restart, also auto=False
}

# Refused outright, each with a reason. This table is longer than the one above
# and that ratio is the point.
NEVER_REMEDIATE = {
    "ContainerOOMKilled":
        "level-based stale gauge: the alert stays firing after recovery, so a "
        "restart would re-trigger it forever (verified 2026-08-07)",
    "ClusterLostRedundancy":
        "a replica with an unusable data directory needs a rebuild, not a restart",
    # ... fourteen more
}
```

And a test that pins the property rather than the contents, so the rule cannot be quietly
widened later:

```python
def test_only_additive_skills_may_auto_apply():
    for name, rule in REMEDIATIONS.items():
        if rule.auto:
            assert rule.skill == "backup", (
                f"{name} is marked auto but {rule.skill!r} is not additive"
            )
```

That test was **falsified before it was trusted**: flip a restart rule to `auto=True` and
watch it fail, because a guard nobody has seen fail is not known to be a guard.

**Retraction, 2026-10-09.** This section used to say the refusal list "proved itself in
production" over a database incident, with the agent proposing zero actions across three
days. I cannot back that with a dated log: the incident is undated, the remediation
proposals were not armed in the infrastructure code until 2026-09-29, and the diagnosis the
old text quoted from that incident turned out to be wrong. What I can still stand behind is
smaller. `ContainerRestartingFrequently` is on the refusal list, so a crash-looping database
pod does not get restarted by this agent; a restart rule for it would have cycled a pod
mid-recovery and destroyed the log evidence. On the same day as this note a database replica
that had silently diverged at a failover two weeks earlier crash-looped on its first restart,
and the alerts that now cover that class are alerts for a human. None of them is mapped to an
action.

> Zero false positives over a real incident is a better result than a clever remediation,
> and it is the harder one to demonstrate, because success looks like an empty log. I do not
> yet have the log.

---

## The chaos safety controller, and fail-closed as a default

*V1.0, as last read 2026-10-30. No scheduled fault injection runs on the new cluster, and the new
agent's chaos safety switch is off (2026-11-26).*

Scheduled fault injection ran against a staging target on the platform: call it the
resident **provocateur**. Its entire job is manufacturing exactly the kind of trouble
everything else on this site is built to survive. The controller that guards it is the part
worth copying.

It pauses **every** fault schedule when any of these is true:

- the feature is switched off
- the cluster is not in steady state: any alert at or above a severity threshold is firing,
  or a workload is degraded
- **the check itself errored**

That third one is the design decision. "I could not determine whether the cluster is healthy"
is treated identically to "the cluster is unhealthy." A safety control that fails open is
decoration; the whole reason it exists is the case where something unexpected is happening,
and "unexpected" very often means the check broke too.

It also tracks *duration*. A brief blip pauses injection quietly. An injected fault that has
not self-healed inside its recovery budget (five minutes by default) escalates loudly, with
the correct framing: the alarming thing is not the fault, it is that **the automatic
recovery loop is not recovering.**

*V1.0: the schedules and the fault-injection tooling were removed with V1.0 on 2026-11-10. The design lesson below, fail-closed, is what stays.* There were two schedules, a pod kill and a packet-loss fault, each hourly on weekdays in the
daytime, and the controller paused and re-armed each one as the steady-state check changed. As of
2026-10-27 both were paused, and they last fired on 2026-10-13: the gate vetoes on any
warning-level alert, and two have been firing since the previous morning. That is the controller
doing what it is for, and a reason to read "armed" as a reading of one moment. The ten days before
that, and the two latches that caused them, are on
[the reliability page](reliability.html#fault-injection-is-paused-by-its-own-safety-gate).
The controller was armed in the infrastructure code on 2026-09-22.

**Schedules are discovered, never listed.** The controller enumerates fault schedules from
the live cluster on every tick; it does not read a configured list of things to guard. This
is the same lesson as [deriving vulnerability-scan scope from the cluster](devsecops.md), and
it was learned the same way: an earlier kill switch matched **one hardcoded name**, and a
second class of fault had been added afterwards. The switch reported success and covered half
the system. A hand-maintained list of things to protect drifts in exactly one direction:
smaller than everyone believes. Derived scope means a new fault class is enrolled in its own
safety guard at the moment it exists, not once someone remembers.

---

## The lesson that makes this page honest

The safety controller had **never been deployed to the machine whose only job was to hold
it.** The deployment mechanism copied a directory rather than checking out the repository,
so the host quietly kept an old build, and arming the controller would have been a no-op
that reported success. It was armed for real only after that was found. The copy mechanism
stayed how the agent shipped until 2026-10-26, when it was replaced by a
deploy from a merged commit with a daily drift check ([below](#the-agent-since-2026-10-26)).
The lesson is in the past tense now, and the check that made it so is itself the lesson.

The pattern is identical to [the reboot daemon that never rebooted](reliability.md) and the
fault injector that had never fired: **configured, plausible, and inert.** The
distinguishing field in all three cases is the same one, and it was on no dashboard:

> **When did this last actually run?**

"Armed" and "has fired" are different claims. Only one of them is evidence.

---

## A scar worth keeping

**A process-level watchdog, because libraries wedge.** The messaging socket the agent uses
for approvals can enter a permanent reconnect loop after the host sleeps: connected according
to every log line, delivering nothing. The agent counts broken-pipe errors and, past a
threshold inside a short window, deliberately exits so the host's service manager respawns
it with a fresh connection. Self-healing at the process level, because *the library believed
it was fine* and only the failure rate disagreed.

A smaller one: an automated remediation notice once double-wrapped its own code fences and
rendered as unreadable literal markup. When the message is the interface, formatting is a
correctness bug.

---

## How it is evaluated

Three layers, deliberately:

- **Unit tests**: {{ tests }} test functions across the agent's suite as of 2026-10-27 (a
  static count of definitions, not a pass rate; parametrised cases make the collected count
  higher). They run offline, with no cluster and no model reachable: prompt-router
  regression, command parsing, and every guardrail asserted directly. Those are the
  never-scale-to-zero rule, the protected node, the rate limit, and both recognisers landing
  on the same action for the same request.
- **Integration tests** written to run against the real cluster from the agent's host, over
  its real access path, because a mock cannot tell you that the credential, the route and
  the permissions are all correct simultaneously. They exist in the repository; I have not
  found a schedule that runs them, so I do not claim they run regularly.
- **Live operation, dated.** The agent was first scaffolded in April 2026, but for most of
  that time it answered chat mentions only. Scheduled polling and the daily digest have been
  in the infrastructure code since 2026-09-06, the chaos safety controller since 2026-09-22,
  and approval-gated remediation proposals since 2026-09-29. Unattended auto-apply has never
  been switched on.

**Retraction, 2026-10-09.** This section used to say the agent "has run unsupervised for
months" and that "additive remediations have executed and are logged". The first is true of
the chat loop only. The second I cannot support: the unattended path has never been armed,
and the agent's audit log lived in memory and did not survive a restart, so there was no
trail to point to. (An audit file exists since 2026-10-26; it was one day old when this was written.) Its chaos state is served read-only over HTTP for a dashboard, but that
server is off by default, so its liveness is observable only where it has been enabled.

---

## The agent since 2026-10-26

The first outside look at the agent's *output* (not its code) came on 2026-10-26, and it changed
the agent. The account is short because the numbers are the point.

**What the review of 96 hourly summaries found.** "Critical" appeared in 79 of them, with no
critical alert firing in 69. Not one mentioned a data source that had been blind for fourteen
days. Of the 25 summaries that reported out-of-memory kills, 16 did so when no such alert was
active. And the logs kept only the first 200 characters of each post, so the review was
possible at all only because the metrics store remembered what had been firing.

**What the same review found in the code.** A model-supplied namespace was placed into a command
run as root on a cluster host. That had been true since 2026-10-14 and is the sharpest finding the
agent has had. It needed prompt injection and a way to plant text, so it was rated low in
likelihood and critical in impact. Separately, every proposal since 2026-10-09 had been silently
dropped, because the chat channel it was configured to post to did not exist.

**What changed, with the date it landed:**

- **Arguments are validated (2026-10-26).** Tool arguments are validated before anything runs, the approver list gates both requesting and approving, the rate limit is atomic,
  every executed action is appended to an audit file, and the service definition no longer carries
  chat tokens. Channel and approver identities come from a credentials directory that is not in git.
- **It deploys from git, and git is checked (2026-10-26).** The deploy refuses uncommitted changes
  and any commit not on the merged branch, exports that commit, and stamps it on the host. A daily
  check compares the agent's code by checksum, the model server's environment, the declared models
  and the agent's configuration keys. Its first measurement found eight files that differed, a
  context-window setting that had never been applied (and would have been far too large for a model
  of this size on this machine), and about twenty gigabytes of evaluation models that no file
  declared. The same week an edit to the deploy playbook deleted a whole configuration step; neither
  the syntax check nor CI could see it, and the agent kept working only because the sync excludes
  that file. It was found by deploying, which is why the drift check exists.
- **What it says is measured (2026-10-26).** Every model call is recorded: the facts the code
  computed, what the model was given, what it said, its cost in tokens and seconds, and automatic
  flags for the failure classes found so far (severity inflation, an outage claimed as happening, "all
  healthy" next to a blind source, a headline about history). The status line is now written by
  code, not by the model. About monthly, a person grades eight random posts as good, noisy, wrong or
  missed; a daily check goes red when no sample has been graded for 35 days, so "sometimes" happens.
  Golden cases, built from graded failures, are run against the live model before any prompt, rule
  or model change is merged.

**The first turn of that loop, measured** (four cases, two runs each: small, so read the direction,
not the decimals): the old prompt passed 6 of 8; the new one, which carries the facts and four
rules, passed 8 of 8, at about forty percent more thinking time. Switching the model's thinking off
was tried and rejected: the model then wrote its reasoning into the post, was slower, and passed 3
of 8. A first check flagged a correct sample as wrong, was refined after a person read it, and
the earlier runs were re-scored with the refined check for both prompts so the comparison stayed
fair. The human grade is the arbiter; the automatic flags only have to be conservative.

**The first graded sample after the deploy** is the useful humility: the hourly summary was graded
good, and all five of the log-based *proposals* were not (three wrong, two noisy, none good). The
cause is that "no recent logs" fires for a service that simply logs a few lines an hour. The cheapest
fix is in code (compare a service with its own usual rate), not in the prompt, and that is the next
turn of the loop. A one-click thumbs vote under each post, from named approvers only, adds a trend
that is explicitly not a grade of correctness.

**What this does not show.** It shows the agent's *output* is now measured and its *input path* is
safer. It does not show the model reasons well about incidents, which remains the claim this page
has never made. The loop's first review was due by 2026-11-26; V1.0's agent was retired before it. The new agent reads
alerts again since 2026-11-25, and the grading of its posts is kept by a decision of 2026-11-22 but not
built (2026-11-26).

---

## The AI brain on the new platform (December 2026)

*Added 2026-12-06. On the new platform the agent watches the cluster from a separate machine,
reads it with a read-only token, and acts on nothing; changes reach the platform only through git.
In early December the owner put the agent's quality first in the order of work. This is what the
first days of that produced.*

**A cloud model on the same test as the local one (measured 2026-12-05).** The agent is checked
on golden cases: seven fixed questions with known right answers, each asked five times, three of
them kept out of tuning so that overfitting shows. The small local model scores 31 of 35, and 14 of
15 on the held-out cases. A small hosted model, run through the same gate under a spending
cap of one dollar, scored 32 of 35 and 14 of 15, at a median of about 2 seconds a call against about
46 for the local model on a larger machine, for about one cent in all. Read by hand, one of its
three misses was the checker's own false alarm, not the model's (33 of 35 once the checker was fixed). The two runs differ in more than
the model, so the gate rejects the comparison by design: one point in 35 is inside the noise.
What it shows is that the cheap cloud model is at least as good and twenty times faster, not that it
is better.

**A narrow door to the cloud, decided before it was built (2026-12-05).** The local model still
answers first. A question from the chat channel goes to the cloud model only when the local answer
fails a fixed check (no answer, a cut-off answer, a known failure pattern), or when the owner asks
for it with one click: a cloud reaction placed under each local answer, beside the three vote
buttons. Then the cloud answer appears in the same thread, so each such question gets a pair of
answers to grade side by side. The rest of the design is about what may not happen:

- only listed people's questions can go out, and only after a filter in code replaces addresses
  and refuses secrets and raw log lines, on every round of the conversation;
- the hourly poll and the security pass stay local; the daily digest and the proposed actions stay
  local until the owner has graded 50 answers;
- spending has hard caps per call, per day and per month, kept in a ledger that refuses the call
  when it cannot be read, with a switch the owner can flip from a phone, and an alert at 80 percent
  of the month;
- nothing leaves before an offline replay of recorded questions that the owner approves and then
  grades by hand; only after that is the door opened. *(Changed by the owner on 2026-12-07: the
  one-click path opened first, each question being the owner's own pick, while the automatic path stays
  off; see [below](#the-second-answer-live-7-december-2026).)*

**Writing the decision was a probe.** Checking each option against the code found four things
nobody had written down: the agent called its model directly, past the router that was built to
cap it; anyone in the chat channel could ask it a question; its answers carried internal addresses;
and the vote file held no vote at all, none for almost six weeks, so "hand-graded" had quietly meant
"never graded". Each finding changed an option, and the vote fix was the first thing built; the first vote was
recorded on 7 December.

**It watches itself (since 6 December 2026).** Until now nothing noticed if the agent stopped.
Three alerts now watch it: the agent cannot be reached, its model server stopped answering, or no
good poll has finished for two hours. The cluster's metrics store pulls the agent's own figures from
its machine, and a dashboard shows them. The two-hour alert was first written to count
across restarts, so that an agent stuck in a crash loop could not stay quiet; that version would
have fired falsely after an outage that ended in a restart. Two reviewers, each told to try to refute
the rule, found it in review; three regression tests in the fix, since merged, replay those
outage shapes. Each alert is
fired once on purpose before it counts as proven. The first two were, on 6 December: each was handed to the
chat channel after about ten minutes (the alert router counted it sent, none failed) and cleared once the agent or the model server was back. The
two-hour alert fired later the same day with its fix live, a few minutes after its two hours;
whether the rule or the target moves is an open choice for the owner. Stopping the model server also showed that a package
update had quietly dropped its memory limits, which keep a second model off a machine it shares with
the cameras. They were put back by hand the same morning; a change that makes the setup own that file, so an
update cannot drop them again, has since merged and was seen live.

**A fourth alert, after a quiet failure (2026-12-14).** On 2026-12-12 a patch update of the agent's language runtime on
the Mac dropped the operating system's permission for it to reach the local network. For 14 hours every read of the
cluster failed, while the agent kept finishing its polls and the metrics store kept scraping it, so none of the three
alerts fired. Since 2026-12-14 the agent exports the time of its last good read of the cluster, and an alert fires when
that is more than two hours old; it is tested against recorded series and has not fired live yet. The lesson is written
down in the private repository: a healthy process is not a working reader.

**The daily live guards (since 2026-12-12).** On the same Mac, seven read-only checks of the live site run every morning,
with a reader of their own that cannot read secrets; each failing check raises an alert. The first run found three faults
in the checks and none in the site. On 2026-12-14 the job was stopped on purpose for a day and its missed-run alarm fired
on time and cleared within a minute of the next run. A clean daily result from the drift check among them is still owed.

**What this does not show (as of 2026-12-06).** No answer from the live agent had a human grade
yet, and the cloud model had answered no live question. The measure that matters, graded posts each
month, starts with the vote fix. *(Both changed on 7 December; see the next section.)*

### The second answer, live (7 December 2026)

*Added 2026-12-07.* The agent still answers every question at home first, with its local model.
Since 7 December the owner can ask for a **second answer from a small hosted model**, on any home
answer, with one click (a cloud reaction under it) or by typing the request. Only listed people
can ask. The automatic path, which would send a question out when the home answer fails a fixed
check, stays off for a week while the agent only logs when it *would* have asked; then the owner
decides, with a side-by-side report of the home and hosted answers for the questions the owner marked.
The answers themselves are not published, only counts and costs.

**What may leave, decided in code.** Before anything leaves the house, a filter runs on every
message of every round of the conversation, the results of the agent's own tools included:

- addresses, host names with ports and private links are replaced with placeholders, and version
  strings are removed;
- a value shaped like a secret stops the whole call, and the question stays at home;
- a question about people's login data is refused, and the login service's tool is not offered;
- raw log lines never leave. The agent reads logs only as summaries written by code (counts,
  levels, error names from a fixed list), since 4 December, and never queries the login service's
  logs at all.

Each decision is one line in a log: the data class, whether it went, what was replaced or refused
(by kind and count, never the text), the cost, the tokens and the seconds.

**Hard caps.** One dollar and 60 calls a day, twenty dollars a month, and a size limit per call,
kept in a ledger that refuses the call when it cannot be read, and an off switch the router reads
before every call (flipping it from a phone is planned and not yet tried). Behind them, the plan's own monthly credit is the last stop.

**The first real example (7 December, evening).** The owner asked whether the warning app's logs held
any errors. The home answer came from the code-written summary: 20 lines, all informational, no error
names, and the log text withheld, as the rule says. The hosted answer gave the same facts with context
the home answer lacked, from the agent's overview of the cluster. Its log line shows the filter at
work: **12 addresses and 25 version strings replaced, nothing refused** (there was nothing secret in
it), about a tenth of a cent, 2.4 seconds.

**Also new since the last section.** The agent's "all ready" count now covers the whole cluster,
35 workloads in 17 namespaces (it was 29), the system namespace and the database clusters
included; when the list of databases cannot be read, the post and the model both say *unknown,
not healthy*, never healthy. Its token for the code host is read-only, for one repository, with
its expiry tracked as a dated deadline.

**What this does not show.** It shows the filter replacing addresses and versions on a live call.
It does not yet show, on the live machine, a secret refused, a login question refused, a cap
stopping a call, or the off switch flipped; the filter's refusals are tested in code only. One
example is not a comparison: whether the hosted model is the better second opinion is what the measuring week
and the side-by-side report are for.

---

## Honest limits

*Written for V1.0, as last read 2026-10-30. The agent is back since 2026-11-25, read-only; the first
bullet holds for it too (one instance), and the second and last describe V1.0's approved actions, which
were not carried over (decided 2026-11-22).*

- **It is one instance.** Losing it degrades autonomy, not availability, which is why it is
  ranked below the storage and registry gaps rather than above them.
- **It proposes far more than it applies.** The unattended surface is intentionally the
  boring end of the action space, and that is the design working, not a shortfall. Every call
  and every executed action is recorded since 2026-10-26, so the counts of proposals approved,
  rejected and expired now begin to exist; there are not yet enough days of them to publish.
- **A small local model is not an engineer.** It is good at saying "these three facts are
  related" at 3am. It is not good at deciding whether the related facts justify an outage.
- **None of it proves reachability or intent.** The agent reasons over the same signals a
  human would read, with the same limits those signals have.
- **The approval channel is a third-party messaging service.** If it is down, gated actions
  cannot be approved, and today that means all remediation, because auto-apply is off. Once
  it is armed, additive ones will still run.

---

## Read next

The delivery pages linked here also describe V1.0 unless they say otherwise.

- **[High availability, audited](reliability.md)**: the single-fault inventory and the drain
  that removed its own control surface.
- **[DevSecOps, end to end](devsecops.md)**: the gates, and the derived-scope principle.
- **[AI in development](ai-dev.md)**: the other half, a cloud model as a reviewed peer.

---

<sub>Written for publication. No hostnames, addresses, credential locations or channel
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
