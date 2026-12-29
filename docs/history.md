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
  - "**V1.0 in detail ([below](#v10-in-detail), moved here 2026-12-13 and 14):** V1.0's delivery chain and satellite, its security chain (gates, scanning, the public edge, host patching, chaos), its apps, its reliability record, its operations agent, its self-grades, its embedded delivery, and the home page's V1.0 figures and corrections, kept whole and dated so the pages about today can give V2.0 the focus."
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

After that, read 2026-12-14: the pipe view, the first timed *app in a day*, live on 2026-12-01; the delivery artifact
signed from 2026-12-08 and checked by Flux on the home site from 2026-12-13; four CI builders from 2026-12-10; the
trunk design with a promotion gate decided on 2026-12-10, `ci-gate` the third required check the same day; the location
app's core merged on 2026-12-10, and its map-first build on 2026-12-13; daily live guards from 2026-12-12; no
interactive login on the nodes decided on 2026-12-12 (not built); and Flux the one writer of the load balancer's
cloud provider from 2026-12-14. [Now](now.html) and [Progress](progress.html) carry what moves.

#### The second half of December 2026

Three phone apps moved in, a robot learned to draw, and the owner's own daily use became the test. Written 2026-12-28.

- **2026-12-15.** [Loc8](apps.html), the location app, live at home. Two days later the owner's phones reach it away from home too,
  encrypted all the way, with a second step at sign-in. Nobody else can.
- **2026-12-16.** The bench rig [draws](mower.html#it-draws): a heart in 23 seconds, then a portrait one metre tall.
- **2026-12-18.** [A real robot mower opened](mower.html#the-real-mower-opened-2026-12-18), and its motors measured. A second build is decided
  the day after; the LEGO rig stays as it is, as the reference.
- **2026-12-18 to 21.** [Local AI models measured](local-models.html) against a cloud model on our own kind of code.
- **2026-12-19.** [About 25 other software factories](sdlc.html#beside-other-software-factories-december-2026) read and compared with ours.
- **2026-12-22.** [Talk](talk.html), the chat app, live at home. The rig draws [a two-metre Santa](grotto.html) in seven minutes, and
  a page lets a reader [draw for the robot](draw.html).
- **2026-12-23.** A turn: product work comes before more platform. The platform is there to carry apps, not to be admired.
- **2026-12-25.** The mower's new direction, [eyes first](mower.html#next-a-real-mower): a camera, wheel counters, a gyro and plain GPS.
  Loc8 keeps sending from a locked phone in a pocket for a whole walk.
- **2026-12-26.** Warn gets a new phone app that reads a warning out loud. Talk gets events with a live map. Each app gets
  [a dot that says whether it works](apps.html#a-dot-that-says-whether-it-works).
- **2026-12-27.** [Three GPS modes](apps.html#what-one-night-cost-the-battery) in all three apps, and
  [one ride measured against a bike computer](apps.html#one-ride-against-a-bike-computer).
- **2026-12-28.** Events in Talk can be planned ahead. The second copy of Loc8's and Talk's backups forgets after 7 days, as the apps
  promise. Rebuilt base images merge themselves. A date that comes near sends a message and no longer stops every change. An admin page for
  the three apps is in the cluster and cannot be opened yet. It will never show messages or places. And every page here was read
  against what really runs. Many were a month old, so the first ones were written again, shorter.
- **2026-12-29.** Two decisions. Flaws are handled with open standards and the decisions in git,
  [not with the tracker V1.0 had](devsecops.html#a-decision-about-a-flaw-written-once). And everything is made ready to be sold,
  [though nothing is for sale](compliance.html#ready-to-sell-without-selling).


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

It is not all forward. In 19 rows of the diff list V1.0 was still better on 2026-12-28, against 30 on 2026-11-11. Most of the
watching and scanning is rebuilt, often thinner: [what V1.0 did better](versions.html#what-v10-did-better).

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

*Added 2026-12-13; the home page's part, and the reliability, operations-agent, self-grade and embedded parts, added 2026-12-14.* The pages that describe the platform today give V2.0 the focus. What they used to say about V1.0 is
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

#### The old chain, as measured 2026-10-09 to 2026-10-27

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

*Moved from [DevSecOps](devsecops.html) on 2026-12-13. "Above" and "below" mean within this part.*

#### What this part covers

Everything in this section describes the platform that was torn down on 2026-11-10, written
as of the dates in each part (2026-10-09 to 2026-10-27). **None of it is current.** It is kept
because findings and lessons should not vanish with the machines they came from. Hand-typed
counts below are the last values measured on that platform, not live figures.

##### V1.0's gates, until 2026-11-10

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

##### What gets scanned: derived from the cluster, never typed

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

##### Prioritising without lying: two axes, both derived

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

##### Exposure was asserted, not assumed (public edge, until 2026-11-10)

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

Internal pages of an app that sat under a public path were closed the same way, before the list of allowed paths was read.
One of them, the metrics page, named every address of the app's API: as telling as leaving the API's own description open.

**Two places stated what was public, so they were checked against each other.** The edge
configuration *enforced* the allowlist; the scanner's classifier *labelled* by it. A verifier
failed the build if they disagreed, otherwise projects would be tagged with an exposure they
did not have, silently, in the reassuring direction.

##### Below the application: hosts, kernels, and what "patched" means (as of 2026-10-09)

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

##### From finding to tracked work, without a human retyping either side (history)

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

##### Chaos, and a safety controller that has teeth (history)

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

Real screenshots, taken on an Android phone and in the iOS simulator on 2026-10-09 against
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
request**. Members appear on a map as coloured pins that fade as their last fix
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

The next version of Talk is described on [its own page](talk.html). A first version runs, for its owner only, with groups, chat and events with a live map; repeating events, results for the group and end-to-end encryption are not built.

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

#### What they were not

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
- **Release is demo-grade.** Debug-signed Android builds, an unsigned iOS archive unless a
  distribution identity is present, no store submission.

Several of these are the kind of gap [the lessons page](lessons.md) is about: the README
and the code disagreed, and the code was right. The apps' own READMEs still describe
features, such as push notifications, that the code does not have.


### V1.0 on the home page: what it ran, measured and corrected

*Moved from [the home page](index.html) on 2026-12-14, unchanged in substance.*


Everything from here down was measured on, or says something about, the cluster that ran until it was torn down on 2026-11-10. It
is kept because the record is the point, with the dates it was true on. **None of it is a claim about the new cluster.** Where a
sentence names a figure, it was read on the date given and not re-measured since.


#### What the page said and what it measured, as of 2026-10-27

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
estate down on purpose from 2026-10-14 to 2026-10-18, a planned shutdown, so that window carried roughly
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

#### A correction on those databases, 2026-10-09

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

#### Corrections, 2026-10-27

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
  2026-10-14 to 2026-10-18, when I had shut the whole estate down on purpose. See [the status page](status.html#notes-on-the-badge-wall).
- **Fault injection** was described as running hourly on weekdays. It last fired on 2026-10-13. See
  [reliability](history.html#fault-injection-is-paused-by-its-own-safety-gate).

#### Corrections, 2026-10-09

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
- **"No single points of failure", "RPO 0, proven" and "Docker Swarm compatible".** The profile page said all three, and that
  the AI runs inside the cluster. None was true. The databases copied without waiting while the text promised no lost write.
- **A late heartbeat.** The badge once read `late` while the alerts worked. My first explanation, that another check was overdue,
  was wrong: the check allowed five minutes for a message sent every five minutes.
- **Four of thirteen failure domains** was stale at the time (the self-grade of 2026-09-09 said seven of thirteen).
- **A licence and a security policy.** The compliance page carried an MIT badge while this
  repository had no licence file, and the only security policy lived in a private repository.
  As of 2026-10-09 both exist here: [MIT for the code and CC BY 4.0 for the
  writing](https://github.com/schultzzznet/schultzzznet/blob/main/LICENSE-docs), and a
  [security policy](https://github.com/schultzzznet/schultzzznet/blob/main/SECURITY.md) with
  private reporting switched on. See [compliance](compliance.html).

##### What it ran, as of 2026-10-27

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
  paused by their own safety gate and had last fired on 2026-10-13. [The account is on the reliability page](history.html#fault-injection-is-paused-by-its-own-safety-gate).
- **An operations agent** that read cluster state, correlated it and proposed remediations.
- **Automated assertions** that documentation, inventory and reality agreed. The audit run on 2026-10-09 had 49 checks, 48 passing; the
  one that did not was Ceph not being `HEALTH_OK`, which was the check working.
- **227 alert rules loaded** (78 written here) and 31 dashboards (5 written here), on 2026-10-27.

**Failure domains (self-grade of 2026-09-09):** seven of thirteen single-fault tolerant, up from four in early July. That was a self-grade I did not re-derive, and
it contradicted the four on other pages dated earlier. It is not carried over to the new platform.

**Security on V1.0:** branch protection could not be enforced on a private repository under GitHub's free plan, so "gates" were CI
workflows and pre-commit hooks that one maintainer was bound to follow, and GitHub-native code scanning and secret scanning were off.

##### Its diagram and two dotted lines, 2026-10-27

V1.0's picture had a development side (workstation, self-hosted runners, a daily cloud reader), a public edge outside the
cluster on purpose (a relay and a reverse proxy with a default-deny allowlist), six nodes (three-member control plane, Spring Boot services,
Postgres clusters, replica-3 block storage, metrics and dashboards, a vulnerability tracker, a scheduled fault injector), and two things
outside it: the operations agent with its local model, and the external referees. The two dotted lines that mattered were the agent's narrow,
allowlisted write path and the referees grading from outside. *A monitor that dies with the thing it monitors is not a monitor.*

#### Why build it this way

**Why build it this way instead of stopping at a tutorial:** a system nobody has to operate
teaches a smaller skill than one that is running, with real incidents and a real pager. The
scars (a nine-day silent outage, a drain that removed its own control surface, a reboot
daemon that quietly never rebooted anything) exist only because the thing they happened to
was live. **On V1.0 the load was synthetic; the incidents were not.** Power cuts, thermal throttling,
disks reporting `FAILING_NOW`, a carrier-grade-NAT boundary, an ISP, a public entrance that
had actually been down, and kernel upgrades rolling across the machines unattended, one node
at a time, at whatever hour the kernel lands. The failures were never the part that needed
simulating.

##### AI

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
so the statement that no cluster data leaves the house was true until that date and not after. [The whole loop, with the numbers](history.html#the-loop-two-models-one-human).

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
the numbers, is on [the agent's page](history.html#the-agent-since-2026-10-26).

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

#### Why go to this much trouble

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

#### So what happens to it now? (assessed 2026-10)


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


### V1.0 reliability: what the old platform measured

*Moved here from [High availability](reliability.html) on 2026-12-14, whole and dated. None of it is current.*

#### V1.0, until 2026-11-10

*Torn down on 2026-11-10 and kept as the record of what was learned. Everything below this line
describes V1.0, as it was on the dates given, and none of it exists now. Figures are
hand-typed from the last readings, not regenerated.*

V1.0 scored itself **7 of 13** failure domains genuinely tolerant on 2026-09-09. Its
block storage kept three copies over four disk daemons. The restore drills of its eight
databases were waived at the wipe: three of the eight had been restored from the NAS copy on
2026-11-08 (134 s, 179 s and 968 s for 1.8 GB), five had not.

> **Retraction, 2026-10-09.** This page said four of thirteen failure domains were tolerant,
> and in one place nine gaps open against fifty-one in two others. Both were wrong. The
> platform's own roadmap and the estate page said seven of thirteen; this page was the one
> that had not been re-read. It also said the application databases replicate
> synchronously, which was untrue from 2026-09-16 to 2026-10-09 ([below](#the-upgrade-that-kept-the-uptime-and-lost-the-guarantee)).
> An audit page that is itself unaudited is the failure it describes.

##### The old inventory (cluster replica counts read 2026-10-21)

Thirteen failure domains. A domain was only marked tolerant once the running replica count and
the placement rules had been read back from the live API, never from the manifest. The rows for
the public edge, the switch and power, and the operations agent were not cluster-measured.

<table>
  <thead>
    <tr><th>Domain</th><th>Verdict</th><th>Shape</th></tr>
  </thead>
  <tbody>
    <tr><td>Control plane</td><td><strong>Tolerant</strong></td><td>3-member embedded quorum on the fastest disks in the fleet, and a floating API address; the address-holding service ran on all three members and the address failed over between them (shipped 2026-08-16, below)</td></tr>
    <tr><td>Relational data</td><td><strong>Tolerant</strong></td><td>Every cluster archived its write-ahead log continuously. The four application and identity clusters committed with <strong>quorum-synchronous</strong> replication again from 2026-10-09 (<a href="#the-upgrade-that-kept-the-uptime-and-lost-the-guarantee">they had been asynchronous for 23 days</a>). The two-instance clusters were asynchronous by design</td></tr>
    <tr><td>Block storage</td><td><strong>Tolerant</strong></td><td>Every block stored three times over four disk daemons, read back from the live cluster</td></tr>
    <tr><td>Stateless applications</td><td><strong>Tolerant</strong></td><td>2 replicas each, <strong>hard</strong> topology spread, and a disruption budget on all but one</td></tr>
    <tr><td>Identity</td><td><strong>Tolerant</strong></td><td>2 replicas (read 2026-10-21) with database-backed cluster discovery. The cross-pod login exchange that proved it was last run 2026-07-03</td></tr>
    <tr><td>Ingress</td><td><strong>Tolerant</strong></td><td>2 of 2 replicas ready</td></tr>
    <tr><td>Cluster DNS</td><td><strong>Tolerant</strong></td><td>2 of 2 replicas ready, with a disruption budget</td></tr>
    <tr><td>Object store</td><td>Partly</td><td>One pod. Its volume sat on replicated block storage, so the data survived a node and the service did not</td></tr>
    <tr><td>Monitoring</td><td>Partly</td><td>Alert routing had 2 replicas. The metrics store, the dashboards and the log store were one replica each</td></tr>
    <tr><td>Image registry</td><td>Single</td><td>One pod on one read-write-once volume; see below</td></tr>
    <tr><td>Public edge</td><td>Single</td><td>One small machine (not cluster-measured)</td></tr>
    <tr><td>Physical layer</td><td>Single</td><td>One switch, one power feed (not cluster-measured). An explicit accept</td></tr>
    <tr><td>Operations agent</td><td>Single</td><td>One instance (not cluster-measured). Losing it degrades autonomy, not availability</td></tr>
  </tbody>
</table>

The physical layer was an accepted gap, not an oversight, and it still is: the new platform has
the same one switch and one power feed.


---

##### Two things that were deliberately **not** replicated (V1.0)

Replication is not automatically an improvement, and a register that treats "1 replica" as a
defect everywhere teaches you nothing.

**The backup agent runs single-instance on purpose.** The databases it protects are replicated
across two or three instances; the agent that ships their write-ahead logs to object storage is
not. Two agents writing to one backup destination would collide on log archiving and on which
base backup is current, and the failure mode is a *corrupted recovery point*, which is strictly
worse than a backup agent that is briefly absent. High availability of the data and concurrency
of the backup are different properties, and only one of them is wanted here.

**Low-stakes internal dashboards run one replica each**, and the register says so rather than
scoring them as gaps. Being honest about what does not need to be redundant is what makes the
rest of the register credible.


#### The replication that would have been theatre

*(V1.0, 2026-09.)* The image registry was the last stateful single point in the delivery path, and it cannot be
replicated as built: one pod, one read-write-once volume.

The obvious fix, two registry replicas over shared object storage, was rejected after being
written down, because the object store underneath is *itself* one pod:

```mermaid
flowchart TD
  subgraph WRONG["Tempting — and still a SPOF"]
    R1["registry replica 1"] --> M1[("object store<br/>1 pod · replicated volume")]
    R2["registry replica 2"] --> M1
  end
  subgraph RIGHT["Actual sequence"]
    S1["1 · add a storage host<br/>(done, 2026-09-03)"] --> S2["2 · make the object service redundant"]
    S2 --> S3["3 · move the registry onto it"]
  end
```

Two replicas over one dependency is a **relocated** single point of failure wearing the badge
of a fixed one, and it is worse than the honest version because it stops anyone looking. The
register carries it as blocked-on-prerequisite rather than as done. (The object store's *data*
is no longer a single copy, since its volume moved onto replicated block storage. The *service*
still is one pod, which is what the registry would be leaning on.)

The ordering used to be driven by a harder constraint. Until early September the block storage
ran on exactly three hosts, so a drained node could not be re-replicated onto anything and
planned maintenance consumed all storage redundancy. A fourth host joined on 2026-09-03 and the
constraint is history. The distinction it taught is still true: the small quorum of
**monitors** rebuilds itself on another host in minutes, the way etcd does, while **data
replicas** need a distinct host to go to. A second failure in that window used to mean blocked
writes, which is why a maintenance runbook exists for this layer and nowhere else on the
storage side.

---

#### Scheduling by fact, not by hope

*V1.0, until 2026-11-10; not running now. Read it as history.*

Machines spanning a decade of hardware generations (chosen as a handicap, on purpose: if it runs here, it runs anywhere) do not schedule safely under a single
"a node is a node" model, so nodes carry labels for disk speed and CPU class, and workloads
are steered toward suitable nodes with a *soft* preference, never a hard requirement: the ideal
node being full or cordoned should degrade placement, not block it.

> **Correction, 2026-10-09.** This page used to say those labels were *measured*, along with
> thermal headroom. They were assigned by eye at inventory time and have never been checked
> against a benchmark; that check is an open gap. The labels for disk speed and CPU class are
> on all six nodes of that fleet. A thermal label was on one.

One label is different in kind: a single node is labelled by **role** as the deliberate
fault-injection target, so that chaos tooling can be pinned to it specifically.

**That distinction was learned the expensive way.** A cluster-management controller had been
scheduled onto the fault-injection node alongside the workload it was supposed to help guard,
so powering that node off for a real test took the controller down with the very target it
existed to supervise. The fix became a standing rule: **hard-pin only deliberate targets,
never anything the cluster depends on to recover.**

A second, quieter defect came from the same audit: the labels lived in a provisioning playbook
and in the inventory it was supposed to read from, and the two drifted apart. The fix was to
delete one of the two sources, so labels are derived from the inventory alone. **Two sources
of truth is a bug with a delay on it, not a redundancy.**

---

#### Restore is drilled, not assumed

*V1.0, until 2026-11-10; not running now. Read it as history.*

A backup nobody has restored is a belief, not a control. So restoring one was a standing,
non-destructive drill: any database could be restored from object storage into a scratch
namespace, fingerprinted against the live one, and torn down again, on demand. No such weekly job exists on the new platform.

**What was measured, and when.** Write-ahead log shipping is configured to bound the recovery
point at five minutes, and archiving is healthy on every cluster in the last snapshot taken before the teardown (2026-10-27). It also ran as a weekly drill. No weekly restore job exists on the new platform. A real timed restore came back in **about two minutes** on 2026-07-02, on the
previous major version and before the September rebuild. It has not been re-timed since, and
the drill itself was found reading a path the cluster no longer writes to, and fixed on
2026-09-29, which is how a drill rots when nobody runs it. Until it is re-timed, the two
minutes is a July figure.

The whole platform is rebuilt from its own declarative state too: once in July 2026 by tearing
the live cluster down and rebuilding it from nothing, and again in September, when the fleet
went from nine machines to six. What has *not* been exercised is a rebuild onto a different set
of machines with the data restored into it. That drill exists and is still an open row. A wrong
foundational decision caught by a rebuild costs an afternoon; caught in production it costs a
migration project.

The rule is the same beyond the databases, and only for data **nobody else holds**: caches and
proxies are deliberately not backed up, because they re-download.

- **The OTA release store.** An empty artifact repository is started in a throwaway namespace,
  configured from its declaration, compared against the live one (zero drift, identical
  repository list), and refilled from the backup with every file checksum-verified *before*
  upload. The drill also has to fail where it should: a rebuilt repository with no releases is
  an outage for every device, so the client check must refuse it until the restore runs.
- **The signing keys.** Losing them means no device takes another update. They are encrypted
  on the build host to a key that lives offline, pulled into versioned storage the writer
  cannot delete from, and copied off-cluster. The drill decrypts the latest copy and compares
  every file against the live originals, and it must also *refuse* a copy with one byte changed
  and a decryption under the wrong key.

---

#### The cluster must not need itself to start

*V1.0, until 2026-11-10; not running now. Read it as history.*

The home network's DNS resolver moved **onto** the cluster. Two failure modes came with it, and
one of them happened.

**It happened:** the load-balancer integration publishes a port by capturing traffic to that
port on *every local address* of every node, including the node's own local resolver on port
53. For about ten minutes the nodes could not resolve anything, because their own lookups were
being answered by the new service's plumbing. The fix was to publish the resolver on the one
shared virtual address only, and the deploy now asserts that every node can still resolve a
public name.

**It would have happened next:** once the network hands out the cluster-hosted resolver, a node
that uses it needs the cluster running in order to pull the images the cluster needs to start.
A cold start would deadlock on itself. So the nodes are pinned to public resolvers, ignore what
the network hands them, and the provisioning run checks that none of them resolves through the
cluster. The rest of the house does; the cluster itself does not.

> Any service a cluster hosts for others is a dependency the cluster must be able to start
> without.

---

#### The monitoring stack was the single point that mattered most

*(V1.0. History, 2026-08-14. The placement below was fixed before the teardown. On the new platform on 2026-11-11 the monitoring stack runs and was read that day: 18 of 18 scrape targets up, 12 alert rules.)*

Metrics, alerting, dashboards and logs all ran on one node, with their volumes pinned to that
host's disk. When that node was cordoned for planned maintenance, **alerting went dark for
about nine minutes**: the alert router was evicted mid-reschedule, and creating a silence
failed outright while it moved.

Nothing was lost. Quorum held, the databases recovered unattended, the workloads rescheduled.
**The operator was blind while it did it**, during precisely the window that needed visibility
most.

> An observability stack that shares a failure domain with the thing it observes is not
> observability. It is a report that stops arriving at the moment it becomes interesting.

The mitigation was deliberately unglamorous: a retention cap so the metrics store cannot fill
its own disk (a cap by days and a cap by size, whichever came first), alert-router discovery instead of a
hardcoded address, and a scheduled capacity check that **bypasses the metrics stack entirely**
and posts into the alert router's own API. If the primary path is what broke, the check that
finds it must not run through the primary path. The components have since been spread across
nodes with their volumes on replicated storage. They are still one replica each, apart from
alert routing, which is why monitoring stays *partly* tolerant in the table.

---

#### The drain that removed its own control surface

*V1.0, until 2026-11-10; not running now. Read it as history.*

This is the incident worth the whole page.

The cluster's *data* had been redundant for months. Its **control surface had not**. Every
tool pointed at one machine by name: the API endpoint in every kubeconfig, the alert router
URL baked into scripts, the registry hostname, and a partially-populated set of local host
entries that were stale on most machines.

Cordoning that one node for maintenance therefore removed the tools required to manage the
cordon. What should have been a runbook became **forty minutes of improvisation.**

```mermaid
flowchart LR
  D["cordon one control-plane node"] --> A["kubeconfig points at it — API unreachable"]
  D --> B["alert router URL points at it — silence creation fails"]
  D --> C["registry hostname points at it — pulls stall"]
  A --> X["the drain removed the means of managing the drain"]
  B --> X
  C --> X
```

Four things came out of it, and only one is the obvious one:

- **A floating control-plane address** was the permanent fix, and **it shipped on
  2026-08-16.** It had a prerequisite that bites hard if missed: the virtual address must be
  present in the API server's certificate *before* it is announced, or every client fails
  certificate validation and you have converted a partial outage into a total one. The
  certificate went first, then the address.
- **A pre-flight safety check** that, before cordoning anything, reports **what loses its last
  Ready pod** if this node goes, answered from live state.
- **Address regeneration from the inventory**, because the hand-maintained entries had drifted
  to the point where the "failover" targets pointed at machines that were themselves degraded.
- **A non-destructive drain drill**, so the procedure is exercised on a schedule instead of
  being discovered during the emergency.

The same principle is applied again on the new platform: kubeconfig goes through the floating address, never one machine's name. It has not been tested by losing a server. There is a general shape here. **Redundancy in the data plane does not imply redundancy in the
control plane, and the control plane is what you need during the failure.**

---

#### The patching loop *is* the chaos experiment

*V1.0, until 2026-11-10; not running now. Read it as history.*

Automated OS patching usually gets filed under hygiene. On a cluster designed to survive
losing any one machine, it is more valuable than that. The design claim is: lose one node and
nothing stops. A reboot **is** losing one node. So every automated patch cycle (cordon, drain
honouring disruption budgets, reboot, rejoin, one machine at a time) is an unattended,
production-workload single-fault experiment that nobody had to schedule.

```mermaid
flowchart LR
  P["security patch lands"] --> S["sentinel: reboot required"]
  S --> L["cluster-wide lock · one node at a time"]
  L --> G{"health gate<br/>is the cluster quiet?"}
  G -- no --> W["wait"]
  W --> G
  G -- yes --> DR["cordon + drain, honouring PDBs"]
  DR --> RB["reboot"]
  RB --> RJ["rejoin + uncordon"]
  RJ --> EV["one more single-fault scenario, survived"]
```

**The reboot window was deleted.** It was originally restricted to the small hours. That was
replaced by a *health gate*: reboot whenever the cluster is quiet, not whenever the clock says
it is safe. A maintenance window is a claim that availability is conditional on nobody
watching. If the HA property is real, it does not need the cover of darkness. **And pausing
the loop to run a chaos experiment would be backwards**: the moment you pause patching because
you are "in the middle of a resilience test," you have admitted the resilience claim is
conditional.

##### The same argument, applied to the database tier

Deleting the reboot window is easy to accept for stateless things. The harder case is the one
with the data in it, and a **major PostgreSQL version upgrade** is the case people most
readily concede a window for, because the on-disk format changes and there is no in-place path.

In September 2026 the application databases went from 16 to 18 without one. The method was to
stop treating the upgrade as an event: build the replacement cluster alongside the live one,
keep it in sync with logical replication, and make the cutover a **pause** rather than a stop.
The connection pooler holds client connections open and drains the queries in flight, so
applications block for seconds instead of receiving errors. Each database took between 87 and
142 seconds. One of them was the identity provider, which every other service authenticates
against, so it was also the one with the least room to be wrong.

What that cost, stated plainly. On 2026-09-16 the five V1.0 clusters were still running as the rollback path,
idle, as of 2026-10-27. A "temporary" double footprint that was still there weeks later was a gap;
a decommission runbook was drafted and blocked. They went with the platform at the wipe on 2026-11-10. Logical replication ran old to new only and was retired on 2026-09-28, so
nothing flows back: by construction (not by a rollback test) the old copies are frozen at the
cutover, and undoing the migration now is a data-loss decision, not a connection-string
change. Retiring them was the real deadline.

Dedicated fault injection existed on that platform and was worth having, since it covers fault classes the
reboot loop never produces. But the *most representative* single-fault test on that platform
was the one that was already running. Whether the new platform gets an equivalent patching loop is not claimed here; none is running on 2026-11-11.

---

#### The upgrade that kept the uptime and lost the guarantee

*V1.0, until 2026-11-10; not running now. Read it as history.*

The cutover above kept the applications up. It also, silently, kept less than it replaced.

The four application and identity databases had commit-time replication to a standby (any one
of two), resource limits, a connection ceiling and failover tolerations. The PG18 clusters
were built from manifests that never carried any of them, and the cutover swapped the new
clusters in without anything comparing the two. **From the cutover on 2026-09-16 until
2026-10-09 the live databases were asynchronous while this page and the roadmap said nothing
committed could be lost.** Nobody noticed, because a database that is asynchronous behaves
exactly like one that is synchronous until the day it fails over.

It was found the way the rest of this page's findings were: by asking each primary what its
replication state actually was instead of reading the configuration or the docs. On the
morning of 2026-10-09 the four clusters were given quorum-synchronous commit (any one of two
standbys), their limits, `max_connections` of 200 and their failover tolerations back, and
the quorum state was read from each primary afterwards. A guard now fails when a successor
cluster is missing something its predecessor had, which is the check the cutover lacked. The
two-instance clusters (the fleet database and the security tools') are asynchronous *by
design*, and are not part of this regression.

The stats page of that platform carried both questions side by side, what the configuration asks for and what
each primary says now, so the next disagreement is a number rather than a discovery.

---

#### …except it had never rebooted anything

*V1.0, until 2026-11-10; not running now. Read it as history.*

Which is the second half of the story, and the better half.

The reboot daemon's sentinel path was configured against the **host's** path, while inside its
container that path resolved to its own empty runtime directory, because the chart mounts the
host filesystem somewhere else entirely. So the daemon read an empty directory, concluded
nothing needed rebooting, and **logged that conclusion, hourly, on every node, for weeks.**
Meanwhile the patching half worked perfectly.

As found in August 2026, when the estate had nine nodes:

| What was true | What was reported |
|---|---|
| four of nine nodes flagged as needing a reboot, one for over two weeks | "Reboot not required" |
| **16,002 host findings, every one of them with a fix already available** | patching automation: shipped ✅ |
| four different kernel series live simultaneously across nine nodes | no alert, no dashboard anomaly |

Every one of those findings was fixed *on disk*. None was fixed *in memory*, because nothing
had rebooted.

> The register entry for this now says: **"shipped" was recorded from *deployed*, never from
> *observed to have acted*.**

That sentence is the most expensive lesson on the platform, and it keeps recurring:

- the fault injector that had never fired
- the safety controller that was never on the machine whose only job was to hold it
- the documentation workflow that ran for weeks without once succeeding
- the reboot daemon that never rebooted

None of them errored. Every one reported success. The correction is procedural: **a
cluster-privileged daemon is not done when it is deployed; it is done when it has been observed
to act.** Every one now has a non-destructive drill that exercises the behaviour on demand.

Two smaller findings surfaced in the same sweep:

- **The rolling-upgrade plan for the worker tier tolerated no taints**, including the very
  taint the reboot daemon applies while draining. So worker upgrades could not run during
  exactly the condition they were built for, and nodes sat cordoned after a reboot waiting for
  a human.
- **A health check died on a transient rate-limit response** from an API server that was
  itself gracefully shutting down. That response is *correct*, but a check without retry and
  backoff turns correct behaviour into a false alarm.

##### Once the fix was in place

A later, ordinary kernel patch (2026-08-19) is the cleanest proof that the loop does what it
claims. Overnight, and without anyone scheduling it, the daemon drained and restarted **five
of the nine nodes, including one of the three that hV1.0 quorum**, one at a time. It
surfaced three real things, exactly the way an unannounced fault should:

- A database replica failed to recover cleanly from its restart, the second time that failure
  mode had appeared. It was correctly caught and was still open work, not a claimed fix.
- A monitor watching for a stuck platform upgrade went blind for the same reason as above, the
  same class of defect recurring, which says how easy it is to reintroduce.
- [The operations agent](aiops.md), armed and watching, saw a container caught in a restart
  loop during the disruption **and refused to touch it**, because restarting a crash-looping
  container erases the evidence needed to diagnose why. That refusal is written into its rules
  on purpose; an unattended agent doing *nothing* was the load-bearing behaviour.

It was happening again on 2026-10-09, when the audit behind this rewrite found
five of the six nodes flagged for reboot within about an hour and the daemon already working
through them, and the nodes were then running three kernel builds: two on the 6.8 series,
four on the 7.0 series in two builds. The wave was mid-flight at read-back, which is the loop
working, not failing.

##### The newest instance: a replica that was there and did not stream

Redundancy you believe you have and do not is the page's whole subject, and 2026-10-09 added a
quiet version. A replica of one of the application databases had diverged from its primary at
a failover on 2026-09-25. It stayed in the cluster, counted as an instance, looked present,
and **did not stream for fourteen days**. Nothing alerted, because the replication-lag metric
describes how far behind a *streaming* replica is, and was blind to one that was not
streaming at all. It was found only when the replica was restarted and crash-looped. Two
earlier diagnoses of that crash, a corrupt checkpoint and a stray timeline file, were wrong and
are retracted; the cause was the divergence at the failover.

The property to assert is not "the lag is low" but **"every replica is streaming."** Three
alerts now cover that class: a replica not streaming, a container crash-looping, and an
instance not ready.

---

#### The alert that was correct, deployed, and could not fire

*V1.0, until 2026-11-10; not running now. Read it as history.*

One more in the same family, and the most instructive to read as code, because nothing about it
looks wrong.

A node ran **23.5% of every 24 hours above 90 °C**, 10.3% above 95 °C, touching the 100 °C
throttle limit. Two alerts existed for exactly this. Neither fired, once, in a week. They were
written the way everyone writes them:

```yaml
- alert: NodeCoreTempHigh
  expr: node_hwmon_temp_celsius > 90
  for: 10m
```

`for:` requires the condition to hold **continuously**. The temperature crossed the line and
fell back every couple of minutes, so the ten-minute timer reset every time it dipped. The
worse the oscillation, the blinder the rule. The fix is to stop measuring *time continuously
above* and start measuring **fraction of time above**:

```yaml
- alert: NodeCoreTempExcursions
  expr: |
    avg_over_time(
      (max by (instance) (node_hwmon_temp_celsius{chip="platform_coretemp_0"}) > bool 90)[1h:1m]
    ) > 0.10
  for: 15m
```

`> bool 90` is the whole mechanic: it turns each sample into `1` or `0` rather than filtering
the series, so `avg_over_time` of that *is* the duty cycle. **This generalises well beyond
temperature**: error rates, queue depth, saturation, p99 latency, anything bursty. If a signal
sawtooths across its threshold, a `for:`-based rule is structurally incapable of seeing it.

Two things worth knowing before you deploy one:

- **After a genuine fix the alert keeps firing** while pre-fix samples roll out of the window.
  Observed here: 18.3% → 13.3% → 10.0% → resolved. That is the rule working correctly, and it
  looks exactly like the fix not working.
- **Check the unfiltered cardinality of your metric first.** Unfiltered, the link-speed metric
  was 186 series when first looked at (198 on 2026-10-09), mostly virtual interfaces, and
  leftover bridges report `-1`, which as a "degraded link" rule would have fired forever. That
  near-miss was caught only because the first "verification" query had already been filtered,
  so it proved nothing. *Check the shape of a metric with the filters off before trusting a
  rule built on it.*

And the punchline, which is the actual reliability lesson: the cause was not dust. The alert's
own description listed dust, airflow, fan bearings and thermal paste, so both machines were
opened and physically cleaned first, and the temperature did not move. It was the **CPU
frequency governor**, sitting at `performance`, pinning every core near max turbo at 4% CPU.
Switching it took the node from 85 °C at 4332 MHz to 51-54 °C at 800 MHz **within fifteen
seconds**, and package power from 8.23 W to 3.35 W.

> An alert description that lists the wrong causes will send you to do the expensive ones
> first. The description is part of the control, not documentation attached to it.

*On 2026-11-11 this rule is not shown to be loaded anywhere: 12 alert rules were loaded in the monitoring stack, but this rule is not among those counted as shown.* The runnable rule, with a second worked example applying the same shape to HTTP error rates,
is [in the examples directory](https://github.com/schultzzznet/schultzzznet/blob/main/examples/duty-cycle-alert.yaml).

---

#### The estate was shut down on purpose for four days

*V1.0. Added 2026-10-27. 14 to 18 October 2026.* The same pause path was used once more at the teardown on 2026-11-10.

I took the whole estate down on purpose, and brought it back on the 18th. This
was a planned shutdown, not an outage, and an earlier version of this page treated it as an
unexplained one. It is on the page anyway because it was the first cold start the platform has had,
and what the estate did on the way back is the same lesson as the rest of the page.

- **What healed itself.** The cluster came up, the databases recovered, and the scheduled database
  backups completed again in the early hours of the 19th.
- **What did not.** Five catch-up database backups, created as the nodes returned, failed on the
  cold start and were never retried (the schedule made them moot). Two cron-driven jobs that
  derive and prune the bills of materials had last succeeded on the 14th; their catch-up runs hit
  their retry limit within a minute of four nodes becoming ready, and nothing noticed. The exposure
  check on the public edge did not run from the 14th to the 17th, which a shutdown explains and a
  restart should have made up.
- **What the badges did.** The two outside referees (the uptime probe and the heartbeat) recorded
  the gap correctly, and had no way to be told it was planned. The seven-day uptime figure fell to
  roughly a third, and the 30-day one carries the four and a half days until they leave the
  window in mid-November. A maintenance window that the badges understand is not built.
- **What this did not test.** Nothing reached a person, and none needed to: I was the person who
  had switched it off. Whether an unplanned outage would reach anyone is still unproven, because
  both referees notify by email only. Routing them to chat is on the register.
- **What changed because of it.** Scheduled GitHub workflows that go red or stale are now reported
  daily by a guard (2026-10-24), and bringing the estate down and up now has make targets (pause,
  resume, shut down, start up; 2026-10-18) instead of pulling power.

The pattern is the one this page keeps finding: jobs that were configured, scheduled and green
while quietly not running. Catch-up jobs that fail within a minute of a restart, with no alert,
are that class exactly. A planned shutdown was the cheapest way to find them.

---

#### Fault injection is paused by its own safety gate

*V1.0. Added 2026-10-27. Fault injection is not running on the new platform on 2026-11-11.*

Two Chaos Mesh schedules (a pod kill and a 25 percent packet loss, hourly on weekdays in the
daytime) run against a sandbox workload, behind a safety controller that pauses them whenever the
cluster is not in steady state. That controller is the part of this page worth copying, and on
2026-10-27 it is also the reason the injection is not running.

- **They last fired on 2026-10-13.** Both schedules are paused now, by the controller, because two
  warning-level alerts have been firing since the previous morning (a failed job, and a database
  backup component sharing a node with its primary). The gate vetoes on *any* warning.
- **From 13 to 23 October they were paused for a worse reason, and the controller was right to
  distrust the check, not the cluster.** Two latches kept the gate shut. An out-of-memory alert
  was latched critical by three old kills, because the metric it read keeps a pod's last
  termination reason until the pod object is recreated; the rule now needs a restart in the last
  thirty minutes, with unit tests pinned so the old expression fails them. And the alert that
  fires when chaos *stops* firing cannot fire while chaos is paused, which made its own
  can-this-alert-fire guard fail, which raised a guard-failed alert, which the gate also counted.
  Both were broken on 2026-10-23 and the schedules read armed.
- **So: armed is a reading of one moment, again.** The fix for the latches did not make the
  schedules fire; it made them *able* to. Whether a gate that vetoes on any warning is the right
  threshold for an estate that rarely has none is an open question, and the honest summary today is
  that fault injection contributed nothing to the reliability evidence on this page for two weeks.

---

#### The gap register, and why closing things you will never do matters

*V1.0, until 2026-11-10; not running now. Read it as history.*

Gaps were tracked in one register, ordered by **risk × leverage** rather than by technology
area:

| Tier | Meaning |
|---|---|
| **P0** | Launch gate, legal, or irreversible data loss |
| **P1** | Reliability and trust — material operational or user-trust risk |
| **P2** | Leverage — cash in an existing strength for disproportionate value |
| **P3** | Breadth and polish |

Each row carries what the gap is, why it matters and an effort estimate. Since 2026-09-30 a
closed row collapses to a single line and its full story, with how it was verified, moves to a
frozen archive; nothing is deleted, because the reasoning is the valuable part.

**The old repository's register held 87 open items and 44 closed ones on 2026-10-27**, hand-typed here, counted by
the stats script of the time. The new platform's register of single points is above and counts differently. That number is
published deliberately, and it is meant to be read as a *positive* figure rather than a
confession. 87 known weaknesses in a system this size did not mean 87 things were broken;
it means they have been **found, written down, argued about and prioritised** instead of
being discovered later by someone else, or never. A project with a short register has usually
not looked. Its length is a measure of attention, not of decay.

The reason closing matters is a clean-up on 2026-08-10, which took 59 open items to 25 on a
different counting basis from today's. The 34 that closed break down like this:

| Outcome | Count |
|---|---|
| verifiably **done**, checked against the live cluster or the repo | 17 |
| **obsolete** — superseded by an architecture change, or referring to something that no longer exists | 8 |
| **won't do** — deliberately declined, with the reason recorded | 9 |

Half of the closures were work. The rest was **admitting what was never going to
happen**; a backlog that only grows is not a plan, it is a wish list that quietly makes every
real item look less urgent.

> **The count was wrong for about an hour on 25 August, and how it was wrong is worth keeping.**
> The first attempt counted a row as closed if the line contained a tick, but the table has a
> second column that *also* uses a tick, to mark "closing this deserves its own decision
> record". Open items were therefore counted as closed, and the published figure was
> flattering by exactly the amount the mistake allowed. It was caught by re-deriving the number
> a different way, which is the only reason this paragraph exists rather than a quietly wrong
> badge, **and it is the same failure this whole page is about: a plausible measurement,
> produced by a method nobody checked.** This page has since done it again, with a hand-typed
> nine, so the figure was generated until the teardown.

**The register grew by eight on 25 August 2026, and that is the mechanism working.** Those
eight came from writing down, for every tool in the stack, *which parts of it are deliberately
not used*, a question nobody normally asks. The answers included: the only tier of the stack
with no static security analysis at all is the mobile one; a scanner already deployed on every
node has a whole category of its checks switched off; the aggregator collecting every security
finding was being used as a bucket rather than a queue; and a hand-applied fix for a
cluster-wide outage was living outside version control with no check able to see it. **Asking
a documentation question found more real gaps than the last several weeks of operating did.**

That is also the honest description of the working method here: run it, inspect it, correct
it, write down what was learned, run it again. Most entries exist because something was
*deliberately* poked until it admitted a weakness. **The mistakes are the input, not the
accident**, which only works where being wrong is cheap and nobody is defending a reputation
instead of a system.

A representative sample of what the register has caught, all found by operating the system
rather than by reading it:

- **Identity ran `0/2` ready for nine days with zero alerts**, while still serving logins. A
  cluster-internal race left the readiness probe reporting failure and nothing noticed,
  because the alert rule's namespace selector covered the application namespace and not the
  identity one. It surfaced only when an unrelated storage incident forced a crash loop. The
  fix was two lines; the blind spot was nine days wide. *An implicit contract, "if it serves
  traffic it is healthy", is not monitoring.*
- **Licence data was generated correctly, then deliberately deleted** immediately before
  upload, by a single filter clause added months earlier for a reason that had since expired.
  It was found by testing the assumption, *does the tracker actually reject this?*, rather
  than by trusting the comment that said it did. It did not. Several applications went from
  zero licences to a full set, and the copyleft policy started firing.
- **There was no central secrets manager**, and it was written down as an open P1 rather than
  implied away: the recurring root cause behind a whole class of credential bugs. On
  2026-10-25 every Secret in git became encrypted (SOPS and age). What remains open is
  rotating the old values and encryption at rest in the cluster, so this is half closed, not closed.

### V1.0 operations agent: a narrow, audited write path

*Moved here from [the operations agent](aiops.html) on 2026-12-14, whole and dated. It describes V1.0's agent and alerting loop as built and measured up to 2026-10-30; none of it is current.*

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

#### The loop: two models, one human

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

#### It runs outside the cluster, deliberately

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

#### What it read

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

#### Two paths in, one guardrail authority

A cluster action reaches execution through exactly one of two entry points, and both are
forced through the same builder before anything is allowed to run.

> *I had to be in the driver’s seat. I had to tell it what I wanted, and I had to be the
> reviewer, the auditor of what was coming out.*
> — DHH on the first phase of agentic development, [Lex Fridman Podcast #501](https://lexfridman.com/dhh-2/) (2026)

For this agent that is the permanent design, not a transitional one. The guardrails are not
a stepping stone toward a model that runs unsupervised; they are the point.

##### Chat path

A deterministic parser handles ordinary phrasing; an LLM router only takes over when the
parser misses and the text looks like it wants a mutation. Neither one ever produces a
command. Both can only emit a skill name plus typed parameters, chosen from a **closed
vocabulary of {{ skills }}**: scale, restart, drain, activate, rebalance, backup. **Every
chat-triggered action, all {{ skills }} skills with no exceptions, is posted as a dry run and
waits for an explicit human approval.** There is no unattended path from a conversation,
however additive the request looks. An approval that nobody clicks expires after ten minutes. Since 2026-10-26 only people on a named approver list can request or approve one; an empty list means nobody.

##### Alert path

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

##### Shared guardrails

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

##### The refusal list is the load-bearing half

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

#### The chaos safety controller, and fail-closed as a default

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
[the reliability page](history.html#fault-injection-is-paused-by-its-own-safety-gate).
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

#### The lesson that makes this page honest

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

#### A scar worth keeping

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

#### How it is evaluated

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

#### The agent since 2026-10-26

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

### V1.0 self-grades: the ladder, the radar and the portfolio

*Moved here from [Quality](quality.html) on 2026-12-14, whole and dated. These grades belong to V1.0 and are not counted as current.*

#### Self-grades of V1.0 (2026-08-06 to 2026-10-18)

Everything below graded V1.0 and its sibling subjects. **None of it is the new platform's score.** It stays, dated, because a score you can revise silently is not a measurement, and because the shape of it (which rows were weak) is the best account of what the new platform was built to fix.

Two independent scoring systems ran: a **narrative ladder**, five levels from ad hoc to elite, scored per domain with the evidence in prose, and a **weighted capability radar**, a small purpose-built, dependency-free Python tool scored 0 to 5 against a stated target.

##### The narrative ladder, graded 2026-09-09

`L3` is the bar a paid public product must clear; `L4` is elite and only worth reaching where the domain is core to the product's identity or risk. **The target column is deliberately not `L4` everywhere.**

| # | Domain | Current | Target | Trend |
|---|---|:---:|:---:|:---:|
| 1 | Engineering foundations | **L3** | L3 | ↑ |
| 2 | CI/CD & delivery | **L3** | L4 | → |
| 3 | Reliability & SRE | **L3** | L4 | ↑ |
| 4 | Observability & telemetry | **L3** | L3 | ↑ |
| 5 | **Security & supply chain** | **L4** | L4 | → |
| 6 | Data & privacy engineering | **L1** | L3 | → |
| 7 | Legal & regulatory | **L1** | L3 | → |
| 8 | Mobile & app-store ops | **L2** | L3 | → |
| 9 | **Product analytics & feedback** | **L0** | L3 | → |
| 10 | **UX quality** (accessibility, i18n, performance) | **L0–L1** | L3 | → |
| 11 | Governance & org-scale | **L2** | L2 | → |
| 12 | Business continuity / FinOps / vendor risk | **L2** | L2 | ↑ |

The infrastructure and operations half crossed the baseline; the product-facing half did not. Analytics was at zero, UX barely off the floor, legal at `L1` against `L3`. A maturity model that grades you green everywhere is measuring the wrong things, or is being read by its author. The three earlier ladder grades were 2026-06-05, 2026-07-31 and 2026-09-09.

> **A second opinion on the security row, 2026-10-18 (V1.0).** An outside review of the whole estate
> graded security and supply chain **3 of 5** on its own scale (not this ladder): the supply chain
> was elite for a homelab, but the application-security and in-cluster layers were baseline, with a report-only habit that had not been broken and no admission layer or network policies. Both numbers were self-generated
> (the reviewer is an AI model); the evidence behind each, not the digit, is the part to weigh. **Two of those findings, the missing admission layer and the missing network policies, are closed on the new platform (built 2026-11-10 and 2026-11-11; the baseline pod policy refuses since 2026-11-21); the report-only habit is not re-measured (2026-11-26).**

##### The radar, assessment dated 2026-08-06

The tool reads one assessment file (plain JSON: weighted capability *vectors*, each with a score, a target and the evidence behind both) and renders an SVG radar, a Markdown scorecard and, given two dated assessments, a diff. **The output is generated from one file in git**, so a scorecard six months old and one from today are diffable text, not two screenshots.

![Capability and maturity radar of V1.0, weighted index 3.47 of 5, as of 2026-08-06](assets/maturity-radar.svg)

*Caption: this radar is V1.0's self-grade, dated 2026-08-06, kept as history. It is not the new platform's score.*

On that snapshot V1.0's weighted index was 3.47 of 5, against a target of 4.47, 78% of the way there. The shape mattered more than the average:

| Strongest | Score | Weakest | Score |
|---|---|---|---|
| CI/CD & delivery | 4.5 | FinOps & vendor risk | 2.0 |
| AI-native development | 4.5 | Scalability & capacity | 2.5 |
| Security & supply chain | 4.0 | **AI operations & autonomy** | **3.0, largest gap to target** |
| Availability & HA, SDLC, docs | 4.0 | Identity & access, performance | 3.0 |

##### The portfolio, regenerated 2026-09-28

The same tool scored the wider portfolio, rolled up into one comparison.

![Portfolio maturity across four assessed subjects of the V1.0 era, average 2.72 of 5, as of 2026-09-28](assets/maturity-portfolio.svg)

*Caption: V1.0's portfolio roll-up, dated 2026-09-28. Two of the other three assessments were still marked draft from July 2026.*

The scoring was deliberately conservative, crediting only what was deployed and verified. The tool does not know or care what it grades: the same schema scored a Kubernetes platform, the application layer on it, an embedded Linux image and an unrelated robotics safety system. **A capability-maturity tool that only works on the thing it was written for isn't a tool, it's a spreadsheet with extra steps.**

---

### V1.0 embedded delivery: the tracker, the nightly upload and the heartbeat

*Moved here from [the embedded side](yocto.html) on 2026-12-14, whole and dated. The tracker and the fleet service went with V1.0 on 2026-11-10; none of this is current.*

#### Two claims on this page were false on 27 October

*Added 2026-10-27, after an outside review of the estate and a re-check of both against the build
host and the fleet service. The sections they sit in are left as written, with a pointer.*

- **"A daily job keeps the bill of materials alive."** On the morning of the 27th this was false:
  the job ran every night, and its last step, uploading the result to the vulnerability tracker,
  failed because the tracker refused the credential (HTTP 401). That was true of every retained
  nightly log, 28 of 28 completed runs from 2026-09-24 to 2026-10-27, and the logs reach back no
  further. Nothing reads the job's exit code (it is a user-level scheduled task, with no service
  unit and no alert), and its preflight probed an unauthenticated endpoint, so a dead key passed it.
  **Fixed that evening:** a new key was minted with the existing credentials script and installed on
  the build host, and an upload run by hand was accepted (SBOM and VEX, both HTTP 200). The preflight
  now authenticates with the key and stops the build up front if the tracker rejects it, so this
  failure now costs seconds instead of a night. What is not proven is the scheduled path: the first
  nightly with the new key runs at 03:30 on the 28th, and still nothing reads its exit code.
- **"The device reports back."** The section describes an agent posting a heartbeat to the fleet
  service. A proof of that is described for 2026-07-14, and I cannot support the repeat claimed for
  2026-09-01 from the release's bill of materials, which lists no agent. As of 2026-10-27 no device had reported
  since 2026-09-01 and the fleet service's device list was empty; the fleet service was removed on 2026-11-10, so this claim is superseded rather than "still true". No image
  recipe installs the agent. It is a statement about a past proof, not a current capability.



#### A daily job keeps the bill of materials alive

*(The upload step of this job failed every night from at least 2026-09-24 until it was fixed by hand on 2026-10-27, and the scheduled path was never shown to work. Since 2026-11-10 its target is gone, and on 2026-11-22 the owner retired the upload for now: see [above](yocto.html#two-claims-on-this-page-were-false-on-27-october) and the open items.)*

Once a day the build host pulls the long-term-support layer branches, rebuilds, refreshes the
CVE database, regenerates the SBOM and VEX, and re-publishes. The layer pull matters: an LTS
branch receives backported security fixes continuously, so **a daily SBOM without it is a
false sense of security**. It faithfully reports vulnerabilities fixed upstream weeks ago, and
the noise trains you to ignore it.

That job exists because the build-time checker and the tracker do different jobs, and both
are kept. The **build-time checker** is more precise for this ecosystem (the build system's
own CPE knowledge and per-recipe patch state) but it is a snapshot of the CVE data present
when the image was built. The **tracker** re-evaluates the *stored* bill of materials against
fresh data with no rebuild, no re-upload and no device involvement, so an image shipped months
ago picks up a newly published CVE overnight. A fleet cannot be rebuilt every time the world
learns something; that is the whole argument for keeping an inventory rather than only a scan
result.



#### The device reports back

*(V1.0. As of 2026-10-27 this section described a capability that was not deployed, and since 2026-11-10 the fleet service it reported to is gone: see [above](yocto.html#two-claims-on-this-page-were-false-on-27-october). On 2026-11-22 the owner retired the device heartbeats for now; nothing is built on the new platform (2026-11-26).)*

A fielded device that cannot be seen is a device you are guessing about. Each one runs a small
agent (a couple of hundred lines, **standard library only, no dependencies**, which is itself
a supply-chain decision) posting a heartbeat to a service running on the cluster.

It reports the stable machine identity, the running image version and variant, **which boot
slot is active**, system-on-chip temperature, undervoltage flags, uptime, and memory and disk
utilisation. It degrades gracefully by design: if a tool it queries is missing, the field is
null and the heartbeat still arrives. An agent that crashes because it could not read one
optional value is worse than no agent, because it takes the device off the map for the wrong
reason.

The cluster side keeps the history in a replicated database and cross-references the artefact
repository to show which devices are behind the latest published release. Verified end to end
on 2026-07-14 (release 2026.07.1): an image carrying the agent was updated over the air onto
the inactive slot, and the device appeared in the dashboard reporting its new version and the
slot it had switched to. That proof was repeated with 2026.09.1 on 2026-09-01.

The dashboard's update button deliberately **shows the command rather than running it.** The
over-the-air path that is proven is the one the tooling drives; a second, self-service
trigger would be an unproven path that looks identical from the outside. Making it real is a
small change; it has not been made because it would need its own verification.

---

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
