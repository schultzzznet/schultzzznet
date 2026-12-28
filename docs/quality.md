---
title: Testing, quality gates, and grading our own maturity
tldr_what: "What stops a change from merging on the platform, how the tests prove themselves, and how the platform grades its own maturity: against written objectives, with counts of what is built, partly built and not built."
tldr_why: "The counts are not flattering: 4 of 133 rules are fully built, and the platform gives itself 2.37 of 5. A thing that is built but was never seen working earns nothing."
tldr_use: "A way to measure platform maturity that a script can recount, and a reminder to read your merge rules back from the code host rather than trusting the settings screen."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What stops a merge (2026-12-28):** a pull request and three required checks, for administrators too. One of the three waits for the app's own tests and for the test cluster of the part that was touched. No second person approves: there is one maintainer."
  - "**Contract tests** throw made-up but legal input at Warn while it runs. They found eight real faults when they were added, all fixed. Loc8 and Talk do not have them yet."
  - "**The grade:** 2.37 of 5 on 2026-12-08, where only what was seen working counts. On 2026-12-26, 4 of 133 rules were built, 33 partly and 96 not. The quarter is scored in January. V1.0's grades are on [History](history.html#v10-self-grades-the-ladder-the-radar-and-the-portfolio)."
  - "**Not built:** mutation testing of the apps, a load generator, a version that goes back by itself, and crash reports from the phones. A third backup copy lies outside the house since 2026-11-17; no restore from it has been tried."
---

{% assign s = site.data.stats -%}
{% assign p = site.data.progress -%}
{% assign c = p.counts -%}

# What actually gates a merge, and how the platform scores itself

{% include tldr.html %}

{% include in-short.html %}

![gates](https://img.shields.io/badge/main-protected%20%C2%B7%20PR%20%2B%203%20required%20checks-2088FF?logo=githubactions&logoColor=white)
![contract](https://img.shields.io/badge/API%20contract%20fuzzing-8%20real%20faults%20found%20and%20fixed%20when%20added-8A2BE2)
![register](https://img.shields.io/badge/rules%20built-{{ c.rules_built }}%20of%20{{ c.rules_total }}%20on%20{{ p.as_of | replace: "-", "--" }}-orange)

A gate nobody can fail is decoration. The security gates are on [DevSecOps](devsecops.html); this page is about the ones that
stop a change for its quality, and about how we grade ourselves. V1.0 means the old platform, retired on 2026-11-10.

---

## What stops a merge

The server refuses, for everybody, the owner included:

- a change to main without a **pull request**;
- a pull request without **three green checks**: the main check, the line that names the objectives it touches, and one that
  sums up all the others (`ci-gate`);
- anything but one squashed commit on a straight history.

`ci-gate` is green only when every check the change needs is green. That includes the tests of the app that was touched, and a run on a
throwaway test cluster (a kind gate) for the platform and for each of the three apps. It never counts a cancelled check as a pass.
Some gates still only advise, such as the ones for the live stream trial, the AI model and other makers' signatures.

**What it does not do.** Nobody has to approve: one person writes and merges with one login. A review by risk, with a second
reviewer that is not the author, was accepted on 2026-11-23 and is not built. The merges go through one queue, run by a script. The full set of
test clusters on main after each merge, with only an all-green commit going live, is **planned**
([How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk)).

**How we know.** The rules were tried on a throwaway branch on 2026-11-08; main's own were read, not attacked. In the first six days 76 of 77
commits went through a pull request. `ci-gate` became required on 2026-12-10. It had waited a month for one reason: after a cancelled run the old red result
wins over the new green one ([Proof B](how-we-work.html#proof-b-the-cancelled-required-check)). Whether that can still hold a merge
has not been tried again.

**V1.0** could not enforce any of this on its hosting plan. Red was a convention, and this page said "blocks" until it was corrected on 2026-10-09.

---

## Two speeds, on purpose

```mermaid
flowchart LR
  subgraph FAST["Fast: every pull request"]
    A["compile · unit tests<br/>formatting · static checks<br/>secret scan · documentation checks"]
  end
  subgraph KIND["Heavier: only the part that changed"]
    B["a throwaway cluster is built<br/>sign-in, contract tests,<br/>pods killed under load"]
  end
  subgraph SLOW["Nightly mutation tests: planned"]
    C["change the code on purpose,<br/>see whether a test notices"]
  end
  FAST --> M["holds the merge"]
  KIND --> M
```

Some checks are too slow for every change, and a slow line makes changes bigger. So the quick ones run always, and the heavy ones
only where something changed.

**The slow lane does not exist yet.** No job runs mutation tests on the apps. On V1.0 they ran at night and never stopped a merge: the scores were 28, 37
and 39% (2026-08-26) against floors of 25, 35 and 35%, and six of the last eight nights were red (2026-10-09). Test coverage has not been measured on the
new platform. On V1.0 one service had 44.7% and passed, and one had 67.6% and failed, because the gate looked at new code only (2026-08-10).

Updates of what we build on have a lane of their own: patches and rebuilt images merge themselves once every check is green, and the rest waits for a person
([how an update gets in](update.html)).

---

## The contract-testing story, and the trap inside it

Each backend has a written contract (OpenAPI). A tool makes up input that the contract allows, throws it at the *running* service,
and checks that each answer is one the contract promised.

**Now:** Warn's contract is tested this way on its test cluster, and since 2026-12-10 that holds a merge. When it was added (2026-11-07 to 08) it **found eight real
faults**, all fixed. A ninth, a small one, was still open when last read (2026-11-11). For Loc8 and Talk a
test holds the contract to the code; the made-up input is owed for Loc8 and not built for Talk.

**V1.0, the instructive part.** The first run covered 132 operations and gave 496 findings, of which 8 were server errors. Not one operation said which
errors it could return, so most findings only meant "you never told me about this answer".

- **The wrong fix** is to write down every status code until the tool is quiet. It hides the few real faults, and the next reader thinks the noise was normal.
- **The right fix** is to describe the few shared places that produce the errors. That corrects every operation behind them and leaves the real faults visible.

Read what a finding says before you count it.

---

## Load, going back, and breaking things

- **Load.** Nothing puts load on the live platform, so there is no figure for what it can carry. One scored test on a test cluster (2026-11-11) passed in
  part, because its baseline came from a busy machine. A small standing load is planned.
- **Scaling.** {{ s.cluster.hpas }} parts scale by themselves on processor use ({{ s.generated_at | date: "%Y-%m-%d" }}). Nobody has loaded them to see it.
- **Going back** means undoing the change in git; Flux then puts the old state back. It was shown on a test cluster. There is no record of it on a live failure.
- **A version that is watched and goes back by itself** is planned. Two full environments side by side were decided against (2026-12-10).
- **Failures on purpose** are done by hand, not on a schedule: {{ p.drills[0].run }} software drills and {{ p.drills[1].run }} power-offs on the live site, with {{ p.drills[0].passed }} and {{ p.drills[1].passed }} passed. No acknowledged write was lost
  ([High availability](reliability.html)).

---

## A gap closed by refusing to close it

On 2026-08-10 we turned down a tool that keeps a cluster equal to git: it solved problems of many teams, and there was one person. The refusal had
a condition for looking again: a second maintainer, or settings seen to drift. They drifted twice, on 2026-09-29 and 2026-10-03. The question was opened again on 2026-10-24, and Flux has
run since 2026-11-10 ([the whole story](choices.html#the-worked-example-argocd-and-flux-a-reopened-decision)).

A refusal without such a condition is only putting it off. A condition nobody watches is not much better.

---

## Checks that the documentation is not lying

Pages rot without a sound. Nothing fails when a diagram shows what changed six weeks ago. So check scripts compare the pages with the inventory on every pull
request, and a script writes the status page. That does not catch everything: on 2026-12-28 readers found many pages here a month behind, this one too.

V1.0 had one command for it: 48 of 49 claims held on 2026-10-09. It did not move. Its most useful check asked whether the images **running right now** were signed, and it taught
four things:

- **Check the thing, not its label.** A tag can be moved. Look up the exact build that runs, and check that.
- **A check that never failed is not known to work.** Give it the wrong key and see everything go red. Then give the right one back.
- **A check that cannot look must fail.** "I did not look" and "all is well" may not have the same colour.
- **Read the error, not only the exit code.** The first run called every image unsigned. The tool had looked for an entry in a public log that our kind of signing never makes.

---

## Grading our own maturity

**Counts, from the platform's own status page ({{ p.as_of }}):**

| What | Count | Of which |
|---|---|---|
| Steps of the build order | {{ c.steps_total }} | {{ c.steps_done }} done, {{ c.steps_done_on_kind }} on a test cluster only, {{ c.steps_partly }} partly, {{ c.steps_not_started }} not started, {{ c.steps_gated }} waits for a condition |
| Rules under the objectives | {{ c.rules_total }} | {{ c.rules_built }} built, {{ c.rules_partly }} partly, {{ c.rules_not_built }} not |
| Run records | {{ c.records }} | {{ c.records_pass }} pass, {{ c.records_partial }} in part, {{ c.records_fail }} fail, {{ c.records_note }} notes |

**The grade: 2.37 of 5 on 2026-12-08,** against a proposed target of 4.24. Only what was seen working counts; merged is not enough. We grade ourselves, so take it as a
list of what to prove next. The quarter's goals are active since the same day. The quarter ends on 2026-12-31 and is scored in January.

## Self-grades of V1.0 (2026-08-06 to 2026-10-18)

They were largely judgement, not proof, so they do not compare with the grade above. They are kept whole on
[History](history.html#v10-self-grades-the-ladder-the-radar-and-the-portfolio).

---

## Honest gaps

Those above, and these (2026-12-28):

- **The backup copy outside the house is untested.** This third copy exists since 2026-11-17, and no restore from it has been tried. A weekly test restores the databases of Warn, Loc8 and the sign-in service; the last
  passes on record are of 2026-12-16. Talk's joined on 2026-12-28 and passed its first run, started by hand. Only the newest backup is tested: on 2026-11-24 an older one stopped early.
- **Not every refusal was seen at home.** An unsigned image was refused there (2026-11-20, in dry runs). One signed with a wrong key was refused on a test cluster only.
- **Monitoring failed at its first start** on the live cluster (2026-11-11), because a namespace was missing. It was fixed the same day.
- **Traces are collected, and there is no record that anybody has read one.**
- **Nothing pages a person.** Alerts reach a chat channel, and an outside watchdog notices when they stop.
- **The rebuild was not hands-off.** It was done once on the real machines (2026-11-10), by scripts, with a person watching. The rehearsal covered one kind of
  Linux only.
- **No crash reports from the phone apps.** We learn of a crash when somebody says so.

---

## Read next

- **[DevSecOps](devsecops.html)**: the security half of the gates.
- **[AI in development](ai-dev.html)**: the same gates, whoever or whatever wrote the change.
- **[High availability](reliability.html)**: the failure drills, one by one.
- **[Status](status.html)**: the counted figures, with the method beside each.

---

<sub>Written for publication. Machines, addresses, hostnames and credential locations are
absent by construction and enforced by a guard that fails the build.</sub>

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
