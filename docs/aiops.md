---
title: Alerting and monitoring — two models, one human
tldr_what: "The AI next to the platform: since 2026-11-25 a read-only agent outside the cluster answers questions about it, a small hosted model gives a second answer on the owner's click, four alerts watch the agent, and seven daily live guards check the site. V1.0's agent, with a local model, a narrow write path and a grader, is on History."
tldr_why: "An agent near production is only as good as what it is allowed to do and what watches it. This one reads and answers, and executes nothing; changes reach the platform only through git. A quiet failure on 2026-12-12 (14 hours of failed reads, no alert) added a fourth alert: a healthy process is not a working reader."
tldr_use: "A design to borrow for an AI near production: read-only first, a filter in code before anything leaves the house, hard spend caps, golden cases with held-out questions, and an alert on the agent's last good read, not only on its process."
reread: 2026-12-14
body_read: 2026-12-14
summary:
  - "**What it is (read 2026-12-14):** a read-only operations agent since 2026-11-25, on a machine outside the cluster, with a read-only token that cannot read secrets. It answers questions and executes nothing; its action switches are off. Decided 2026-11-22: V1.0's approved actions are not carried over, because an agent acting through chat approvals conflicts with 'git is the only way'."
  - "**The second answer (since 2026-12-07):** the owner can ask a small hosted model for a second answer to any home answer, with one click. A filter in code removes addresses and versions and refuses secrets, raw log lines and login data before anything leaves; hard caps hold the spend; each call is logged; the automatic path stays off ([below](#the-second-answer-live-7-december-2026))."
  - "**What watches it:** four alerts (agent unreachable, model server down, no good poll for two hours, and since 2026-12-14 no good read of the cluster for two hours), and seven daily live guards of the site since 2026-12-12, whose missed-run alarm was proven on 2026-12-14."
  - "**Not built (2026-12-14):** paging a person (alerts reach a chat channel), the monthly graded sample of posts (the first vote arrived 2026-12-07), and the eight rules for AI in production. A clean daily drift result is still owed."
  - "**V1.0's agent** (a local model that proposed fixes, a cloud grader, an allowlisted write path, the 26 October review of its first 96 summaries) is kept whole and dated on [History](history.html#v10-operations-agent-a-narrow-audited-write-path)."
---

# The operations agent: read-only, watched, outside the cluster

{% include tldr.html %}

{% include in-short.html %}

> **Read 2026-12-14.** The agent and its alerting loop on V2.0. Alerts from the cluster reach a chat channel since
> 2026-11-16, and an outside dead-man's switch watches the alert heartbeat; nothing pages a person, waits for an
> acknowledgement or escalates. The home CI runner's liveness check posts to the new cluster's alert manager. The
> objective for AI in production (eight rules: approval before change, a closed action list, facts written by code,
> blind sources reported as unknown, a monthly graded sample, and so on) has 0 of 8 built. V1.0's agent, which could
> act on a cluster through a narrow allowlisted path, is on
> [History](history.html#v10-operations-agent-a-narrow-audited-write-path).

This is the run-time half of a two-part practice. [The dev-time half](ai-dev.html) is a cloud model as a reviewed
engineering peer, deliberately a different model, in a different place, for a different reason.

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

### Since 2026-12-12: a fourth alert and the daily live guards

**A fourth alert, after a quiet failure (2026-12-14).** On 2026-12-12 a patch update of the agent's language runtime on
the Mac dropped the operating system's permission for it to reach the local network. For 14 hours every read of the
cluster failed, while the agent kept finishing its polls and the metrics store kept scraping it, so none of the three
alerts fired. Since 2026-12-14 the agent exports the time of its last good read of the cluster, and an alert fires when
that is more than two hours old; it is tested against recorded series and has not fired live yet. The lesson is written
down in the private repository: a healthy process is not a working reader.

**The daily live guards (since 2026-12-12).** On the same Mac, seven read-only checks of the live site run every morning,
with a reader of their own that cannot read secrets; each failing check raises an alert. The first run found three faults
in the checks and none in the site. On 2026-12-14 the job was taken out so that one daily run was missed; its missed-run
alarm fired on time, 26 hours after the last run, and cleared 35 seconds after the next run. A clean daily result from the drift check among them is still owed.

---

## Honest limits

*First written for V1.0 on 2026-10-30; re-read for today's read-only agent on 2026-12-14. The two limits that were
about V1.0's approved actions moved to History with it.*

- **It is one instance.** Losing it degrades autonomy, not availability, which is why it is
  ranked below the storage and registry gaps rather than above them.
- **A small local model is not an engineer.** It is good at saying "these three facts are
  related" at 3am. It is not good at deciding whether the related facts justify an outage.
- **None of it proves reachability or intent.** The agent reasons over the same signals a
  human would read, with the same limits those signals have.
- **The alerts reach a chat channel, and only that.** If the chat service is down, the alerts and the agent's
  answers wait; nothing pages a person.

---

## Read next

- **[V1.0's agent](history.html#v10-operations-agent-a-narrow-audited-write-path)**: the write path, the grader and
  the review of 26 October, kept as history.
- **[High availability, audited](reliability.md)**: the failure scenarios and the single-points register.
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
