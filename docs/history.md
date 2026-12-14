---
title: "History: V1.0, then V2.0"
tldr_what: "The history behind a young cluster: the platform's first version ran for 324 days from 2025-12-21, on Docker Swarm and then K3s, before the same six machines were rebuilt as V2.0 on 2026-11-10. Month by month, with numbers."
tldr_why: "2,051 commits, 226 merged pull requests and 12,937 CI runs, with a commit in every calendar month. The receipts are checkable: this public repository has described the platform since April 2026 with push times recorded by GitHub."
tldr_use: "Context for every other page, and an example of rebuilding a platform from what the old one measured or got wrong: each main change in V2.0 is traced back to a dated V1.0 lesson."
description: V1.0 ran from 2025-12-21 to 2026-11-10, and V2.0 was built on the same machines from what it taught. Month by month, dated milestones, and receipts anyone can check.
reread: 2026-12-14
body_read: 2026-11-26
summary:
  - "**What it is:** the history behind the new cluster. V1.0, the platform in the old private repository, ran for 324 days, from 2025-12-21 to 2026-11-10: Docker Swarm first, k3s beside it from 2026-04-04, Swarm retired on 2026-06-09. V2.0 was built on the same six machines on 2026-11-10 and 11."
  - "**V1.0 in numbers (frozen):** 2,051 commits on 198 days, with a commit in every calendar month from December 2025 to November 2026; 226 merged pull requests (the first gated merge was on 2026-08-06); 12,937 CI runs; 42 decision records."
  - "**Receipts you can check:** this public repository described V1.0 from 2026-04-18, with push times recorded by GitHub, and published V1.0's commit count rising from 1,749 to 1,943 in October 2026, before V2.0's repository existed."
  - "**Not claimed:** uptime. No single cluster ran 324 days: the last V1.0 cluster ran from 2026-09-04 to 2026-11-10. The monthly counts come from private repositories, so they are my report, with the method public."
  - "**Why V2.0:** each of its main changes answers something V1.0 measured or got wrong, listed [below](#what-v10-taught-and-what-v20-does-because-of-it) with dates."
  - "**V1.0 in detail ([below](#v10-in-detail), moved here 2026-12-13 and 14):** V1.0's delivery chain and satellite, its security chain (gates, scanning, the public edge, host patching, chaos), its apps, and the landing page's V1.0 figures and corrections, kept whole and dated so the pages about today can give V2.0 the focus."
---
{% assign h = site.data.history %}
{% assign v1 = h.v1 %}
{% assign rp = site.data.stats.repo %}
{% assign gen_date = site.data.stats.generated_at | slice: 0, 10 %}
{% assign repo_url = "https://github.com/schultzzznet/schultzzznet" %}
{% assign window = 0 %}{% for m in h.months %}{% assign window = window | plus: m.days %}{% endfor %}

# History: V1.0 ran for {{ v1.days }} days, and V2.0 was built from it

{% include tldr.html %}

{% include in-short.html %}

The cluster this site describes is new: it was built on {{ h.v2.built }}. The platform and the practice behind it are
not. **V1.0** is everything that ran from the old private repository, from its first commit on {{ v1.first_commit }} to
its teardown on {{ v1.retired }}: {{ v1.days }} days, a Docker Swarm cluster first, a k3s cluster beside it from
2026-04-04, Swarm retired on 2026-06-09, and the k3s cluster last rebuilt from scratch on {{ v1.last_cluster_built }}.
**V2.0** is the next step: a new private repository from {{ h.v2.first_commit }}, built on the same six machines from
{{ h.v2.built }}, and shaped by what V1.0 measured. [The diff list](versions.html) compares the two area by area; this
page is the line between them.

**What this page claims, and what it does not.** It claims a platform that ran and a practice that did not stop: a
commit in every calendar month from December 2025 to November 2026, on {{ v1.active_days }} of the
{{ window }} days from its first commit to its last
(it ran {{ v1.days }} days in all, to its teardown). It does **not** claim uptime.
No single cluster ran {{ v1.days }} days: the last V1.0 cluster ran from {{ v1.last_cluster_built }} to {{ v1.retired }},
and the one before it was wiped. An earlier version of this site said the core had been "constant for eight months";
that sentence was [removed on 2026-10-09]({{ repo_url }}/commit/15914e05770344683667d2af2ecc0fa6ab48a417), and nothing
here brings it back.

## The whole time, on one line

{{ v1.first_commit }} on the left, {{ v1.retired }} on the right. Hatched bars are dated from my private record; the
plain ones can be checked in this public repository.

<div class="hist-legend"><span class="hist-k-v1">V1.0</span><span class="hist-k-site">Public record of it</span><span class="hist-k-v2">V2.0</span></div>
<div class="hist-gantt" role="img" aria-label="Timeline from {{ v1.first_commit }} to {{ v1.retired }}">
{%- for e in h.eras %}
{%- assign left = e.from_day | times: 100.0 | divided_by: h.chart_days | round: 2 %}
{%- assign width = e.to_day | minus: e.from_day | times: 100.0 | divided_by: h.chart_days | round: 2 %}
  <div class="hist-row"><span class="hist-label">{{ e.name }}<small>{{ e.from }} to {% if e.to %}{{ e.to }}{% else %}now{% endif %}</small></span><span class="hist-track"><span class="hist-bar hist-{{ e.track }}{% if e.evidence == 'private' %} hist-private{% endif %}" style="left: {{ left }}%; width: {{ width }}%"></span></span></div>
{%- endfor %}
{%- assign t0 = v1.first_commit | date: "%s" | plus: 0 %}
{%- assign quarters = "2026-01-01,2026-04-01,2026-07-01,2026-10-01" | split: "," %}
  <div class="hist-row hist-axisrow"><span></span><span class="hist-axis">
{%- for q in quarters %}
{%- assign qd = q | date: "%s" | minus: t0 | divided_by: 86400 | times: 100.0 | divided_by: h.chart_days | round: 2 %}<span style="left: {{ qd }}%">{{ q | date: "%b %Y" }}</span>
{%- endfor %}</span></div>
</div>

## Month by month

Every figure here is written by [`scripts/gather-history.py`]({{ repo_url }}/blob/main/scripts/gather-history.py) and is
frozen: V1.0's repository has had no commit since {{ v1.last_commit }}, and a re-run must find nothing changed.
December 2025 starts on the 21st and November 2026 ends on the 5th, V1.0's last commit.

{% assign maxc = h.months | map: "commits" | sort | last %}
<table class="hist-months">
  <thead><tr><th>Month</th><th>V1.0 commits</th><th>Days with a commit</th><th>Pull requests merged</th><th>CI runs</th><th>Commits to this public repository</th></tr></thead>
  <tbody>
{%- for m in h.months %}
{%- assign w = m.commits | times: 75 | divided_by: maxc %}
    <tr><td>{{ m.month }}{% if m.days < 28 %} <small>({{ m.days }} days)</small>{% endif %}</td><td class="hist-barcell"><span class="hist-mbar" style="width: {{ w }}%"></span>{{ m.commits }}</td><td class="hist-num">{{ m.active_days }} of {{ m.days }}</td><td class="hist-num">{{ m.merged_prs }}</td><td class="hist-num">{% include thousands.html n=m.ci_runs %}</td><td class="hist-num">{{ m.site_commits }}</td></tr>
{%- endfor %}
    <tr class="hist-total"><td>All {{ h.months | size }} months</td><td>{% include thousands.html n=v1.commits %}</td><td class="hist-num">{{ v1.active_days }} of {{ window }} <small>(first to last commit)</small></td><td class="hist-num">{{ v1.merged_prs }}</td><td class="hist-num">{% include thousands.html n=v1.ci_runs %}</td><td class="hist-num">{{ h.site.commits_v1_window }}</td></tr>
  </tbody>
</table>

- **Whose clock.** Commits and days with a commit are git's clock: the committer's own, which an author can set.
  Pull requests and CI runs are GitHub's clock (UTC), which I cannot set, but the repository is private, so you cannot
  look. The last column is this public repository, which you can (see [the receipts](#receipts-anyone-can-check)).
- **Why pull requests start in August.** Until the pull-request gate of 2026-07-30 changes went straight to the main
  branch. The first gated merge was on {{ v1.first_merged_pr }}.
- **CI runs** count every run of every workflow, green or red. The first was on {{ v1.first_ci_run }}, the day after the
  first commit. They show that the pipeline ran, not that it passed.
- **Not shown:** how many hours went into it, or whether the cluster was up. Running time is evidenced only by the dated
  snapshots below and, from 2026-07-31, by an outside probe whose figures were published while V1.0 ran.

## Receipts anyone can check

The commit dates in a git repository are set by its author, so on their own they prove nothing. What a reader can check
is GitHub's own record of when a push reached this public repository: its
[activity log]({{ repo_url }}/activity) and its [Pages deployments]({{ repo_url }}/deployments)
({{ h.site.deployments_before_v2 }} of them before V2.0's repository existed, the first on
{{ h.site.first_deployment | slice: 0, 10 }} at {{ h.site.first_deployment | slice: 11, 5 }} UTC). A commit fixes its
text by its id, so the push time proves that the text was public by then.

### V1.0's own count, published while it ran

Each row is a generated stats file from before V2.0. The V1.0 figures in it are what this site published at the time;
the last column is the private repository counted today, up to the same moment.

| Measured (UTC) | Pushed, by GitHub's clock | V1.0 commits published | Repository age then | Decision records | Cluster age then | V1.0 commits counted today, to that moment |
|---|---|---|---|---|---|---|
{% for r in h.receipts -%}
| [{{ r.generated_at | slice: 0, 10 }} {{ r.generated_at | slice: 11, 5 }}]({{ repo_url }}/blob/{{ r.commit }}/docs/_data/stats.yml) | {{ r.on_github | slice: 0, 10 }} {{ r.on_github | slice: 11, 5 }} | {% include thousands.html n=r.v1_commits %} | {{ r.v1_age_days }} days | {{ r.v1_adrs }} | {{ r.cluster_age_days }} days | {% include thousands.html n=r.v1_commits_counted_now %} |
{% endfor %}

The published count rose from 1,749 to 1,943 in public between 2026-10-09 and 2026-10-27, 27 to 9 days before
V2.0's repository was created on {{ h.v2.first_commit }}. Counting the private repository today gives figures within 4 of what was published; the
difference is commits made before a measurement and pushed after it. The cluster ages are where the date of the last
V1.0 cluster build, {{ v1.last_cluster_built }}, comes from.

### GitHub's contribution graph

The owner's [GitHub profile](https://github.com/schultzzznet) shows the contribution graph with private contributions
included (the setting was switched on on 2026-11-11). It counts days and amounts only: no repository names and no content. It
is GitHub's own tally, not this site's, so it is a second, independent view of the same months. On 2026-11-11 it showed 4,254
contributions in the last year.

### What cannot be checked from outside

Public receipts start on 2026-04-18, the first push to this repository that describes the platform. The four months
before that, the monthly counts above, and every line below marked *private record* come from private repositories,
measured by a committed script whose method is public. You cannot re-run it, so they are my report, not proof.

## The timeline

Dated milestones, written by hand and kept generic: no machine names, addresses or versions. A line with a commit
links to the public text, with the time GitHub recorded its push; a commit can be later than the event it records.

### V1.0, {{ v1.first_commit }} to {{ v1.retired }}

{% for m in h.milestones %}{% if m.track == "v1" %}
- **{{ m.date }}.** {{ m.text }} {% if m.commit %}*Public:* [`{{ m.commit | slice: 0, 7 }}`]({{ repo_url }}/commit/{{ m.commit }}), pushed {{ m.on_github | slice: 0, 10 }} {{ m.on_github | slice: 11, 5 }} UTC.{% else %}*Private record.*{% endif %}
{%- endif %}{% endfor %}

### V2.0, from {{ h.v2.first_commit }}

{% for m in h.milestones %}{% if m.track == "v2" %}
- **{{ m.date }}.** {{ m.text }} {% if m.commit %}*Public:* [`{{ m.commit | slice: 0, 7 }}`]({{ repo_url }}/commit/{{ m.commit }}), pushed {{ m.on_github | slice: 0, 10 }} {{ m.on_github | slice: 11, 5 }} UTC.{% else %}*Private record.*{% endif %}
{%- endif %}{% endfor %}

The list above stops on 2026-11-11. Later V2.0 steps, read from its records on 2026-11-26: every pull request job
running at home from 2026-11-12; the login service on its own three-instance database from 2026-11-15; alerts reaching
a chat channel from 2026-11-16; 17 software failure drills on 2026-11-16 and 17 (15 pass); K3s moved to a newer minor
release on 2026-11-18, node by node, by playbook; the first power-off drills from 2026-11-19, on worker machines only; a
read-only AI operations agent from 2026-11-25. The [status page](status.html) and
[High availability](reliability.html) carry the detail.

The V2.0 repository had {{ rp.commits }} commits on {{ gen_date }} ([status](status.html)). Its own run records stay
private; [How we work](how-we-work.html) describes them.

## What V1.0 taught, and what V2.0 does because of it

V2.0 is not a restart. Each of its main changes answers something V1.0 measured or got wrong, and the organising idea,
two independent axes (what you write, and who applies it), is explained in
[How we work](how-we-work.html#two-axes-what-you-write-and-who-applies-it). The status word is the one used on the
[diff list](versions.html): proven means seen working once, on that date.

| V1.0 taught | So V2.0 | Status, 2026-11-11, re-read 2026-11-26 |
|---|---|---|
| On 2026-10-21 a second push from an out-of-date checkout rolled the cluster back to an old image, where it stayed for two days. The person running a command held the only copy of what should be there. | The cluster pulls its state from git and puts a hand edit back; no CI job holds a cluster credential. | **proven** 2026-11-10 |
| Of the hand-run steps I classified on 2026-10-27, only 19 were declarative applies a controller could own; most were checks, host automation and orchestration. | Only the cluster layer moved to declarative and pull. Checks and orchestration stay scripts, hosts stay playbooks: not fully GitOps yet. | **built**, by design |
| Image signatures were checked by scripts, not by the cluster: 6 of 7 first-party images verified on 2026-10-27, and nothing refused the seventh. | Admission refuses vendor images that are not on a pinned list, and own images without the CI signature. | **proven** once: one real refusal, 2026-11-10; an unsigned own image refused in a live probe, 2026-11-20 |
| A rebuild from blank machines was never run before the teardown. | One supervised bring-up from blank machines: about 4.5 hours from the first merge to a converged site. | **proven** once, 2026-11-10 |
| Synchronous commit was silently dropped for 23 days while the documentation said RPO 0 (2026-09-16 to 2026-10-09). | No recovery-point number is published until one is measured; a setting in a spec is not a reading. | **open** (still, 2026-11-26) |
| Learnings lived in session notes, and the 113 incidents were collected into one register only at the end (2026-11-05). | A run record goes in the same pull request as the change, failures kept: {{ rp.records }} records on {{ gen_date }}, {{ rp.records_fail }} of them fail. | **built** |
| Self-hosted runners held the admin credentials and the signing key, and hard resets and a full disk took them out. | Jobs that hold a key run on hosted runners, the signing key is limited to the main branch, and home builders get a fresh VM per job and no secrets. | **built** |
| The daily drift guard ran red from 2026-11-02 to 2026-11-09 and nobody read it. | Monitoring with alert rules from 2026-11-11; alerts reach a chat channel from 2026-11-16, with an outside dead-man's switch on the alert heartbeat. | monitoring **proven** 2026-11-11; alerts to a chat channel **proven** 2026-11-16; paging a person **open** (2026-11-26) |

It is not all forward. In 30 rows of the diff list V1.0 was better (read 2026-11-26), mostly in watching, scanning and surviving a lost
machine, and most of that is not rebuilt yet: [what V1.0 did better](versions.html#what-v10-did-better).

## How these numbers are made

`make history` in this repository runs the generator against local checkouts of both private repositories and GitHub's
API; `make history-check` measures again and fails if anything but the generation time changed. The file was generated
{{ h.generated_at | slice: 0, 10 }}. It holds counts, dates and the lines above, and passes the same leak guard as
every other page.

| Figure | How it is counted |
|---|---|
{% for pair in site.data.stats_methods.history -%}
| {{ pair[1].label }} | {{ pair[1].how }} |
{% endfor %}

Related pages: [V1.0 and V2.0: what changed](versions.html), [How we work](how-we-work.html), [status](status.html),
[one incident, in full](incident.html), [what I'd do differently](lessons.html).

## V1.0 in detail

*Added 2026-12-13; the landing page's part added 2026-12-14.* The pages that describe the platform today give V2.0 the focus. What they used to say about V1.0 is
not deleted: it moved here, unchanged in substance, each part with the dates it was written. **None of it is current.**
It is kept because the lessons outlived the machines.

### V1.0 delivery: the satellite and the old chain

*Moved from [the delivery chain](platform.html) on 2026-12-13.*

#### The satellite, as history

*V1.0, dated 2026-08-11 to 2026-10-09.* Kept because its lesson still stands.

A contract that has only ever been exercised from inside the repository that defines it is
not a contract, it is a coincidence. So one application lives in **its own repository**
and deploys onto the platform by calling the published workflow.

It is deliberately tiny: a single endpoint that returns a line of text, no database, no
identity integration. **That is the design.** The variable under test is the contract, not
the application. Its own CI is only the call to the platform's workflow; it has no tests and
no dependency automation.

It was validated end to end on 2026-08-11, 1 minute 46 seconds from push to two healthy pods. As of
2026-10-09 it is **not running**: it has no deployment in the cluster. Nothing in the
platform repository calls the published contract (`deploy-app.yml`) any more, so the
contract has no live caller. The three reference apps deploy through a separate, gated
workflow, `cd-deploy.yml`. I have not redeployed the satellite since.

What it declares in its manifest is not tiny, and that is the interesting part. None of this
is checked by the platform (verified 2026-10-09 by reading the deploy workflow):

| Declared | Value |
|---|---|
| Replicas | 2 |
| Topology spread | `maxSkew: 1` over hostname, **`DoNotSchedule`**, so one node cannot hold both |
| Disruption budget | at least one replica always available |
| Resources | CPU, memory **and ephemeral storage**, requests and limits both |
| Probes | liveness and readiness on separate schedules, with distinct initial delays |
| Shutdown | a pre-stop delay so the load balancer drains first, then a framework-level graceful shutdown, inside a termination grace period long enough for both |
| API access | service account token mounting **switched off**; it never talks to the cluster API |

The shutdown chain is the detail most often missed. Removing a pod from a Service and killing
it are asynchronous events, so a pod that exits *promptly* on the signal drops the in-flight
requests still being routed to it. The delay is the difference between a rolling update being
invisible and being a small burst of errors every deploy.

##### What the contract does not ask, and why that matters

This is a design lesson rather than a bug report. The satellite's manifest declares **no
pod-level security context**: no non-root assertion, no read-only root filesystem, no
`allowPrivilegeEscalation: false`, no dropped capabilities.

I used to write that it "inherits a non-root user from its base image and is fine in
practice". **That was wrong.** Its Dockerfile has no `USER` line, and as far as I could tell
(I did not re-check the base image's published config today) the base image sets none
either, so the container runs as root. Nothing checked, because the contract never asked.

Everything the *repository* owned was whatever that repository chose.

> **A platform contract silently defines the floor for everything built on it.** What it
> omits is not neutral. It is a permission, and it will be taken.

Both gaps are stated rather than papered over, because the fix is a genuine trade-off:
tightening the contract raises the floor for every satellite and simultaneously raises the
cost of being one. The current position is a deliberate choice for a small estate, and it
would be the wrong one at ten teams.

**Update 2026-11-11:** the new tenant pack makes this exact case refuse to start. Pod Security `restricted`
rejects a container that runs as root, so the floor is now set by the platform and not by what the
contract forgot to say. Whether a satellite repository can meet the new pack has not been tried (not proven).

---

#### V1.0 (retired 2026-11-10)

*Everything below describes the platform torn down on 2026-11-10, with values measured between
2026-10-09 and 2026-10-27 on the old repository. None of it is current.*

##### Why every job ran on my own machines

At 2026-10-27, 77 `runs-on:` lines in the workflow files were self-hosted and none GitHub-hosted. The
label counts below were re-counted on 2026-10-27:

| Runner label | `runs-on:` lines | What ran there |
|---|---|---|
| Linux builders | 29 | most CI, scans, DAST and jobs that need containers or service sidecars |
| Mac builder | 45 | the deploy, image scans and the registry/signing/`kubectl` work, the mobile CI, and light application CI |
| Mac gate pool | 2 | only the 90-minute release gate, on three dedicated runner instances |
| One Linux builder, picked by its own label | 1 | the nightly mutation-testing run |

The weakness was plain: the deploy ran on a single Mac builder. Every deploy, including the satellite
repositories that called in, stopped when it was off. It was the one part of the delivery path with no
redundancy, and there was no cloud fallback.



##### Contract and deploy workflow

A satellite shipped by bringing a `Dockerfile` for `linux/amd64` and a manifest whose image line was a
placeholder (`${IMAGE}`, `${APP}`, `${NS}` were the only substitutions), and calling the published
reusable workflow. It was validated end to end on 2026-08-11 in 1 minute 46 seconds, and by 2026-10-09
nothing in the repository called it any more. The template shipped resource limits, a probe and a
disruption budget, but the deploy ran `envsubst` and `kubectl apply` and checked none of them.

Two deploy workflows exist, and this page used to blur them. The **ungated** one,
`deploy-app.yml`, is the published contract for satellites, and the diagram below is its
path. The **gated** one, `cd-deploy.yml`, is used by the three reference apps and is
described in the next section.

```mermaid
flowchart TD
  P["push / release in the application repo"] --> C["its own CI"]
  C --> U["calls the platform's reusable deploy workflow"]
  U --> D["job: deploy, on the Mac builder"]
  D --> S1["1 · check out the application repo"]
  S1 --> S2["2 · build the artifact (only if the stack needs it)"]
  S2 --> S3["3 · build + push image<br/>git-SHA tag, provenance, SBOM"]
  S3 --> S4["4 · sign, then verify the signature"]
  S4 --> S5["5 · render the manifest and apply it"]
  S5 --> S6["6 · wait on the rollout"]
```

Step 3: **the deployed tag is the git SHA.** A floating tag would let a rollout pull a cached
older layer and report success. A `:latest` alias is pushed next to it, but nothing deploys
it, so "what is actually running" stays answerable.

Step 4: **the signature is verified, not just created.** Signing something and never
checking the signature is a ceremony, not a control.

##### The old release gate

Three applications, the reference apps, go through a release gate between resolving the
release and deploying it. That gate lives in the gated workflow, `cd-deploy.yml`, and exactly
three workflows call it, counted 2026-10-09. The platform's other apps do not pass through
it, and none of them use the ungated satellite contract either.

```mermaid
flowchart LR
  T["release triggered"] --> R["resolve (Mac builder)"]
  R --> G{"release gate<br/>is this commit's CI green?"}
  G -- pass --> K["deploy to Kubernetes"]
  G -- fail --> X["stop, no rollout"]
  K --> V["rollout status + smoke test"]
```

The gate blocks on a red test suite. Health, vulnerability and code-quality signals are
reported but advisory, by decision rather than by omission. The old Swarm branch still
exists, but Swarm is retired and it runs only on a manual dispatch.

**Satellite repositories do not pass through the gate at all.** The ungated satellite
workflow (`deploy-app.yml`) is a single job with no policy step, so a satellite's own CI is the only thing
between a commit and a rollout. That is a deliberate consequence of keeping the contract
small, and an asymmetry worth knowing when deciding what belongs in a satellite versus the
platform itself.

##### V1.0's four stages, to 2026-11-10

*Added 2026-10-27, from a decision made on the 24th.* The rule was: *git is the only way a change reaches the cluster.*

**It reopened a decision, and the reopen-trigger had fired.** On 2026-08-10 a pull-based
reconciler (Argo CD, Flux) was rejected on principle: it solves multi-team drift, which a
one-maintainer estate does not have, and rebuild-from-git was already proven by a drill. The
[choices page](choices.html#the-worked-example-argocd-and-flux-a-reopened-decision) wrote down when to reopen it:
*manifests are ever observed drifting from git*. They were, repeatedly, and each time with a cost:

- a retention setting that lived only on the live object for 19 days after a SEV1;
- four hand-applied monitors lost in a rebuild, one of which had silently disabled storage alerts;
- ten log-ruler values and an alert rule committed but not applied for days;
- unpinned application manifests rolled back by the next deploy;
- an installer that dropped a flag and brought a second default storage class back;
- and on 2026-10-21 a deploy that pinned a new image in git and a second deploy two minutes later
  that rolled the cluster *back* to the old one, where it stayed for two days.

**What was measured before choosing.** Every hand-run step was classified (about 172 make targets and 59
playbooks; the published split sums to 173). 104 are checks, drills and status views, which are not state at all; 24 are host-level
automation; 20 are imperative orchestration; 6 are wrappers; **19 are declarative applies a controller
could own.** On the same day, of about 80 plain manifests, 74 matched the live cluster and 6 did not (the published counts sum to 80, not 81; not re-checkable now).

**Four stages, each useful on its own, as planned and as they stood on 2026-10-27:**

| Stage | What | State on 2026-10-27 |
|---|---|---|
| 1. Detect | A read-only diff of every plain manifest against the live cluster, daily, with an alert on any difference. About three seconds. Deliberate exceptions carry a reason and an expiry. | **Done 2026-10-24.** It found 6 differences on its first run and all were resolved the same day. Three files are excluded with dated reasons that force a decision by 2026-12-01. |
| 2. Secrets in git | SOPS with age, two recipients (an operator key and a recovery key); a check fails any new plaintext Secret. | **Done 2026-10-25** for all 14 Secrets. **Open:** rotating the old values, which stay in git history, starting with the object-store root credential. |
| 3. Roll out from git | The declarative half applied on merge (19 steps), by a reconciler (Flux by default) or by CI. | **Not built on V1.0.** *Done on the new platform on 2026-11-10: see above.* |
| 4. Imperative steps | Realm setup, database major-upgrade scripts, bootstrap and key jobs, turned into idempotent jobs case by case. | **Not started.** |

**It reaches beyond the cluster.** The machine that runs the operations agent is not in the
cluster, and it is the one place where an unreviewed change matters most (it can act on the
cluster after a click). It now follows the same rule: the deploy exports a merged commit instead
of copying a working directory, stamps it, and a daily check compares the host with git.

**What this does not give.** There is no continuous reconciliation: a hand edit is caught by the
next daily run, not instantly. The diff sees plain manifests, not Helm releases (a separate check
covers those). And the rule is one person's discipline plus guards, because the plan cannot enforce
review. A related lesson from 2026-10-20: a rollout writes the new image tag into the manifest and
re-applies every application manifest, so an app shipped from a scratch checkout without committing
its pin is rolled back by the next deploy. Two services were, for about 100 minutes, until the pin
was committed.

### V1.0 security: the old chain

*Moved from [DevSecOps](devsecops.html) on 2026-12-13. Section numbers are those of that page when it was written; "above"
and "below" mean within this part.*

#### 8. V1.0 (retired 2026-11-10)

Everything in this section describes the platform that was torn down on 2026-11-10, written
as of the dates in each part (2026-10-09 to 2026-10-27). **None of it is current.** It is kept
because findings and lessons should not vanish with the machines they came from. Hand-typed
counts below are the last values measured on that platform, not live figures.

##### 8.1 V1.0's gates, until 2026-11-10

Every CI job ran on self-hosted runners inside the LAN, across the workflow files of the
platform repository. Seven of the eight gates triggered on pull requests, and all but the secret
scan were path-filtered.

| Gate | Triggers | Catches | Blocking |
|---|---|---|---|
| **CodeQL** | pull request | SAST across Java/Kotlin, JavaScript/TypeScript and Python | no: the analysis step is `continue-on-error` |
| **Secret scanning** | pull request | credentials committed by accident | yes |
| **Trivy + Syft** | pull request | image CVEs, and the SBOM itself | yes (critical with a fix only) |
| **DAST baseline** | pull request | live-app web findings | advisory |
| **API contract tests** | pull request | schema drift against the published OpenAPI | no: report-first; only failing to boot the target fails the job |
| **Exposure contract** | push to the main branch, daily, on demand | *what is reachable from the internet*, see §8.4 | yes |
| **Rate-limit contract** | pull request | the auth endpoint's throttle still throttles | yes |
| **Infra validation** | pull request | manifests, playbooks, shell, YAML | yes |

"Yes" meant the job failed the workflow. Whether a failed check actually stopped a merge
depended on a repository ruleset, and two files disagreed about whether one existed, so I did
not claim it. CodeQL ran as advisory because the result upload is refused on a private
repository without GitHub's paid scanning. The exposure contract encoded a real regression:
the path-traversal bypass in §8.4, found on 2026-07-17.

Other limits of that platform on 2026-10-27, for the record: only a *critical* finding with a
fix failed the image job, and the dependency-level scan ran nightly rather than per pull
request; nothing was enforced at admission (no policy engine, no network policies, one namespace
of twenty-two with a Pod Security label); encryption at rest was off; the deploy path had no cloud
fallback because the cluster sat behind a carrier-grade NAT boundary and GitHub-hosted runners
had been refused after an Actions billing block, with fifteen runner instances on four machines.

##### 8.2 What gets scanned: derived from the cluster, never typed

The nightly SBOM job used to hold a **hand-typed list** of applications to scan. Two live
applications, both running two replicas, were not on it. They had no SBOM and no
vulnerability record, and nothing reported a problem: the job printed success every night
for exactly the apps it had been told about.

It was the third instance of one failure class on that platform, a hand-kept list that
went stale without a sound. The other two: an application sat in `ImagePullBackOff` for
**12 days** because a build list never named it, and another was missing from both ship lists
while running healthy.

So the lists were deleted. Scope was then **derived at run time**: every Deployment in the
application namespace for the apps I build, and every image on every pod, init containers
included, for everything else. Deploying something enrolled it. An empty derivation was a
**hard failure**, not an empty loop. The old mode failed by being quietly smaller than anyone
believed, which is the mode worth killing. That principle carries to the new platform: when
the scan returns (planned), its scope is derived from the live pods.

The result of pointing that at reality for the first time, on the first run (2026-08-19):

> **62 distinct images ran on the cluster. 56 of them were third-party. None of them had an
> SBOM.** The public identity provider
> had no vulnerability record at all. Nor did the databases, the object store, the metrics
> and log stores, the storage layer, or the vulnerability tracker itself.

By 2026-10-27 the status page counted 67 distinct running images. The tracker's accepted SBOM
uploads proved acceptance, not analysis.

**And no exclusion list was introduced to replace it.** Scanning everything was cheap: the
platform scan took about eleven minutes (10m49s to 11m00s, 2026-10-07 to 2026-10-09) and the
application scan about two. A "don't scan these" list is the identical bug pointed the other
way, and it drifts in the direction that flatters.

##### 8.3 Prioritising without lying: two axes, both derived

Every project in the vulnerability tracker was tagged from live cluster objects, on two axes,
because either one alone ranks things wrongly:

| Tag | Derived from |
|---|---|
| `exposure:public` | behind an ingress route on the public allowlist |
| `exposure:lan` | behind any ingress, or a node-port / load-balancer service |
| `exposure:internal` | cluster-internal service only |
| `privileged` | a privileged container, or host network / PID / IPC |

Spread as of 2026-10-09, from the classifier run against the live cluster: **4 public
(the three first-party apps and the identity provider), 22 LAN-only, 42 internal, across 68
image references; 8 privileged.**

Why both axes, in one example each:

- **Reachability alone** would call a storage driver sidecar harmless: nothing can reach
  it. It is privileged with host mounts, so a compromise is total.
- **Privilege alone** would call the dashboard stack harmless: it is unprivileged. It
  holds credentials for every data source behind a login.

A tempting split was explicitly rejected: **"delivery tooling versus observability
tooling."** That is an *availability* taxonomy, and it does not transfer to security. The log
store is "observability" and holds logs, which routinely contain tokens. The alert router makes
outbound webhook calls. Meanwhile the storage sidecars are unreachable and all-powerful.

> **Tags order triage. They never justify suppression.** `exposure:internal` means *less
> reachable*, not *not affected*: everything internal becomes reachable the moment anything
> external is.

##### 8.4 Exposure was asserted, not assumed (public edge, until 2026-11-10)

**On the new platform there is no public entrance (2026-11-11), and the public-path contract is
empty.** On 2026-11-26 that still holds: an edge is configured from git since 2026-11-25 and
publishes nothing. What follows is the old edge, kept for its lessons.

The old public edge was **default-deny**: a short allowlist of application path prefixes, and
everything else returned 404. Internal surfaces (health and metrics endpoints, API schema
endpoints, the operator consoles, the whole monitoring stack) were unreachable from the
internet by rule, not by obscurity.

**The allowlist alone was bypassable.** Prefix matching ran against the *raw* path, but the
downstream router resolved `../` afterwards. So a request to an allowed prefix followed by
traversal reached an internal console, verified as a real bypass (found and fixed 2026-07-17).
The fix was a URL-decoding traversal rejection ordered *before* the allowlist, which covers the
encoded variants too. Order matters; a correct rule in the wrong position is not a control.

```haproxy
# The order of these two blocks IS the control. Reversed, the second one is decoration.

# 1. Reject traversal FIRST. HAProxy matches the RAW path; the router downstream
#    resolves `../` afterwards — so `/app-one/../internal` matches `path_beg /app-one`
#    here and still reaches an internal console. url_dec makes one rule cover `../`,
#    `%2e%2e` and the `..%2f` encoded-slash trick.
http-request deny deny_status 400 if { path,url_dec -m sub .. }

# 2. Internal surfaces that sit UNDER an allowed prefix. url_dec again, so
#    %-encoding cannot dodge the match. Still reachable LAN-direct.
http-request deny deny_status 404 if { path,url_dec -m sub /actuator }
http-request deny deny_status 404 if { path,url_dec -m sub /swagger-ui }
http-request deny deny_status 404 if { path,url_dec -m sub /v3/api-docs }

# 3. Only now, the default-deny allowlist.
acl public_paths path_beg -i /keycloak /app-one /app-two /app-three
http-request deny deny_status 404 if !public_paths
```

`/actuator` is worth singling out. `/actuator/health` is mild and `/actuator/info` is
harmless, but `/actuator/prometheus` returned 622 lines when I looked (the count moved with the
app version; I did not re-measure it), and their `uri=` labels enumerate the entire API
surface, every path parameter, every route, which is at least as disclosive as leaving the
API schema endpoint open.

**Two places stated what was public, so they were checked against each other.** The edge
configuration *enforced* the allowlist; the scanner's classifier *labelled* by it. A verifier
failed the build if they disagreed, otherwise projects would be tagged with an exposure they
did not have, silently, in the reassuring direction.

##### 8.5 Below the application: hosts, kernels, and what "patched" means (as of 2026-10-09)

**On the new platform no host scan and no reboot coordination exist (open on 2026-11-26, §7).** This is what
V1.0 did, measured on 2026-10-09.

Every node's root filesystem is inventoried and tracked continuously, alongside the
container images. This was the one layer an otherwise strong supply-chain posture did not
cover: an unpatched kernel or TLS library *on the machine* had zero visibility while every
image running on it was scanned nightly. OS patching was automatic and reboots were coordinated, one node at a time, drained first, held back while defined alert conditions were firing.

###### Measuring it is where it gets subtle

Host vulnerability counts are dominated by kernel packages, and one kernel source inflates
into several binary packages. Worse, a patched machine keeps its previous kernel installed
as a fallback — so the **raw count barely moves** after patching even though real exposure
has gone to zero.

So the exporter splits them:

- **running** — against the kernel the machine is actually booted on. Must reach zero.
- **superseded** — against a retained fallback kernel. Structural, never zero.
- **non-kernel** — the genuine backlog worth working.

Without that split, a real 300-to-0 improvement showed as "600 findings, unchanged."

The split keys off `uname -r` **inside the scanning container** — containers share the host
kernel, so this needs no extra mount and no extra privilege. And the regex is the whole
trick, because the obvious version of it is wrong:

```jq
# WRONG — and it looks right:
#   ^linux-[a-z-]*[0-9]+\.[0-9]+\.[0-9]+-[0-9]+
#
# Hardware-enablement kernels are named linux-hwe-X.Y-headers-X.Y.0-N.
# `[a-z-]*` eats "hwe-", the pattern then demands a full version and hits
# "X.Y-headers" instead, and cannot backtrack past it. Those packages fall
# through as NON-kernel and get filed against the booted kernel — so a
# SUPERSEDED kernel's CVEs are reported as live exposure.

def is_versioned_kernel:
  .PkgName | test("^linux-.*[0-9]+\\.[0-9]+\\.[0-9]+-[0-9]+");

def keep($booted): select((is_versioned_kernel | not) or (.PkgName | contains($booted)));
def drop($booted): select(is_versioned_kernel and ((.PkgName | contains($booted)) | not));
```

That broken version shipped. It was caught because the deploy log printed `booted: 578`
while every prior measurement said running exposure was zero — **the contradiction was the
tell, not a test.** And because a split that silently loses findings would look exactly like
progress, the job now refuses to file unless the two halves sum to the original:

```sh
if [ "$(( booted + fallback ))" -ne "$total" ]; then
  echo "REFUSING: split does not sum — not filing a partial report" >&2
  exit 1
fi
```


> The full script, with a `--self-test` that demonstrates the regex bug rather than asserting
> it, is [in the examples directory](https://github.com/schultzzznet/schultzzznet/blob/main/examples/trivy-kernel-ab-split.sh).

###### And then: patched is not running

The automation had two halves. The patching half worked. The rebooting half read the wrong
path: inside its container, the location it checked resolved to its own empty directory
rather than the host's, so it concluded nothing needed rebooting and **logged that
conclusion hourly, on every node, for weeks.**

The result, discovered in July to August 2026 (the dated incident is on the
[reliability page](reliability.md)), was a fleet where every fix was applied to disk and none of
it was running: **16,002 host findings, every single one with a fix already available**, and
four different kernel series live at once across the nine machines of that estate. No error,
no alert, no dashboard anomaly; the patching automation was recorded as shipped. It is one line:

```yaml
# The distro writes /var/run/reboot-required on the HOST. The daemon runs in a
# container, where the host's /var/run is mounted at /sentinel. Give it the HOST
# path and it resolves INSIDE the container — an empty directory that will never
# contain the file. The daemon then does exactly what it is told: checks, finds
# nothing, logs "Reboot not required", hourly, on every node, for weeks.
- --reboot-sentinel=/sentinel/reboot-required
```

The gate that stops it rebooting *into* an incident was originally the wrong shape too: an
ignore-list ("reboot unless one of these alerts is firing") is unbounded in the dangerous
direction, because every alert added later is implicit permission to reboot. It is now a
block-list, so a new alert defaults to blocking. The lock's lifetime must also exceed drain
timeout plus reboot time plus release delay, or the lock expires mid-cycle and a second node
starts draining while the first is still down. The
[annotated config](https://github.com/schultzzznet/schultzzznet/blob/main/examples/kured-args.yaml)
has the numbers.

The check that would have caught the original bug in about ten seconds, had anyone thought
to distrust the log line, is to compare the claim with the fact: the daemon's last log
lines, then `ls -l /var/run/reboot-required` and `uname -r` against the installed kernels on
the node itself.


**As of 2026-10-09** (the exporter's gauges, read that morning): 0 findings against the
running kernel on all 6 nodes, 898 against retained fallback kernels (structural, never zero),
1 non-kernel finding, and every node scanned within the last 2.5 hours. Those nodes no longer
exist.

> A vulnerability is closed when the fixed code is **executing**, not when the package is
> installed. Those are different measurements and only one of them is the control.

The [reliability page](reliability.md) carries the full incident and the procedural change it
forced.

##### 8.6 From finding to tracked work, without a human retyping either side (history)

Every prior section answers *is something wrong*. None of them answer the next question:
does anything happen about it, or does it sit in a dashboard nobody opens?

On V1.0, a scheduled agent, the one described on [its own page](aiops.md), was
configured to poll both vulnerability trackers every 30 minutes and keep a matching set of
tickets open in the work tracker: a new Critical or High finding opened one, a finding that
disappeared closed it automatically. I could not find that agent running in the cluster on
2026-10-09, so I cannot say it was polling. **None of this exists on the new platform
(2026-11-26).** A read-only operations agent runs since 2026-11-25, outside the cluster with a
read-only token; it answers questions and opens no tickets.

**The interesting decision was how the two systems talk, not that they do.** The
straightforward design has the tracker push a webhook when a ticket closes, and the house
is behind carrier-grade NAT with no inbound path from the internet, the same constraint that
shapes [the delivery chain](platform.md). Polling *outward* from inside the house needs nothing
open to the internet in either direction. **That pull principle is now the cluster's own**: the
reconciler pulls from git, nothing pushes in.

Scope was chosen deliberately, not exhaustively. The embedded image's firmware findings and
the first-party applications' dependency findings were tracked: **166 open tickets** when last
counted (undated; history, not a gauge). The far larger pool of third-party platform-image
findings was not: an automated dependency bumper was already the fixer there.

> The first live run mis-set a filter and tracked *every* severity instead of two. Ninety-eight
> low-and-medium tickets existed for about an hour before the fix landed and they were closed in
> bulk. Caught by reading the actual count against the expected one, not by the run reporting
> success, which it did, the whole time.

##### 8.7 Chaos, and a safety controller that has teeth (history)

Faults were injected on a schedule, against a real target chosen for being *genuinely*
unreliable rather than synthetically degraded. A safety controller halted injection when the
system was not in steady state, and escalated when an injected fault did not self-heal
inside its recovery budget.

The controller was itself the source of the best lesson on that platform: it had never been
deployed to the machine whose only job was to hold it. Arming it would have been a no-op
that reported success. **"Armed" and "has fired" are different claims**: the field that
distinguishes them is *when did this last run*, and it was on no dashboard. No chaos
injection runs on the new platform on 2026-11-11. On 2026-11-26 there is still no scheduled
injection; failures are drilled by hand instead (17 software drills on 2026-11-16 and 17, and
power-off drills of worker machines since 2026-11-19), and since 2026-11-20 each scenario is
rehearsed on a simulated cluster before it runs live. They are on the [reliability page](reliability.md).

### V1.0 apps: what Loc8, Warn and Talk did

*Moved from [the apps page](apps.html) on 2026-12-13. Written 2026-10-09 to 2026-11-26 about the V1.0 apps; the V2.0
state is on that page.*

#### What they look like

Real screenshots, taken on a Samsung phone and in the iOS simulator on 2026-10-09 against
the live platform, using demo accounts. The images are cropped (status bar off), resized to
420 px wide, and in one the group's invite code is covered by a grey box, because a live
invite code lets whoever reads it ask to join. Nothing else is edited.

<div style="display:flex;flex-wrap:wrap;gap:1em;align-items:flex-start;justify-content:center;margin:1em 0">
<figure style="margin:0;text-align:center;max-width:220px"><img src="assets/apps/loc8-login.jpg" alt="Loc8 sign-in screen: Sign in and Create account buttons" width="220" height="399" loading="lazy"><figcaption>Loc8, signed out. No password field: the app hands off to the identity provider.</figcaption></figure>
<figure style="margin:0;text-align:center;max-width:220px"><img src="assets/apps/loc8-map.jpg" alt="Loc8 map of Denmark with two coloured member pins joined by a red trail line" width="220" height="439" loading="lazy"><figcaption>Loc8 map: two members as coloured pins, a 30-minute trail. The positions are simulated, one near Aalborg and one in Copenhagen.</figcaption></figure>
<figure style="margin:0;text-align:center;max-width:220px"><img src="assets/apps/loc8-group.jpg" alt="Loc8 group details: invite code redacted, Show QR Code button, join requests, geofences, three members" width="220" height="439" loading="lazy"><figcaption>Loc8 group: invite code (covered here), a Show QR Code button, join requests, geofences, members.</figcaption></figure>
<figure style="margin:0;text-align:center;max-width:220px"><img src="assets/apps/warn-login.jpg" alt="Warn sign-in screen in amber: Community warning system" width="220" height="399" loading="lazy"><figcaption>Warn, signed out. Same sign-in pattern, its own colour.</figcaption></figure>
<figure style="margin:0;text-align:center;max-width:220px"><img src="assets/apps/talk-event.jpg" alt="Talk app: a live event called Bobs Hike, with Event, Channels, Friends and Profile tabs" width="220" height="451" loading="lazy"><figcaption>Talk, a live event ("Bobs Hike", a demo). The red dot means live now.</figcaption></figure>
</div>

**What is missing.** There is no screenshot of Warn's map with hazards on it: the simulator
showed no map tiles when I tried, and a grey screen with one pin would read as broken. The
Loc8 map is from a real phone for the same reason.

#### Loc8: who is where, in a group you chose

Private, invite-only location sharing. You make a group, and others join with an
eight-character invite code or by scanning its QR code, and **the owner approves each
request**. Members appear on a Google map as coloured pins that fade as their last fix
ages (full under five minutes, faint after fifteen). A trail toggle draws where each member
has been over a window from five minutes to a day. Each group has a text chat. The owner
can draw circular **geofences** on the map.

Tracking has four modes, from High Accuracy (a fix every 30 s or 10 m) to Stay Alive (every
five minutes or 500 m), and works in the background on both platforms: an Android
foreground-service notification, the iOS background-location indicator.

The backend stores positions in PostGIS. For geofences it checks every uploaded position
against the active zones of the uploader's groups and records enter and exit events, for
zones that have the matching notify flag switched on.

#### Warn: hazards near you, reported by people near you

A crowdsourced road-warning map. Speed cameras, police checkpoints, accidents, road works,
animals: ten warning types, each a marker on the map, with a count of how many are within 5
km. You report one with a type and an optional description at your current position, and
other people vote it up or down. In the background, the app alerts you as you come within
500 m of one. That check runs on the phone; the server only answers "what is near this
point".

Queries use PostGIS distance-on-the-globe over a spatial index, warnings expire on their
own after a day, and deleting your account **anonymises your reports** rather than removing
them, which is what a public-safety dataset wants and what store rules allow.

#### Talk: a messenger with a live-event mode

Direct messages, channels, forums with threads, reactions, typing indicators, and **events**:
time-boxed sessions you join by scanning a QR code. Inside an event, members can opt in to
share live location on a shared map with breadcrumb trails, a rally point, and a halo on
anyone falling behind the group. Real-time messages travel over a WebSocket (STOMP) that
re-authorises before every reconnect.

The next version of Talk, planned and not built, is described on [its own page](talk.html): groups, repeating events, a live map and results, end-to-end encrypted.

Join tokens are signed, stateless QR payloads, and a geofence can limit joining to people
who are actually at the place. The straggler check is one spatial query on the database
rather than a loop in application code.

#### The bug that was real

On 2026-10-09 the question was why old devices had to sign in again "very often". The
identity provider's timeouts were not the cause: the apps ended a session on *any* failure
while refreshing a token, a dropped connection included. They now sign you out only when the
server positively rejects the refresh token (an exact `invalid_grant`), and a cold start with
no network keeps you in. The mechanism, and what I got wrong on the way, is in [lesson
12](lessons.html#12-the-bug-that-signed-people-out-and-the-wrong-diagnosis-that-explained-it).
The realm settings that went with it (token lifespans, event logging, the demo accounts) were
code in V1.0's provisioning playbook as of 2026-10-09. The new realm is a file in git; its token
lifespans are not recorded (2026-11-26).

#### What they are not (yet)

Stated plainly, because the screenshots above flatter them.

- **Not live, in most places.** Loc8's map refreshes every 30 seconds while the app is in
  the foreground, and its chat on pull or reopen. Talk's channel and event chat is live over
  WebSocket; whether a direct message appears on the other side without reopening the chat
  I read as a probable bug and have not checked on a device.
- **Loc8's geofence alerts are not delivered.** The server detects entry and exit and
  publishes events. The app has no code listening for them. The sign-in screen's tagline
  ("real-time location and geofence alerts") describes the intention, not the current app.
- **Warn's vote counting is naive.** Votes are not per user, so a count is not a trust
  signal yet. Every Warn data endpoint needs a signed-in user, viewing included.
- **Settings rows that do nothing.** The Notifications and Privacy rows on the Loc8 and
  Talk profile pages are stubs. The About dialogs of Loc8 and Talk show a hard-coded version
  that no longer matches their `pubspec.yaml`.
- **Tests are counted, not weighed.** The Dart test count is not measured yet (2026-11-26; the earlier
  count came from V1.0's generator). On 2026-10-09 the Flutter clients had Dart test
  definitions, counted not run; [how](status.md). Close to half
  of the ones for these three exercise the sign-in and refresh logic, which is where the bug
  was. Nothing tests the maps, Loc8's chat or any real-time behaviour (Talk's chat screen has
  one render check), and in Loc8 about a fifth of the counted tests are empty templates with
  no assertion. A count of tests is not a measure of
  confidence in them.
- **Release is demo-grade.** Debug-signed Android builds, an unsigned iOS archive unless an
  Apple distribution identity is present, no store submission.

Several of these are the kind of gap [the lessons page](lessons.md) is about: the README
and the code disagreed, and the code was right. The apps' own READMEs still describe
features, such as push notifications, that the code does not have.


### V1.0 on the landing page: what it ran, measured and corrected

*Moved from [the estate page](index.html) on 2026-12-14, unchanged in substance.*


Everything from here down was measured on, or says something about, the cluster that ran until it was torn down on 2026-11-10. It
is kept because the record is the point, with the dates it was true on. **None of it is a claim about the new cluster.** Where a
sentence names a figure, it was read on the date given and not re-measured since.


#### V1.0 (retired 2026-11-10): what the page said and what it measured, as of 2026-10-27

V1.0 was a running estate of six nodes with a public entrance, real identity flows, a synthetic load generator, scheduled
chains, and a local model that helped run it. The figures in this section are hand-typed from the last generated run of
2026-10-27: 186 of 216 pods running, 22 namespaces, 124 of 124 scrape targets up, 227 alert rules loaded (78 written here), 31 dashboards,
replica-3 block storage with Ceph health at warn, 13 PostgreSQL clusters (5 on 16, 8 on 18), 7 first-party images of which 6 verified against the release key, and 1,943 commits in
the old repository. None of those is a current number.

The three badges below were graded by referees that sat outside the system they graded. As of 2026-11-10 their monitors are paused (see above);
they are described here as history, not shown:

- *scheduled jobs*: a dead-man's-switch, where the alert pipeline proved itself end to end on a schedule;
- *public endpoint 7d and 30d*: an off-site probe of the public entrance (99.95% over 7 days and 85.004% over 30 days on 2026-10-27).

**The uptime numbers were not the goal, and the 30-day one showed why.** I shut the whole
estate down on purpose from 2026-10-14 to 2026-10-18, while I was away (a planned holiday shutdown), so that window carried roughly
four and a half days of "downtime" in the 30-day figure. The badges could not be told
that a shutdown was planned. [Three more notes on reading these badges, and the arithmetic of why there was no
90-, 180- or 365-day figure, are on the status page](status.html#notes-on-the-badge-wall).

**The scrape figure used to be the interesting one.** In September I published **67 of 70**
and explained it: the three down were the etcd metrics endpoints, because a rebuild had not
restored the drop-in that exposes them. etcd was fine; what had broken was the ability to
*see* it. Rounding it up would have removed the only pressure that closed it. The same arc
applied to alerts: an earlier snapshot listed eight, two of them firing on **absent data
rather than on a sick database**, which is the more dangerous failure because an alert that
fires for the wrong reason cannot tell you anything when the right reason arrives. Those were
fixed, not silenced.

**The Postgres version count had a cost (September 2026).** The clusters went from 8 to 13
because the application databases were migrated from PostgreSQL 16 to 18 with no maintenance
window: a parallel cluster kept in sync by logical replication, then a cut-over by *pausing*
the connection pooler so clients blocked for a few seconds instead of erroring. Measured per
database: 87 to 142 seconds, zero errors, at the time. Five PostgreSQL 16
predecessors were still running as the rollback path on 2026-10-27; the operator is what made this a scripted procedure instead of a project.

#### V1.0 (retired 2026-11-10): a correction on those databases, 2026-10-09

Until 2026-10-09 the page said the application and identity databases ran synchronous
replication. **They did not.** The 18 cutover on 2026-09-16 silently dropped the synchronous
setting, along with resource limits, the connection cap and failover tolerations, so for
23 days the live databases were asynchronous while the documentation said an RPO of zero. I
found it with an audit, not an alert. At about 09:21 CEST on 2026-10-09 quorum-synchronous
commit (any one of two standbys) was restored on the four three-instance application and
identity clusters, and `sync_state=quorum` was read back on each primary. The two-instance
clusters (the fleet service and the security tools' databases) were asynchronous by design. A
guard failed when a successor cluster did not mirror its predecessor's settings.
The lesson carries to the new cluster, where quorum-synchronous commit is in the spec. *Update, 2026-11-26:* it was seen working
once, for the reference app's database, in the power-off drill of 2026-11-19; the login database's has not been seen.

The same day, a replica that had silently diverged at a failover on 2026-09-25 sat 14 days
not streaming and crash-looped on its first restart. Alerts for that class (a replica not
streaming, a container crash-looping, an instance not ready) were added. The account is in
[the reliability page](reliability.html) and
[the lessons page](lessons.html#11-three-wrong-claims-in-one-diagnosis).

#### V1.0 (retired 2026-11-10): corrections, 2026-10-27

*These corrections were made on 2026-10-27 about V1.0. They are kept as written, with that date.*
A second read of this site against the estate, nine days after the first, found statements that
had turned stale in the *pessimistic* direction (things that had since been fixed) and two that
were false the whole time. They are retracted here rather than quietly edited:


- **"Almost nothing goes through a pull request."** True until 2026-10-18; since then 112 of the
  133 commits to the platform repository carry a pull request number. They are still merged by
  the one person who wrote them, and the plan still cannot enforce review. See
  [AI in development](ai-dev.html#who-reviews-honestly).
- **"Secrets at rest are plaintext", "there is no secrets manager".** In git, no longer: since
  2026-10-25 every Secret in the manifests is encrypted with SOPS and age. Inside the cluster
  they are ordinary Kubernetes Secrets and encryption at rest is not switched on (read back
  2026-10-27), and the old values are still in git history until they are rotated. See
  [choices](choices.html#deferred--needed-eventually-not-yet).
- **"Drift is checked on demand; neither runs."** A daily read-only diff of every plain manifest
  against the live cluster has run since 2026-10-24, after the reopen-trigger written down for
  exactly this fired. See [how a change reaches the cluster](platform.html#how-a-change-reaches-the-cluster).
- **The operations agent page** described the agent as of 2026-10-09. It has since had its tool
  arguments validated, an approver allowlist, an audit file, deployment from git, and a quality
  loop that measures what it says. See [the agent](aiops.html).
- **The embedded page** said a daily job keeps the bill of materials current in the tracker and
  that devices report back. **Neither was true:** the upload was refused every night from at
  least 2026-09-24 until it was fixed on 2026-10-27 (the first scheduled run since is the test),
  and no device has reported since 2026-09-01. See [the embedded side](yocto.html#two-claims-on-this-page-were-false-on-27-october).
- **"I have not worked out where the downtime came from."** It was the four days from
  2026-10-14 to 2026-10-18, when I had shut the whole estate down on purpose while I was away. See [the status page](status.html#notes-on-the-badge-wall).
- **Fault injection** was described as running hourly on weekdays. It last fired on 2026-10-13. See
  [reliability](reliability.html#fault-injection-is-paused-by-its-own-safety-gate).

#### V1.0 (retired 2026-11-10): corrections, 2026-10-09

*These corrections were made on 2026-10-09 about V1.0, and are kept as written.*
A fact audit measured the live system against this page. Some claims were wrong, and they
are retracted here rather than quietly edited:

- **"Real users."** The earlier headline and a later section said the services serve real
  users. There is no organic user base. Product analytics is at zero, so nobody measures use.
- **"Every image is signed."** 6 of 7 running first-party images
  verified against the release key (read 2026-10-27). The 61 third-party images were
  scanned and had a bill of materials, but were not signed by this platform.
- **"A scheduled fault injector removes things."** There were two schedules, a pod kill and a
  25% network loss for five minutes, on weekdays hourly, aimed at a two-replica sandbox
  workload. They exercised the recovery loop and could not move the public-endpoint figure.
- **Operations agent autonomy and "air-gapped".** The agent had five alert rules; only two
  could run unattended, both on-demand database backups, and even those only if auto-apply
  was switched on, which it was not by default. The model was local, but the agent was not
  air-gapped: it posted to chat and synced findings with a ticket tracker.
- **A cloud and self-hosted runner split.** On 2026-10-09 it did not exist: all CI ran on the estate's own runners. *Update, 2026-11-11:* a split exists
  again, by role, since 2026-11-10: hosted runners for jobs that carry keys, a fresh virtual machine per job on a Linux host at home for
  heavy secret-free jobs. *Update, 2026-11-26:* since 2026-11-12 every job runs at home and a hosted runner is used only where a secret forces it. See the cost table above.
- **Four of thirteen failure domains** was stale at the time (the self-grade of 2026-09-09 said seven of thirteen).
- **A licence and a security policy.** The compliance page carried an MIT badge while this
  repository had no licence file, and the only security policy lived in a private repository.
  As of 2026-10-09 both exist here: [MIT for the code and CC BY 4.0 for the
  writing](https://github.com/schultzzznet/schultzzznet/blob/main/LICENSE-docs), and a
  [security policy](https://github.com/schultzzznet/schultzzznet/blob/main/SECURITY.md) with
  private reporting switched on. See [compliance](compliance.html).

##### V1.0 (retired 2026-11-10): what it ran, as of 2026-10-27

- **Six nodes with placement labels** for CPU class, disk class and disk health; no node carried a taint.
- **Replicated block storage**, 3-way, host-level failure domain, as the sole storage class. All of it is gone: the machines now run
  node-local volumes (see above).
- **13 Postgres clusters** under an operator, 8 on PostgreSQL 18 and 5 on 16 (the rollback predecessors), all archiving continuously to object storage. The
  guarantee claimed was quorum-synchronous commit on the four three-instance application and identity clusters, verified on 2026-10-09.
- **Spring Boot services and Flutter clients.** Five of each existed in the repository; four Spring Boot services were deployed. Beside them ran a Python
  service and a web portal, plus identity, ingress, metrics, logs and dashboards.
- **A supply chain with teeth, and the qualification (2026-10-27).** Of 68 distinct running images, 7 were first-party and 6 of those verified
  against the release key; 71 bills of materials were accepted by the tracker in the latest nightly run (which measures acceptance, not
  analysis). Signing and verification were build steps. **That enforcement lived in the pipeline, not at the cluster boundary:** there was no
  admission controller, so the guarantee was "the delivery path will not ship an unsigned image", not "the cluster will not run one". Admission now exists on the
  new cluster (see above).
- **Deliberate chaos, small by design.** Two Chaos Mesh schedules against a two-replica sandbox workload. As of 2026-10-27 both were
  paused by their own safety gate and had last fired on 2026-10-13. [The account is on the reliability page](reliability.html#fault-injection-is-paused-by-its-own-safety-gate).
- **An operations agent** that read cluster state, correlated it and proposed remediations.
- **Automated assertions** that documentation, inventory and reality agreed. The audit run on 2026-10-09 had 49 checks, 48 passing; the
  one that did not was Ceph not being `HEALTH_OK`, which was the check working.
- **227 alert rules loaded** (78 written here) and 31 dashboards (5 written here), on 2026-10-27.

**Failure domains (self-grade of 2026-09-09):** seven of thirteen single-fault tolerant, up from four in early July. That was a self-grade I did not re-derive, and
it contradicted the four on other pages dated earlier. It is not carried over to the new platform.

**Security on V1.0:** branch protection could not be enforced on a private repository under GitHub's free plan, so "gates" were CI
workflows and pre-commit hooks that one maintainer was bound to follow, and GitHub-native code scanning and secret scanning were off.

##### V1.0 (retired 2026-11-10): its diagram and two dotted lines, 2026-10-27

V1.0's picture had a development side (workstation, self-hosted runners, a daily cloud reader), a public edge outside the
cluster on purpose (a relay and a reverse proxy with a default-deny allowlist), six nodes (three-member control plane, Spring Boot services,
Postgres clusters, replica-3 block storage, metrics and dashboards, a vulnerability tracker, a scheduled fault injector), and two things
outside it: the operations agent with its local model, and the external referees. The two dotted lines that mattered were the agent's narrow,
allowlisted write path and the referees grading from outside. *A monitor that dies with the thing it monitors is not a monitor.*

#### V1.0 (retired 2026-11-10): why build it this way

**Why build it this way instead of stopping at a tutorial:** a system nobody has to operate
teaches a smaller skill than one that is running, with real incidents and a real pager. The
scars (a nine-day silent outage, a drain that removed its own control surface, a reboot
daemon that quietly never rebooted anything) exist only because the thing they happened to
was live. **On V1.0 the load was synthetic; the incidents were not.** Power cuts, thermal throttling,
disks reporting `FAILING_NOW`, a carrier-grade-NAT boundary, an ISP, a public entrance that
had actually been down, and kernel upgrades rolling across the machines unattended, one node
at a time, at whatever hour the kernel lands. The failures were never the part that needed
simulating.

##### V1.0 (retired 2026-11-10): AI

AI was in three roles: a cloud model that helped build it, a small local model that helped run it, and a cloud model that graded the local one.

**Run time: a separate, local model, with a narrow write path.** An operations agent
off-cluster watched the cluster, deliberately not the cloud model, so the thing watching
the cluster had no dependency on someone else's API. The live work ran on a local model, so
no cluster data went to a model vendor *in the alert path*; the agent was **not air-gapped**, as
it posted to chat and synced findings with a ticket tracker. Nothing the model said was executed
directly:
[**the model proposes; a fixed, allowlisted guardrail layer disposes**](aiops.html). Every
action except the two auto-apply backup rules was a small closed vocabulary, shown as
a dry run, and waited for a human's approval.

**A reader between them (from 2026-10-28): the cloud model graded the local one.** Once a
day a cloud model read up to twelve of the agent's recent posts and drafted a grade for each,
on whether it was right and whether it was usable. It was outside the alert path, had no
tools, and its grades were drafts a person adopted or ignored. What it was sent was alert text and node names, trimmed,
so the statement that no cluster data leaves the house was true until that date and not after. [The whole loop, with the numbers](aiops.html#the-loop-two-models-one-human).

What it did on its own, as read on 2026-10-09: two rules could run unattended, both on-demand database backups, and only when auto-apply
was switched on, which it was not by default. Everything else was a proposal. A bounded chaos-recovery loop existed in the agent's
code, and I had not read its runtime state.

**That was not a self-healing cluster.** It was a cluster where one narrow case was automated
and everything else became a proposal.

**What changed on 2026-10-26, because it had been measured.** A review of the agent's first 96
hourly summaries found "critical" in 79 of them with no critical alert firing in 69, and a
data source that had been blind for fourteen days without one mention. The same review found that
a model-supplied name was being placed into a command run as root. Both were fixed: arguments were
validated, only named people could approve, every executed action was written to an audit file, the
severity line was written by code and not by the model, and every call was recorded so a monthly
graded sample and a set of golden test cases could say whether a change helped. The account, with
the numbers, is on [the agent's page](aiops.html#the-agent-since-2026-10-26).

##### The habit the whole thing is built on (examples from V1.0, retired 2026-11-10)

> **Assert the property. Do not trust the report.**

The recurring defect is not the crash. It is the thing *configured, plausible-looking and
quietly inert*. All found on V1.0 by checking rather than reading:

- A chaos schedule that had never once fired. Every dashboard was green; the field that
  would have revealed it, *when did this last run?*, was on none of them.
- An automated reboot daemon that read the wrong path and concluded, hourly on every node
  for weeks, that nothing needed restarting. Patches were applied to disk and never took
  effect: **16,002 host findings, all fixed upstream**, and four kernel versions running at
  once. That story was closed on 2026-10-09 after reboot waves on 2026-09-24 and 2026-10-09.
- A shared build cache that was populated, correct, and **bypassed on every build**, because
  a prerequisite that gives cache entries a stable identity was missing.
- Most recently, this page: a synchronous-replication setting that every document said was
  there and the live databases did not have.

Four more, including a kill switch that covered half the system and a documentation workflow
that ran 89 times and never succeeded, are in
[the measurement traps](devsecops.html#6-measurement-traps-found-by-checking). None of them
errored. So: run the thing, read the value back off the live object, and make a test fail
before trusting that it passes. A green status line is a claim, not evidence. The new cluster has its own entry already: the default-deny probe
of 2026-11-10 recorded a fail (a one-to-three-second gap at start), and it stays a fail on this page until it is re-run and passes.

---

#### V1.0 (retired 2026-11-10): why go to this much trouble

> Quality isn't a tax on speed. Past a very early point, it is the only source of speed.

Each of these happened on the previous fleet: two nodes powered off on a whim with the applications
staying up; a database primary failing over **during** a planned drain; node objects deleted
and rejoining on their own because the cluster is a derivative of git; the whole cluster
wiped and rebuilt; a topology decision reversed the same day it proved wrong. The sixteen power-off proofs and seventy-four mechanisms behind
that are **not carried over** to the new cluster.

**That up-front cost is what makes the list take minutes instead of weekends.** It is also
what the shortcuts cost, each with a foreseeable ending:


| The shortcut | Where it ends |
|---|---|
| Single-node volumes, because it's only a homelab | Every reboot risks data. You can't drain, so you can't patch. |
| One database per app, no operator | Every upgrade is a maintenance window; failover is a human at 3am. |
| Backups configured but never restored | You find out they don't work on the day you need them. |
| No decision records | The same arguments recur forever. |
| No contracts, no drills | The public edge silently widens; "it rebuilds from git" stays a belief. |
| Hand-configured nodes | The fleet diverges until nothing is reproducible. |

The second row stopped being hypothetical: in September 2026 the application databases moved from
PostgreSQL 16 to 18 while serving, between 87 and 142 seconds each, no errors, nobody woken.
Then the same migration dropped the replication guarantee and I found out three weeks late.
Both facts belong together. The operator made the migration a script; it did not make the
script right.

Two things assumed expensive were not, on V1.0: **high availability cost nothing in hardware**
(loopback-file storage daemons gave real replication on a single-disk fleet; the new cluster has dropped replicated storage on purpose), and **an elite
supply chain was mostly wiring**, since every component is open source and the work was
connecting them once.

##### The condition that made it possible: no pressure (V1.0, retired 2026-11-10)


There was no commercial pressure of any kind: no runway, no board, no launch date, no
customer waiting. Every "properly instead of quickly" decision was made in the absence of the
force that normally makes that choice impossible. The industry default is not stupidity.
Under real pressure the order inverts: find product-market fit first, ship what proves it,
pay for the engineering later if there is a later. Anyone reading the table above and
thinking *"sure, but I have a deadline"* is describing the actual problem, and this site is
not evidence against them. So the reading is not "this is how it should be done". It
is **"this is what it looks like when the usual forcing function is absent"**. Customers
import the pressure, and that is why the order here is deliberate: learn it the expensive way
while nothing forces the shortcut, so that on the day a killer app arrives the platform, the
patterns and the habits are already in place, and a shortcut is a choice rather than the only
option.

Rigor did not transfer to every domain at once. V1.0 (retired 2026-11-10), as of 2026-10-27: open items remained for rotating the secrets that sat in git in plaintext, encryption at rest in the cluster, and a hosted privacy policy ([gaps](reliability.html), [legal posture](compliance.html)).


---

#### V1.0 (retired 2026-11-10): so what happens to it now? (assessed 2026-10)


| | | |
|---|---|---|
| **Can it?** | capability | The only one that has to be *earned*. |
| **Should it?** | judgement | Answerable only once *can* is real. |
| **Want to?** | intent | A choice, and the easiest one to mistake for a plan. |
| **Done?** | past tense | Evidence. The rest of this site is the answer. |

An unearned *can* makes the whole chain weightless.

**Can it? Very nearly, on V1.0 (retired 2026-11-10).** Replicated storage under every volume, three control-plane
members, databases that fail over during a drain, backups with a timed restore, automated
patching with coordinated reboots, an incident practice with real postmortems. What is
missing is written down and mostly unglamorous.

**Should it? Not yet** (V1.0, as of 2026-10-27). Legal and regulatory sits well below its target in the
[self-assessment](quality.html), secrets are encrypted in git but not yet rotated or encrypted at rest in the cluster, the public entrance is one
small machine and one relay, and product analytics is at zero. Nothing here is one weekend
from being a business.

**And the plainest reason is the least often admitted: there is no killer app.** The
applications were chosen to be a demanding, realistic load, and none is a product anyone is
waiting for. A platform without something worth deploying on it is infrastructure looking for
a reason, and that gap is not solved by more engineering. Being ready when one appears is the
other half of what the training is for.

**Want to? Not yet, and that is a choice.** The platform is portable and the instance is not. The
*pattern* can travel: the contract, the pipeline, the assertions, the gap register as a
habit. Without a killer app this cluster stays a laboratory, doing what nothing in production
is allowed to do: get powered off on a whim, wiped, deliberately broken. On the day one is
chosen the direction changes on purpose: production becomes the main line and the experiments
move to a branch. The moment something here matters
to someone else, two nodes can no longer be switched off to see what happens, and the loop
that produced every finding here stops. **Let the pattern travel, and keep the laboratory a
laboratory.**



On the new platform the answer to *can it* is lower than that, on purpose and in the open: the status register of 2026-11-10 counted 3 of 109 rules built,
and on 2026-11-26 it counts 3 of 110 built and 20 partly built. The cutover decision is gated and not made.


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
