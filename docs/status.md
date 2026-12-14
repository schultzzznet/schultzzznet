---
title: Status
tldr_what: "The page of figures that are regenerated, not remembered: nodes, pods, databases, backups, policies, drills and single points, each read off the running platform by a script, with the command and what it counts printed beside it."
tldr_why: "A guard fails the site's build when these numbers are more than three weeks old, and a figure no probe can read says not measured yet, never zero and never an old number. Few status pages say how each number was counted."
tldr_use: "A model for a status page that cannot drift from the system: generated figures, the method beside each one, and evidence that says what it does not prove."
description: Every figure measured by a command, with the command beside it. A dated snapshot of the new platform, not a feed.
reread: 2026-11-26
body_read: 2026-11-20
summary:
  - "**What it is:** the one page where figures are regenerated, not remembered. Each is read off the running platform by a script, with the command and what was counted printed beside it. Regenerated 2026-11-26."
  - "**The cluster was built on 2026-11-10 and 2026-11-11,** so nothing here is an uptime claim (the platform's [history](history.html) goes back to 2025-12-21). It is a snapshot, not a feed: a guard fails the build when the numbers are more than three weeks old."
  - "**Evidence, with what it does not prove:** restore drills passed on 2026-11-10 and 2026-11-15, and one on 2026-11-24 was partial; the default-deny probe of 2026-11-10 failed (a new pod open for 1 to 3 s). 17 software failure drills (2026-11-16 and 17): 15 passed, none lost an acknowledged write. Power-off drills: 2026-11-19, 1 passed and 1 failed on cluster DNS; 2026-11-25, after the fix, 1 passed and 2 in part."
  - "**Single points of failure, read 2026-11-26:** 30 rows, 15 accepted, 1 fixed and 14 open; the fixed one is cluster DNS, by a power-off on 2026-11-25. Nothing is proven fixed until a machine is powered off and the app goes on, and from 2026-11-20 each scenario is first rehearsed in a simulated cluster shaped like home (three rehearsals ran there on 2026-11-20)."
  - "**Monitoring is running and read; alerts reach a chat channel, nothing pages a person.** One outside referee watches the alert heartbeat since 2026-11-16. Figures that no probe can read yet say not measured yet, never zero and never an old number."
---

# Live status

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
repository counts. None of it was typed in. The last column says what was counted, and where the label is
wider than the count, it says so.

**The cluster is new.** V1.0 was torn down on 2026-11-10 and this one was
brought up on 2026-11-10 and 2026-11-11. The platform is older: V1.0 ran from 2025-12-21, and its frozen
[history](history.html) is measured month by month. Nothing on this page is an uptime claim, and a count of things that
exist is not a claim that they have worked for any length of time. Where a figure cannot be measured yet, the
page says **not measured yet**. It does not show zero, and it never carries a number over from V1.0.

The other pages hold snapshots written by hand on a given day, and they drift: a hand-kept number is right
once. This page exists so that there is one place where the figures are regenerated rather than remembered,
and so that the staleness of those figures is itself a number you can read.

## One outside referee, no public one (2026-11-20)

On V1.0, outside monitors graded the public endpoint and the scheduled jobs, and their
badges sat on this page. Those monitors were paused on 2026-11-10 when the platform was torn down (proven on 2026-11-10 by the
teardown record). Since 2026-11-16 an off-site dead-man's switch watches the new platform's alert heartbeat again: in its
test a planted silence was noticed in about ten minutes and reported to the owner from outside the house (proven
2026-11-16, once). It is not shown here as a badge, and it watches the alert path, not the apps. There is no public
entrance to the new platform yet and no outside probe of one, so the old badges are gone from this page rather than left
showing a false failure. A probe of the entrance is planned together with a public entrance; until then the page makes
no availability claim of any kind.

## V1.0 (retired 2026-11-10), measured 2026-10-27 (history only)

These are the headline figures the page showed on 2026-10-27 for a platform that no longer exists. They are
history, not a baseline for the new platform, and none of them is measured today.

- Replicated storage was in use for the cluster's volumes.
- 227 alert rules and 31 dashboards were configured.
- 13 PostgreSQL clusters were running.
- 124 scrape targets were monitored.
- 6 of 7 first-party images were signature-verified.
- The public endpoint's 7-day uptime read 99.95 percent.

### Notes on the badge wall {#notes-on-the-badge-wall}

*V1.0 (retired 2026-11-10). The measurement lessons stay because they were learned the hard way and
still apply to any monitor; the badges themselves are gone.*

- **The heartbeat badge read `late` once while the alert pipeline was provably healthy.** My first explanation
  (some other check was overdue) was wrong. The check's expected period equalled the sender's interval, five
  minutes against five minutes, with no headroom, so a ping a second late was late by construction. The
  ruler was the same length as the thing measured. A false positive gets the alarm muted, which manufactures
  the blindness of a false negative more slowly, and a single monitor gives you no way to find out.
- **There was deliberately no 90-, 180- or 365-day uptime figure.** On 2026-10-09 the monitor read 98.97
  percent for 90 days, 99.485 for 180 and 99.746 for 365. Multiply each back out and every window held the same
  1,335 minutes of downtime: the monitor had less history than the window, so the numerator was fixed and only
  the denominator grew. The 7- and 30-day figures moved independently, so those were measurements; the longer
  ones were arithmetic wearing a measurement's clothes.
- **The 30-day shortfall was a planned shutdown.** The whole estate was shut down on purpose from 2026-10-14
  to 2026-10-18, about 15 percent of thirty days. Both the off-site probe and the heartbeat counted it as
  downtime, because neither can be told that a shutdown is planned (see
  [the reliability page](reliability.html#the-estate-was-shut-down-on-purpose-for-four-days)).
- **The uptime numbers were never the goal.** The platform is a learning one operated to production standards,
  not a product carrying an availability commitment.

## The new platform, group by group

Each group below states what its figures are, and what they do not show. Anything about the new platform is
dated 2026-11-20 unless it says otherwise.

{% assign order = "cluster,storage,reconciler,admission,databases,evidence,observability,ci,repo,hardware,site" | split: "," %}
{% assign titles = "The cluster,Storage,The reconciler,Admission and policy,Databases,Evidence records,Observability,CI,The platform repository,Hardware repositories,This site" | split: "," %}
{% for g in order %}
{% assign rows = s[g] %}
{% assign methods = site.data.stats_methods[g] %}

## {{ titles[forloop.index0] }}

{% case g %}
{% when "cluster" %}
What Kubernetes reports about itself, three control-plane servers and three laptop agents. These are counts of
API objects, so a CronJob that is suspended is still a CronJob, and a pod that finished is still a pod.
All nodes Ready, the pods Running and the namespaces as counted below, at the generation time above. The age row is
the age of the cluster, so no restart or age figure here is a stability claim, and the failure drills since 2026-11-16
kill pods and drain nodes on purpose, which adds restarts.
{% when "storage" %}
There is one storage class, node-local, and it is the default. A volume lives on one machine, so there is **no
replication at the storage layer**: losing that machine loses that volume's data, and durability comes from
database replicas and backups instead. Replicated block storage is open: it is not built; it is wanted back later, with a decision record first and no date. The node drains of 2026-11-17 showed the cost: a database runs two of three instances while the node holding the third is out. Claims bound
is a count of claims that found a volume, not a statement about their health.
{% when "reconciler" %}
The GitOps reconciler applies the repository to the cluster. At the generation time above, {{ s.reconciler.kustomizations_ready }} of {{ s.reconciler.kustomizations }} Kustomizations
were Ready (measured), and {{ s.reconciler.helm_releases_ready }} of {{ s.reconciler.helm_releases }} Helm releases, the charts it installs and
upgrades from git (the operators, the admission engine and the ingress, since 2026-11-30 and 2026-12-01). Two limits. The artifact the reconciler reads is signed by digest since 2026-12-08, and the
reconciler checks that signature before it applies anything since 2026-12-13. It is still read through a moving tag, so what is applied is
whatever signed artifact the tag points at when the reconciler looks. The generator does not read the check's state yet, so the artifact-signed row reads
**not measured yet**. A Ready Kustomization means the last apply succeeded; it does not mean the workload is
correct.
{% when "admission" %}
The admission policies decide what may be created; the rows below count how many are Ready and how many refuse
(Deny mode), read at the generation time above. Admission runs three replicas since 2026-11-25 (two before): killing one of two passed on 2026-11-16, and
in the second power-off drill a pod was admitted through the one replica left, which is not counted as proof because
that drill failed on cluster DNS. The default-deny network count is **structural**: it counts tenant namespaces that have a policy
object, not whether traffic is actually blocked. Beside it sits the one record that tested it. The probe of
{{ s.evidence.default_deny_probe_home_date }} has the result **{{ s.evidence.default_deny_probe_home_result }}**
(proven 2026-11-10): steady-state traffic was blocked after about 30 seconds, but a newly started pod was open for about
1 to 3 seconds (1, 2 and 2 open probes in three timed runs). Ingress denial from outside and DNS egress limits
were not tested. That gap is an open item. Whether first-party images are signature-verified is
**not measured yet**.
{% when "databases" %}
PostgreSQL under an operator, and the page separates what is configured from what is observed. Synchronous
commit is **configured, not read back**: the row counts clusters whose specification asks for it, and the
platform does not yet ask each primary what is true right now. The backup rows count backup objects that still
exist; the operator's plugin method leaves the cluster-level status empty, so the status field cannot be used
to count them. There are two database clusters (the reference app's and the login service's), each of three
instances spread over three nodes. A completed backup is not a tested restore: see the evidence records.
**Failovers were drilled** on 2026-11-16 and 17 under a write probe, and no acknowledged write was lost: a standby
kill 5.3 s; the app database's primary kill first missed its 30 s target at 48.6 s, which found the connection pooler
holding on to a failed login, and after the fix passed at 27.9 s (a thin margin); the login database's switchover 11.4 s
and primary kill 21.5 s; with the database operator killed too, 27.6 s; with both backup-plugin pods killed too, about
35 s, a miss that is **open**. Node drains with the primary or a standby on the node passed. None of this is a
power-off, and only a power-off can show a database row as fixed.
{% when "evidence" %}
The latest records of tests run on the platform, each with its date and result, and what it does **not**
prove. Latest restore drill, {{ s.evidence.restore_drill_home_last }}, result
**{{ s.evidence.restore_drill_home_result }}**: the login service's database came back into a scratch cluster from
the object store in 81 seconds after a 12-second backup, about 13 megabytes. An earlier drill on 2026-11-10 brought the
reference app's database back the same way in about 60 seconds, on a few megabytes. Not shown: size and time at real
size, point-in-time recovery, loss of the object store host's disk, an application running against the restored
database, a total-loss restore, an off-site copy. Host-layer rehearsal, {{ s.evidence.host_rehearsal_date }}, result
**{{ s.evidence.host_rehearsal_result }}**: from creating three virtual machines to the end of a second run that changed nothing took
4 minutes 11 seconds, after earlier failed runs that exposed four defects. Not shown: a second distribution, x86 hardware, quorum or node failure, failover of the
virtual address. The default-deny probe is described under admission and is a **fail**.
**Failure drills (not in the generated rows).** 17 software failure drills on 2026-11-16 and 17 (pod, primary and
standby kills, the pooler, the ingress, cluster DNS, admission, node drains): 15 passed, 2 missed, one of the two since
fixed and re-run. Power-off drills on 2026-11-19: 2 of 7 run, the first (a plain worker) passed, the second failed
because cluster DNS stalled for about 51 seconds while a dead node's DNS replica was still listed; the series starts
again from the first drill after the fix (cluster DNS on every node, live in all five steps on 2026-11-20; after the first step the probe saw no failed lookup,
and the two failed lookups of the first soak are still not explained). From 2026-11-20 each scenario is first rehearsed
in a simulated cluster shaped like home; three rehearsals ran there on 2026-11-20 and two passed. The single-points rows below count the register: a row
moves to fixed only on a passing power-off. The series started again on 2026-11-25: the first drill passed, the second passed in part on two runs, and the owner moved cluster DNS to fixed on the morning run of the second, so 1 fixed is the honest figure. A record shows one test on one day; it
does not show the system keeps passing.
{% when "observability" %}
**Monitoring is running and read on the new platform.** The monitoring tenant was merged into the private repository on 2026-11-11; its first live run failed on a missing namespace in the node exporter manifests, and a one-line fix landed the same day. The metrics store runs two replicas since 2026-11-19, so the history row is the shorter of the two. Alerts reach a chat channel since 2026-11-16 (a planted critical alert was delivered in its test); in the first power-off drill the node-loss alerts arrived about six and a half minutes after the machine went dark. Nothing rings through silent mode, waits for an acknowledgement or escalates, so alerts reaching a person stay **not measured yet**. The rows below that read
**not measured yet** (alerts reaching a person, SBOM projects) have nothing to count, and a zero would claim there are none rather
than that nothing is running. When the thing exists, the generator is built to fail until each row is given a real
method, so a stale "not measured yet" cannot sit beside a live system unnoticed.
{% when "ci" %}
Parsed from the workflow files of the private platform repository's main branch, not read from run history.
These rows count what the files declare, not where jobs ran: jobs that name a self-hosted runner, jobs fixed to a
GitHub-hosted image, and jobs whose runner is chosen at run time. No claim is made about where most jobs ran.
{% when "repo" %}
Counted from the committed main branch of the private platform repository, so unsaved work cannot move a
number. The repository was started on 2026-11-05, so its commit rates are short-window figures. The test figures are
static counts of test definitions in the source, **not a pass rate**: nothing is built or run to produce them.
Record counts show how many written records pass the repository's own format check, not how many tests passed.
{% when "hardware" %}
The sibling repositories, named here by role. Commits and static counts of test functions only;
nothing is built or run to produce them. The C assertions of the rover platform are a separate
row, because one test function holds several of them.
{% when "site" %}
This repository. The commit count is taken before the commit that carries the file.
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

**It does not say which workloads the platform carries.** That is [Applications of the platform](applications.html), with a dated status word on each.

**It is a snapshot, not a feed.** `make stats` runs the generator against the cluster, read-only,
and the file it writes is committed like any other change. Between runs the numbers stand still
while the estate does not. A guard fails the build when the file is more than three weeks
old, which keeps the timestamp current; it cannot keep the figures current, only visible
when they are not.

**It is aggregates only, and the platform is private.** Counts, percentages and
dates. No machine, address, namespace, workload or secret is named, and the generator runs
its own output through the same leak guard as every page on this site before it will write
the file, and refuses to write at all if a measurement fails. A partial page would be worse
than a stale one.

**Measured is not the same as good.** Each figure says what was counted, and that is all it
says. A count of alert rules is not a measure of whether they would fire; a count of tests
is not a pass rate; a green health word is a reading, not a verdict.

**Some things are missing on purpose.** Vulnerability counts by severity, the code-quality
gate, the number of identity realms and anything else behind credentials are not shown: the generator
does not hold those credentials, nothing here guesses at them, and nothing is published for them.
Figures that nothing measures yet read **not measured yet**. If a figure you
expected is absent, that is the reason.
