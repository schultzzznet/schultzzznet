---
title: Testing, quality gates, and grading our own maturity
tldr_what: "What actually stops a change from merging on the platform, read from the code host's own settings, and how the platform scores its maturity: against written objectives, with a generated count of rules built, partly built and not built."
tldr_why: "The protection on main was tested on a throwaway branch, not on main itself, and the page says so. The old self-grades (a 3.47 radar, a 2.72 portfolio) are kept, dated, and explicitly not counted as current."
tldr_use: "A way to measure platform maturity that a script can recount, and a reminder to read your merge rules back from the API rather than trusting the settings screen."
reread: 2026-12-14
body_read: 2026-11-26
summary:
  - "**What stops a merge (read from the hosting API, 2026-11-08):** the main branch is protected: a pull request, two named checks, linear history, administrators bound. Proven on 2026-11-08 on a throwaway branch; main's own was not tested. Then only those two checks were required; since 2026-12-10 the aggregate `ci-gate` is the third, and through it the location app's kind gate holds that app's merges."
  - "**Maturity is scored against objectives, not a ladder:** the generated status of 2026-11-26 counts 12 build-order steps (2 done, 2 done on a local cluster, 5 partly, 2 not started, 1 gated) and 110 rules (3 built, 20 partly, 87 not built). See [Progress](progress.html)."
  - "**Old grades are dated, not current:** the 3.47 radar, the 2.72 portfolio, the ladder and the 3-of-5 second opinion belong to V1.0 (2026-08-06 to 2026-10-18) and moved to [History](history.html#v10-self-grades-the-ladder-the-radar-and-the-portfolio) on 2026-12-14."
  - "**Not built yet:** mutation testing, a load generator, blue/green and canary. There is no record that a trace has been read. The cluster was built on 2026-11-10, so nothing here is an uptime claim."
---

{% assign s = site.data.stats -%}

# What actually gates a merge, and how the platform scores itself

{% include tldr.html %}

{% include in-short.html %}

![gates](https://img.shields.io/badge/main-protected%20%C2%B7%20PR%20%2B%202%20required%20checks-2088FF?logo=githubactions&logoColor=white)
![contract](https://img.shields.io/badge/API%20contract%20fuzzing-8%20real%20faults%20found%20and%20fixed%20when%20added-8A2BE2)
![register](https://img.shields.io/badge/rules%20built-3%20of%20110%20as%20of%202026%E2%80%9111%E2%80%9126-orange)

A gate nobody can fail is decoration. This page is the other side of
[the security gate table](devsecops.md): what stops a merge for a *quality* reason, what only
advises, and, because a platform that measures everything else and exempts itself would be
worth less than one that doesn't, how it scores its own maturity, weaknesses included.

**Which platform this page describes.** On 2026-11-10 V1.0 was torn down and a new one was brought up in a new repository on 2026-11-10 and 2026-11-11. This page was read in full against it on 2026-11-26. Statements about the new one carry a date and a status word: *proven*, *built*, *planned* or *open* (defined once on [how we work](how-we-work.html)). Everything from before is under a heading that says **V1.0**, with its own date, and is never presented as current. When this paragraph was written on 2026-11-11, the generated counts of the new repository's decision records, run records, workflow files and test methods were **not measured yet** ([how figures are measured](status.md)). The register in the maturity section below is the only count used here.

---

## What stops a merge: the new platform (read 2026-11-08, proved on a throwaway branch; aggregate-gate finding 2026-11-10)

Unlike V1.0, **the server now refuses**. Read from the hosting API on 2026-11-08 and shown on a throwaway branch:

- a **pull request is required** to change main, with **two named checks** required to pass (the main check job and an objectives-line check) and the branch must be up to date with main (turned off 2026-12-09, see the update below);
- **zero approvals** are required (one maintainer), but **administrators are bound** by every rule, including the owner;
- **history is linear**, and squash is the only merge method;
- there is **no merge queue**.

*Update 2026-12-10:* the up-to-date rule was turned off on 2026-12-09 for speed, and a serial merge train, run by a script, had taken the place of a merge queue. On 2026-12-10 I decided the next shape: every check runs before the merge, the two required checks stay required and the app tests, image scan and manifest render are to become required; the touched area's local-cluster (kind) gate stays before the merge too, the full set of kind gates runs on the newest main commit after it, and a promotion gate moves the live site only to an all-green commit. *Update 2026-12-13:* `ci-gate` became the third required check on 2026-12-10, and the location app's kind gate now holds that app's merges; the rest of the design is **planned**; it is on [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk).

**On 2026-11-11 only two checks were required: the main check job and the objectives-line check.** An aggregate gate job exists. It runs always and fails if any check it needs failed, was cancelled or did not run. It was not a required check until 2026-12-10. A test on 2026-11-10 ("proof B") found why it cannot simply be switched on: after a runner fallback one commit carries two results, a red one from the cancelled run and a green one from the re-dispatched run, and the **red result wins**, so the pull request stays blocked until the original run is re-run in full. The watchdog has to change first. It became the third required check on 2026-12-10; whether the stale-red case can still hold a merge has not been re-tested. Since 2026-11-12 every pull request job runs at home, one throwaway VM per job. Zero approvals are still required on 2026-11-26: one human login authors and merges, and a proposal for review routed by risk (the owner plus a reviewer agent with its own identity) is proposed, not built.

**The consequence, stated plainly.** On 2026-11-26 the local-cluster gate (which carries the contract fuzzing), the app build and test, and the aggregate gate were **advisory**. *Update 2026-12-14:* the aggregate gate is required since 2026-12-10, and through it the location app's kind gate holds that app's merges. A red test in the reference app, or a broken manifest the required checks do not cover, can still be merged on green required checks. Making the app tests, the image scan and the manifest render required checks is decided and **planned** ([How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk)).

**The result in practice (2026-11-11):** 76 of the first 77 commits, in the first six days of the repository, went through a pull request. Status: **proven** on 2026-11-08 for the rules as read; not seen over time, because six days is not a track record.

**V1.0 (until 2026-11-10).** Branch protection could not be enforced on that repository's hosting plan (the API refused the request, checked 2026-10-09), so "blocking" meant red by convention and nothing on the server stopped a direct push. That was a weaker thing than a gate, and this page had said "blocks" unqualified until the 2026-10-09 retraction. The new repository is in a different position, which is why the rule above exists at all.

---

## Two speeds, on purpose

```mermaid
flowchart LR
  subgraph FAST["Fast lane: every push and PR"]
    A["compile · unit tests<br/>formatting · static checks<br/>secret scan · documentation checks"]
  end
  subgraph KIND["Local-cluster gate: per change"]
    B["a throwaway cluster is built<br/>contract fuzzing against the OpenAPI<br/>backup and restore through git"]
  end
  subgraph SLOW["Nightly slow lane: planned, not built"]
    C["mutation testing<br/>dependency sweep"]
  end
  FAST --> M["minutes"]
  KIND --> N["longer, advisory today"]
```

*Update 2026-12-10:* the same idea now shapes delivery as a whole. I decided on 2026-12-10 that the heavy kind gates run by path before a merge (only the area a change touches) and in full on main after it, with a promotion gate in front of the live site; no rule is loosened to get there (**planned**, [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk)).

The split exists because the thorough version of some checks is too slow to run on
every commit without destroying the feedback loop that makes small, frequent changes safe.
The idea survives the move: a fast lane on every push, a heavier gate on a throwaway local cluster, and a slow lane for what is too expensive for either. **The slow lane does not exist yet.** Status, 2026-11-26: **no job runs mutation testing** on the new repository (the reference app's build file carries the plugin; no workflow calls it), so it is **planned**. Dependency updates are configured (Renovate) but held for the owner's approval, so there is no running sweep either (open).

**V1.0 (until 2026-11-10), kept as history.** Mutation testing ran nightly against per-app floors of 25, 35 and 35%, never blocked a pull request, and the job was red on six of the last eight scheduled nights as of 2026-10-09 (the recorded scores were 28, 37 and 39%, dated 2026-08-26). Coverage on a read of the old dashboard on 2026-08-10 had one service at 44.7% and clearing its gate and the one at 67.6% failing, on new-code rules: the gate working as designed. None of those figures describe the new platform, and **the new reference application's own test suite has not been counted in them**. Its coverage is **not measured yet**.

---

## The contract-testing story, and the trap inside it

Every backend publishes an OpenAPI specification, and a property-based tester throws
generated, spec-legal inputs at the *running* service and checks the response matches what
the spec promises, not just that the endpoint returns something.

**On the new platform (2026-11-10 move review):** contract fuzzing against the reference app's OpenAPI document is part of the local-cluster gate, which is advisory (see above). When the fuzz was added (about 2026-11-07 to 2026-11-08) it **found eight real faults** in the reference app's contract, and they were fixed. One further fault, a repeated query parameter that the contract forbids but the app accepts, was found in a later CI run on 2026-11-08 and was **open** with no owner when last read (2026-11-11). Status: **proven** (2026-11-08) to find faults; whether eight is most of them is unknown. That is the value of the exercise: a hand-written specification describes intent, and a service under generated input shows what it does.

**V1.0 (2026-09 to 2026-10), the instructive part.** The first real run there had 132 documented operations and 496 conformance findings, 8 of them server errors. Precisely zero operations carried an explicit response-code annotation, so every response type was auto-derived from a method signature, which only describes the success path. Most findings were the tool correctly saying *"you never told me this endpoint could return this,"* not defects. That is a trap with a wrong exit and a right one:

- **The wrong fix** is annotating every documented status code until the tool stops complaining, which launders a handful of real defects into a sea of newly "documented" ones and teaches the next reader that the noisy baseline was always normal.
- **The right fix** is annotating the small number of shared exception-handler classes that produce the error responses, which fixes the specification for every endpoint behind them and leaves the genuine defects visible.

The lesson was carried to the new gate: read what a finding says before counting it.

---

## Load, autoscaling, and the difference between reacting and deciding

**Status, 2026-11-26: there is no load generator on the live platform** (V1.0's in-cluster generator went with it), so no live load figure exists and none is claimed. A scored load test exists on a throwaway local cluster: its one record (2026-11-11) is **partial**, because its baseline was taken on a busy machine. A small standing load against the reference app was decided on 2026-11-22 and is **planned**. Autoscaling is horizontal pod autoscaling on CPU: 2 autoscalers existed when read from the API on 2026-11-11 (cluster DNS and the reference app), reacting to CPU only; cluster DNS runs on every node since 2026-11-20, and the autoscaler count has not been re-read since. Nobody has loaded them to see that they scale, so the status is **built**.

**Progressive delivery is the other side of the same honesty.** Deployments are a plain rolling update. **Rollback now means a git revert**: the in-cluster reconciler (Flux, installed since 2026-11-10) puts back whatever git says, so a hand-run rollout undo would be reverted by the reconciler. That is a cleaner rule than V1.0's, where a manual rollback did not touch git and the next deploy would reinstate the bad version; it is also less drilled: a revert through git was shown on a local cluster before the real one, and **not yet exercised on a live failure** (2026-11-11, not re-checked since). **Blue/green and canary rollout with automatic analysis are not built.**

**Chaos (2026-11-26):** there is **no scheduled failure injection** on the real platform; it is **planned**. Failures are injected by hand, as drills: 17 software failure drills on 2026-11-16 and 17 (15 passed, none lost an acknowledged write), and power-off drills of worker machines on 2026-11-19 and 2026-11-25. Each scenario is rehearsed on a simulated home-shaped cluster before it runs live (rule since 2026-11-20). The drills are on [high availability, audited](reliability.md).

---

## A gap closed by refusing to close it

Not every open item on the roadmap is a thing waiting to be built. One of the more useful
entries was a **rejection**.

A cluster-state reconciler that continuously re-applies the git-declared state was evaluated and turned down on 2026-08-10 **on principle, not deferred**, because the problems it solves (several teams stepping on each other's changes, pull-based reconciliation across many operators) did not exist at single-maintainer scale. The rejection carried its own reopen condition, written down: **a second maintainer arriving, or configuration observed drifting in practice.** The second half was met more than once (pin drift on 2026-09-29, a DNS deployment disagreeing with git on 2026-10-03), and the decision was reopened on 24 October 2026.

**Outcome, 2026-11-10: the Flux decision is made and Flux is installed.** It runs on the new platform, pull-based, with prune on, and the 2026-12-01 decision date was met early. The history stays because the lesson is unchanged: a decision without a stated trigger to revisit it is procrastination wearing a decision's clothes, and a trigger that fires without anyone looking is not much better. Status: **built**, and reconciling since 2026-11-10; the live Ready count changes with every merge, so it is on [the status page](status.html) and not here. The one failure I saw on 2026-11-11 was the new monitoring tenant (see the gaps below). See [the choices page](choices.html#the-worked-example-argocd-and-flux-a-reopened-decision).

---

## Assertions that the documentation is not lying

Documentation rots silently. Nothing errors when a diagram describes a topology that changed
six weeks ago, and the person best placed to notice is the one who already believes the
diagram.

**V1.0 (until 2026-11-10):** a single command lived in the old repository that re-derived claims from the live system (inventory against the node list, pinned versions against what was running, the public-edge allowlist, four scheduled jobs). Its last recorded count on 2026-10-09 was 49 assertions with 48 holding. That command did not move.

**On the new platform (2026-11-11):** documentation is asserted against the inventory by **check scripts** run in the pull-request checks, and a **generated status page** states what the checks found. Status: **built**. On 2026-11-11 the checks were days old and had not yet caught a lie that a person did not find first, so they were not yet seen to be good at it; that has not been re-counted since.

One check on V1.0 is worth describing, because building it taught more than running it. The
delivery pipeline signed every image and verified the signature before deploying, but nothing checked whether the images **actually running right now** were signed. Four lessons fell out, and they apply to the new checks too:

**Verify the thing, not the label.** The obvious implementation verifies the image tag. A tag can be overwritten, so that proves something about whatever it points to *now*. The check resolved each container's actual digest and verified that.

**A check that has never failed is not known to work.** It was mutation-tested: pointed at the wrong signing key to confirm everything was reported unsigned, then pointed back. Both directions, or it is decoration.

**An inert check is worse than an absent one.** If the tool or the key is missing, the check *fails loudly* rather than skipping. A green line that means "I didn't look" is indistinguishable from one that means "I looked and it's fine".

**The first result was wrong, and reporting it would have caused a fire drill.** The initial run said every first-party image was unsigned: a tooling default demanded a public transparency-log entry that offline key-based signing never produces. **Reading the actual error instead of the exit code was the difference between a correct finding and an alarming false one.**

---

## Grading our own maturity: the new platform

The new platform is **not scored on the old ladder**. It is scored against its own objectives and key results, and **that page is still a draft with no start date**, so there is no headline index to publish and none is invented. The objectives page was still a draft on 2026-11-26. What exists is a generated register, the status file of 2026-11-26, that counts what has actually been done:

| Register | Count | Breakdown |
|---|---|---|
| Plan steps | 12 | 2 done, 2 done on a local cluster only, 5 partly, 2 not started, 1 gated |
| Rules (the written-down requirements) | 110 | 3 built, 20 partly, 87 not built |
| Run records | 136 | 100 pass |

Read honestly: **the platform is early.** On 2026-11-26 three of 110 rules are fully built, and most of what the earlier pages call "built" is a first version, days or a few weeks old. Of the 136 run records, 100 pass; 23 record a fail and 2 are notes, and the rest did not pass either. They are counted rather than hidden. The December 2026 re-grade was the previous repository's plan and does not apply: **no dated re-grade of the new platform is scheduled until the objectives page has a start date** (open).

---

## Self-grades of V1.0 (2026-08-06 to 2026-10-18)

*Moved on 2026-12-14.* The ladder, the 3.47 radar, the 2.72 portfolio and the 3-of-5 second opinion are kept whole and
dated on [History](history.html#v10-self-grades-the-ladder-the-radar-and-the-portfolio). None of them is a grade of
the new platform.

## Honest gaps

Status as of 2026-11-26, on the new platform unless stated.

- **No job runs mutation testing, and dependency updates are held** for the owner's approval (2026-11-26; planned and open). V1.0 had both as advisory jobs.
- **The aggregate gate job is deliberately not a required check yet**, and neither are the local-cluster gate or the app build and test (advisory). Proof B (2026-11-10) found that a red result from a cancelled run wins over a green re-run; the fix was open on 2026-11-11 and the gate is still not required on 2026-11-26. Branch protection itself is proven only for the rules as read.
- **Rollback is a git revert**, shown on a local cluster, not used on a live failure as of 2026-11-11 (not re-checked). Blue/green and canary are not built.
- **No load generator on the live platform** (2026-11-26), so no capacity figure; a scored test on a local cluster is partial, and autoscaling is built.
- **Tracing is built.** A trace backend runs, and a trace collector in front of it is merged and applied with it (read from git 2026-11-26). There is no record that a trace has been read, and the trace-to-log link and a restart test are not recorded. The monitoring tenant was merged on 2026-11-11. Its first live run (2026-11-11) failed on a missing-namespace defect in the node exporter manifests, the fix landed the same day, and at 07:00 UTC its pods were Running. Metrics run on two replicas since 2026-11-19, and alerts reach a chat channel since 2026-11-16, watched by one outside dead-man's switch; nothing pages a person (2026-11-26). The alert-rule and dashboard counts are not on this page.
- **Admission is enforced, not yet fully tested.** The earlier gap, "signing is verified in the pipeline, not at admission", is **no longer true**: admission rules run in Deny mode since 2026-11-10, the baseline pod policy since 2026-11-21, on three admission replicas since 2026-11-25. What is not shown on the home site is a negative test for every rule (2026-11-26); an unsigned image of our own was refused there on 2026-11-20, in dry runs. The artifact the reconciler pulls was unsigned on 2026-11-26; it is signed since 2026-12-08 and verified by Flux on the home site since 2026-12-13.
- **The rebuild was by playbook, in order, with a person watching.** It was not a hands-off rebuild, and has been done once on real hardware (2026-11-10). K3s moved to a newer minor release on 2026-11-18, node by node, by playbook. The local rehearsal on a throwaway cluster covers **one distribution only**, so a result from it says little about the differences between the real machines.
- **Backups have no off-site copy** (2026-11-26). They go to an object store on one small always-on machine, with a second copy on the house NAS since about 2026-11-24. Restore drills passed on 2026-11-10 (app database) and 2026-11-15 (login database), and on a throwaway cluster on 2026-11-22; one on 2026-11-24 passed in part, when an older backup stopped silently at a log segment the store listed but could not serve (the segment was put back).
- **No client-side crash reporting**, unchanged.
- **Identity:** the login service runs on two replicas on its own three-instance database since 2026-11-15, and account deletion through it is live since 2026-11-16. It is reachable only inside the house, and nothing is public (2026-11-26), so it is not a production claim.

---

## Read next

- **[DevSecOps, end to end](devsecops.md)**: the security half of the gate table this page's
  quality half sits beside.
- **[AI in development](ai-dev.md)**: the same no-exemption principle applied to who, or
  what, proposed the change in the first place.
- **[High availability, audited](reliability.md)**: where the rollout and failover claims in
  this page are exercised for real, not just described.
- **[Live status](status.md)**: the counted figures, with the command that produced each.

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
