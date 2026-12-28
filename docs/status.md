---
title: Status
tldr_what: "The page of figures that are measured, not remembered: nodes, pods, databases, backups, policies, drills and single points, each read off the running platform by a script, with the method printed beside it."
tldr_why: "A guard fails the site's build when these numbers are more than three weeks old, and a figure no probe can read says not measured yet, never zero and never an old number."
tldr_use: "A model for a status page that cannot drift from the system: generated figures, the method beside each one, and evidence that says what it does not prove."
description: Every figure measured by a command, with the command beside it. A dated snapshot of the platform, not a feed.
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** the one page where the figures come from a script, with the method beside each. It is a snapshot, not a feed, and it says nothing about uptime: the cluster dates from 2026-11-10."
  - "**Restore drills pass, on small databases:** a weekly job restores the databases of Warn, Loc8 and the login service. Talk's joined on 2026-12-28 and passed its first run, started by hand. A restore by hand on 2026-11-24 passed only in part. No restore from the third copy, outside the house since 2026-11-17, and none after a total loss has been tried."
  - "**Failure drills:** 15 of 17 software drills passed (2026-11-16 and 17). Of 7 power-offs up to 2026-12-03, 2 passed, 4 passed in part and 1 failed. No acknowledged write was lost ([Progress](progress.html#drills))."
  - "**Single points of failure:** 30 rows, 15 accepted, 1 fixed and 14 open. The fixed one is cluster DNS, by a power-off on 2026-11-25."
  - "**Known gaps:** a new pod is open for 1 to 3 seconds before its network rules apply (probe failed 2026-11-10), and alerts reach a chat channel but wake nobody."
---

# Status

{% include tldr.html %}

{% include in-short.html %}

{% assign s = site.data.stats %}
{% assign gen = s.generated_at | date: "%s" %}
{% assign built = site.time | date: "%s" %}
{% assign age_s = built | minus: gen %}
{% assign age_d = age_s | divided_by: 86400.0 | round: 1 %}

**Measured at {{ s.generated_at | date: "%Y-%m-%d %H:%M" }} UTC.** When this page was last built, those figures were
{% if age_s < 3600 %}under an hour{% elsif age_d < 1 %}under a day{% else %}{{ age_d }} days{% endif %} old.
Every number below was read by a command, at that moment, by a script that is
[in this repository](https://github.com/schultzzznet/schultzzznet/blob/main/scripts/gather-stats.py).
The generator reads the cluster read-only, and the main branch of the private platform repository for the
repository counts. The last column says what was counted.

The cluster was built on 2026-11-10 and 11, after [V1.0](history.html) was torn down. A count of things that exist does not
say that they work. A figure that cannot be measured yet says **not measured yet**, never zero.

## The outside referee

Since 2026-11-16 a dead-man's switch outside the house watches the alert heartbeat. In its one test, silence was noticed in
about ten minutes and reported to the owner. It watches the alert path, not the apps. The apps are reached through an
edge that lets in the owner's own devices only. This page shows no uptime figure for them and makes no availability claim.

### Notes on the badge wall {#notes-on-the-badge-wall}

*V1.0 (retired 2026-11-10) had outside badges here. The badges are gone; the lessons hold for any monitor.
V1.0's figures are on [History](history.html#what-the-page-said-and-what-it-measured-as-of-2026-10-27).*

- **The heartbeat badge read `late` while the alerts worked.** The check expected a ping every five minutes, and the sender
  sent one every five minutes, so a ping one second late was late. A false alarm gets muted, and then you are blind.
- **There was no 90-, 180- or 365-day uptime figure, on purpose.** On 2026-10-09 the monitor read 98.97, 99.485 and 99.746
  percent. Each works out to the same 1,335 minutes of downtime: the monitor had less history than the window, so only
  the denominator grew.
- **The 30-day shortfall was a planned shutdown,** from 2026-10-14 to 2026-10-18. A monitor cannot be told that a shutdown is
  planned ([the account](history.html#the-estate-was-shut-down-on-purpose-for-four-days)).

## The platform, group by group

{% assign order = "cluster,storage,reconciler,admission,databases,evidence,observability,ci,repo,hardware,site" | split: "," %}
{% assign titles = "The cluster,Storage,The reconciler,Admission and policy,Databases,Evidence records,Observability,CI,The platform repository,Hardware repositories,This site" | split: "," %}
{% for g in order %}
{% assign rows = s[g] %}
{% assign methods = site.data.stats_methods[g] %}

## {{ titles[forloop.index0] }}

{% case g %}
{% when "cluster" %}
What Kubernetes reports about itself: three control-plane servers and three laptop agents. These are counts of objects, so a
suspended CronJob is still a CronJob, and a finished pod is still a pod. Failure drills kill pods on purpose, which adds
restarts.
{% when "storage" %}
One storage class, node-local: a volume lives on one machine, and losing the machine loses the volume. Durability comes from
database replicas and backups. Replicated storage was dropped by decision on 2026-11-26; it comes back only if an app needs it.
{% when "reconciler" %}
Flux applies the repository to the cluster. It checks the signature of what it pulls since 2026-12-13, but the generator does
not read that check, so the row says **not measured yet**. It still follows a moving tag: it applies whatever signed artifact the
tag points at. Ready means that the last apply succeeded, not that the workload is correct.
{% when "admission" %}
The policies decide what may be created; Deny means refused, not only reported. The default-deny count is **structural**: it
counts namespaces that have the policy, not whether traffic is blocked. {{ s.admission.tenants_default_deny }} of
{{ s.admission.tenant_namespaces }} have it; the one without may run no pods at all. The probe that tested the effect
({{ s.evidence.default_deny_probe_home_date }}) has the result **{{ s.evidence.default_deny_probe_home_result }}**: a new pod was open for
about 1 to 3 seconds (1, 2 and 2 open probes in three timed runs). After about 30 seconds the traffic was blocked. That gap is open. Ingress from outside and DNS egress
limits were not tested.
{% when "databases" %}
{{ s.databases.clusters }} PostgreSQL clusters: Warn's, Loc8's, Talk's and the login service's, each with three instances on three
machines. Synchronous commit is **configured, not read back**: no query asks a primary what is true right now. A completed backup
is not a tested restore; the evidence below is. Failed backups stay in the count until they are cleaned away.

Failover was drilled on Warn's and the login service's databases, not on Loc8's or Talk's. No acknowledged write was lost.
Two misses are **open**: about 35 s against a 30 s target when both backup-plugin pods die with the primary (2026-11-17), and about
74 s when the primary's machine is switched off (2026-12-03). All timings: [Reliability](reliability.html#the-scenarios-and-how-each-piece-fared).
{% when "evidence" %}
A record shows one test on one day, not that the system keeps passing.

- **Restore.** Latest drill on record: {{ s.evidence.restore_drill_home_last }}, **{{ s.evidence.restore_drill_home_result }}**. Since 2026-12-09 a
  weekly job restores databases into a scratch cluster and compares them with the live ones. The first, by hand: Warn's in
  about 60 seconds (2026-11-10), the login service's in 81 seconds, 13 MB (2026-11-15). Not shown: real size,
  point-in-time recovery, an app running on the restored database, a total loss, the third copy, outside the house since 2026-11-17.
- **Host layer.** Rehearsed {{ s.evidence.host_rehearsal_date }}, **{{ s.evidence.host_rehearsal_result }}**: three virtual machines to a
  cluster in 4 minutes 11 seconds, after failed runs that exposed four defects. Not shown: real machines, or a node failure.
- **Failure drills.** Counts and results are on [Progress](progress.html#drills). On 2026-11-19 a power-off stalled cluster DNS for
  about 51 seconds. DNS then went on every node, and the power-off of 2026-11-25 proved it. That is the one row marked fixed:
  a row moves only when a machine is switched off and the app goes on.
{% when "observability" %}
Alerts reach a chat channel since 2026-11-16. Nothing rings, waits for an answer or escalates, so alerts reaching a person stay
**not measured yet**. In the first power-off drill the node-loss alerts came about six and a half minutes after the machine went
dark. There is no SBOM tracker. The generator fails if a pager or a tracker appears, so these rows cannot go stale unnoticed.
{% when "ci" %}
Read from the workflow files, not from run history: what the files declare, not where jobs ran. Where they run is on
[The delivery chain](platform.html#where-ci-runs).
{% when "repo" %}
Counted on the main branch of the private platform repository, started on 2026-11-05. The test figures count definitions in the
source, **not a pass rate**. Records are run records, failed ones included.
{% when "hardware" %}
The sibling repositories, by role: commits and test functions, counted and not run. The rover platform's C assertions have
their own row, because one test function holds several.
{% when "site" %}
This repository. The commit count is taken before the commit that carries the file. The leak guard also fails on a figure that
is stale or out of step, so a failure in its row does not by itself mean a leak.
{% endcase %}

<table>
  <thead>
    <tr><th>Figure</th><th>Value</th><th>How it is measured</th></tr>
  </thead>
  <tbody>
{%- for row in rows %}
{%- assign key = row[0] %}
{%- assign m = methods[key] %}
{%- if row[1] == "nm" %}
    <tr><td>{{ m.label | escape }}</td><td><strong>not measured yet</strong></td><td>{{ m.how | escape }}</td></tr>
{%- else %}
    <tr><td>{{ m.label | escape }}</td><td><strong>{{ row[1] | escape }}</strong>{{ m.unit | escape }}</td><td>{{ m.how | escape }}</td></tr>
{%- endif %}
{%- endfor %}
  </tbody>
</table>
{% endfor %}

## What this page is not

- **Not a list of workloads.** That is [Applications of the platform](applications.html).
- **Not a feed.** `make stats` measures, read-only, and the file is committed like any other change. The guard keeps the date
  recent; it cannot keep the figures current.
- **Not a verdict.** A count of alert rules does not say that they would fire.
- **Not complete, on purpose.** It shows aggregates only and names no machine, address, namespace or secret. Vulnerability counts
  and anything else behind a login are left out, because the generator does not hold those logins. If one measurement fails,
  it writes nothing.
