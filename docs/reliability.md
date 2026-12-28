---
title: "High availability: what has it, what does not, and how we know"
tldr_what: "What survives losing a machine, and what does not, measured by killing pods, draining nodes, powering machines off and restoring backups. It covers the shared path and the three phone apps: Warn, Loc8 and Talk."
tldr_why: "Highly available on paper failed in practice: two DNS replicas stalled lookups for 51 s under a real power-off. After the fix the same kind of power-off slowed no lookup. A lost database primary still stops writes for about 74 s against a 30 s target, but no acknowledged write was lost."
tldr_use: "Failure scenarios and timings to hold against your own cluster, a register of single points where only a power-off can mark a row fixed, and findings about controls that looked correct and were not."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**Where it stands (2026-12-28):** 17 live software drills: 15 passed, 2 failed. 7 live power-off drills: 2 passed, 4 in part, 1 failed. None since 2026-12-03. No acknowledged write was lost in any of them. Nothing here is an uptime claim."
  - "**Single points:** 30 rows, 15 accepted, 1 fixed and 14 open. The fixed one is cluster DNS, by a power-off on 2026-11-25. A point on an app's own path is never accepted, and only a power-off makes a row fixed."
  - "**The biggest finding:** two DNS replicas looked highly available and stalled lookups for 51 s when a machine lost power (2026-11-19). The fix, DNS on every node, is live since 2026-11-20 and proven by the power-off of 2026-11-25."
  - "**The biggest gap:** when the machine of a database primary dies, writes stop for about 74 s against a 30 s target (2026-12-03). None of 4,612 acknowledged writes was lost."
  - "**Backups:** a weekly job restores the databases of Warn, Loc8 and the login service and compares each with the live one. Talk's joined on 2026-12-28 and passed its first run, started by hand. There is a third copy outside the house since 2026-11-17, from which no restore has been tried."
---
{% assign ev = site.data.stats.evidence %}
{% assign ob = site.data.stats.observability %}

# Single-fault tolerance, measured rather than assumed

{% include tldr.html %}

{% include in-short.html %}

"Highly available" is the easiest claim in infrastructure to make and the hardest to keep true. This page says what survives
losing one machine, what does not, and what happened when we tried. The cluster is six retired laptops, three of them control-plane
servers, and it has run since 2026-11-10: too young to say anything about uptime. V1.0's record is on
[History](history.html#v10-reliability-what-the-old-platform-measured).

Status words: **proven** (seen working on a live run, with a date), **built** (in place, nothing has been switched off to
see), **planned**, **open**.

---

## The request path, hop by hop

From a phone to a write. Warn, Loc8 and Talk are built the same way; each has its own database. Only their owner uses them. The targets are proposals.

| Hop | How many | What takes over | Target | Status |
|---|---|---|---|---|
| Name in the house | 1 | nothing | none | accepted |
| Entrance from outside (since 2026-12-17) | 1 | nothing | none | accepted |
| Ingress address | 1 holder of 3 servers | another server | 30 s | built |
| Ingress | 2; both may land on one machine | the other | 30 s | pod kill proven |
| App: Warn, Loc8, Talk | 2 to 4 each, never two on one machine | the other pods | no failed request beyond those in flight | pod kill proven for all three |
| Login service | 2, on two machines | the other; a login in progress is lost with its pod | 30 s | pod kill proven |
| Connection pooler | 2 per app database, on two machines; the login service connects directly | the other pod | writes back within 10 s | pod kill proven; power-off missed the target |
| App databases and login database | 3 instances each, on three machines | a standby | 30 s, no committed write lost | Warn's: no write lost, target missed at a power-off. Login's: pod kill proven. Loc8's and Talk's: built |
| Database operator, backup plugin | 2 each | the other | 30 s | operator proven by pod kill; plugin missed |
| Backup store | 1, copied hourly to a NAS in the house, and from there to a copy outside it | nothing | at most 5 minutes of data lost | accepted |

A write counts only when a second instance has it too. Since 2026-12-03 for Warn, 2026-12-09 for the login service, and from the
first day for Loc8 and Talk, a standby is promoted only when no acknowledged write can be missing from it.

Under the path: three servers hold the cluster's state, DNS runs on every node, and admission has three replicas (since
2026-11-25) and refuses new pods when it is down. Disks belong to one machine by design, so a database survives a machine only
through its three instances. Metrics have 2 copies and alert routing 3, with {{ ob.scrape_targets }} scrape targets and
{{ ob.alert_rules }} alert rules on {{ site.data.stats.generated_at | date: "%Y-%m-%d" }}. Alerts reach a chat channel;
nothing pages a person. Two gaps are known and open: a scheduled CI job that fails does not reach the chat channel yet, and an all-clear message can be missed. Both are on the work list.

---

## The scenarios and how each piece fared

A probe times requests, sign-ins, lookups and writes while something is killed, drained or switched off. A missed time target
is not a pass. From 2026-11-20, each live power-off is rehearsed first on a simulated cluster shaped like home.

| Drills | Where | When | Run | Passed |
|---|---|---|---|---|
{% for x in site.data.progress.drills %}| {{ x.kind }} | {% if x.where == 'live' %}home site{% else %}simulated{% endif %} | {{ x.dates }} | {{ x.run }} | {{ x.passed }} |
{% endfor %}

### Killed or drained, live

| Piece | Result |
|---|---|
| A plain worker, drained | pass: 610 of 610 and 608 of 608 requests (2026-11-17) |
| Warn's pods | pass: 578 of 578 requests (2026-11-16) |
| Loc8's pods, ten live streams | pass: none of 132 acknowledged messages lost, slowest stream back after 2.1 s (2026-12-15) |
| Talk's pods, ten live streams | pass: none of 109 lost, slowest back after 2.1 s (2026-12-22) |
| Ingress | pass: 567 of 567 (2026-11-16) |
| Connection pooler | pass: 185 of 185 writes, gap 0.41 s (2026-11-16) |
| Warn's database, standby | pass: 5.3 s (2026-11-16); its machine drained, 5.4 s (2026-11-17) |
| Warn's database, primary | **fail**, 48.6 s (2026-11-16); after a fix pass, 27.9 s; its machine drained, pass, 11.6 s (2026-11-17) |
| Login database | pass: switchover 11.4 s (2026-11-16), primary killed 21.5 s (2026-11-17) |
| Login service | pass: 378 of 378 (2026-11-16); a login begun on one copy and finished on the other not shown |
| Database operator, both pods with the primary | pass: 27.6 s (2026-11-17) |
| Backup plugin | both pods with the primary, **fail**: 35.2 s and 34.9 s against 30 s; one pod, pass: 26.0 s (2026-11-17) |
| Cluster DNS | pass: 280 of 280 lookups, one waited 5.03 s (2026-11-16) |
| Admission | pass: 47 of 47 (2026-11-16) |

The two go-live checks of Loc8 and Talk are not in the count of 17. Also tried, off the live site: a drained server on a
throwaway cluster (30 of 30 API probes answered, 2026-11-11) and the log agent with the log store away (0 lines lost, 2026-11-19).

### Powered off, live

| When | What the machine held | Result |
|---|---|---|
| 2026-11-19 | nothing on an app's path | **pass**: no failed request, lookup or write; whole 2.6 min after power-on |
| 2026-11-19 | a DNS replica and a database standby | **fail**: lookups stalled 51.1 s, 2 of the probe's writes failed |
| 2026-11-25 | nothing on an app's path | **pass**: nothing failed; alerts in chat after about 6 min; whole about 40 s after power-on |
| 2026-11-25 | an admission replica and a standby | **in part**: no lookup on another node failed or took over 1 s, no write lost. New pods were refused for 32 s, and a false critical alert ended the session |
| 2026-11-25 | a standby | **in part**: nothing failed; one lookup of an outside name took over 1 s |
| 2026-12-01 | a standby and one pod of each pooler | **in part**: new database connections failed on and off for 50 to 63 s; longest write gap 18.7 s against 10 s |
| 2026-12-03 | Warn's database primary | **in part**: failed over by itself, none of 4,612 acknowledged writes lost, writes stopped for 74.4 s against 30 s |

**Not tried at all:** a control-plane server, the holder of the ingress address, an ingress pod, or the login, Loc8 or Talk primary powered off; two
machines at once; a power cut of the whole site and the cold start after it; a network cut between machines; a full disk.

### Restores

| When | What | Result |
|---|---|---|
| 2026-11-08 | V1.0, three databases from the network storage copy | pass: 134 s, 179 s, 968 s |
| 2026-11-10 | Warn's database, from the store alone | pass: about 60 s |
| 2026-11-15 | The login database | pass: backup 12 s, restore 81 s |
| 2026-11-24 | Warn's, by hand, from the store and from the NAS copy | in part: the newest backup restored in full from both; an older one stopped silently at a log file the store listed and could not serve, since put back |
| 2026-12-09 and 12-16 | Warn's and the login database, by the weekly job | pass both weeks, equal to the live database |
| 2026-12-15 | Loc8's first backup, by hand | pass: 62 s |
| 2026-12-16 | Loc8's, first run of its weekly job, started by hand | pass: 354 s, equal to the live database |
| 2026-12-22 | Talk's first backup, by hand | pass: 76 s, almost no data in it |
| 2026-12-28 | Talk's, first run of its weekly job, started by hand | pass: 360 s, equal to the live database, almost no data in it |

**The weekly restore drill** takes the newest nightly backup, restores it into a scratch cluster, compares it with the live
database, checks it for corruption and deletes it. It covers Warn, Loc8, the login service and, since 2026-12-28, Talk. These are
megabytes, not a full-size restore. The count of 4 above leaves out V1.0's restores, the one of 2026-11-24, which ran off the
cluster, and the first ones of Loc8 and Talk, by hand.

**Three copies.** Two are in the house: the store, and a NAS that pulls from it every hour with a read-only key. Since 2026-12-28 the NAS keeps 7 days of
Loc8's and Talk's backups; Warn's and the login service's it keeps for good. There is a third copy outside the house since 2026-11-17, from which no restore has been tried
([who could read it, and how long it keeps](compliance.html#deleting-by-age)). **Open:** a restore from that copy, a restore to a chosen moment, and a restore after a total loss.

---

## What the scenarios found

| Found | Flaw | Status |
|---|---|---|
| 2026-11-10, restore | Four faults of our own: a store name that only the house network knew, a full quota, default-deny blocking the recovery job, and hand patches that Flux put back | fixed; only a change in git held |
| 2026-11-16, primary killed | The pooler remembered the failed login to the old primary for 15 s | fixed: retry after 2 s; 48.6 s down to 27.9 s, a thin margin. About 16 s of it is the wait for the old primary's lease, by design |
| 2026-11-17, plugin killed | With both backup plugin pods down, a failover starts after about 13.5 s instead of 3 s | open |
| 2026-11-17, sign-in probe | It does not need the database, so it stayed good through a login database outage of about 20 s | open |
| 2026-11-19, power-off | A dead machine's DNS pod stays in the service for about a minute, and retries go to the same dead pod. A killed pod is dropped at once, so the software drill had passed ([lesson 15](lessons.html#15-highly-available-on-paper-is-not-highly-available)) | **fixed**: DNS on every node, each node using its own, live 2026-11-20, proven 2026-11-25 |
| 2026-11-19, simulation | A rollout of the new DNS stalled after a silent node outage in 10 of 20 runs | worked around: one node at a time |
| 2026-11-19, simulation | A rollout of the DNS on every node stalled after a silent node outage in 10 of 20 runs | worked around: one node at a time; not reported upstream yet |
| 2026-11-19, rehearsal | A DNS server restarted 8 s after another gave one failed lookup of 10 s | fixed before the live change |
| 2026-11-20, simulation | The same minute hits the ingress and the pooler: with a pod of each on the dead node, about half the requests and a third of the writes failed for 46 s, and a few more for up to 92 s | open; seen live for the pooler on 2026-12-01 |
| 2026-11-25, power-off | A fault in the database operator raised a false critical alert | fixed by an update the same day; the evening run did not show it |
| 2026-12-03, primary's machine off | 46 s pass before the cluster marks the machine as gone, and about 26 s for the promotion | open: a faster failover is next |

**The DNS change-over** took five steps, all on 2026-11-20, and the old DNS stayed gone across four server restarts. In the first step's soak 2 of about
7,600 lookups failed, cause unknown. We read that only after merging the next step
([lesson 16](lessons.html#16-read-the-referee-before-you-merge-the-next-step)).

**Default-deny, 2026-11-10: fail, not retried.** A new pod is outside the network rules for its first one to three seconds.

---

## Single points of failure

{{ ev.single_points_accepted | plus: ev.single_points_fixed | plus: ev.single_points_open }} rows on {{ site.data.stats.generated_at | date: "%Y-%m-%d" }}: {{ ev.single_points_accepted }} accepted, {{ ev.single_points_fixed }} fixed, {{ ev.single_points_open }} open.

| Open | Which |
|---|---|
| On an app's path ({{ ev.single_points_open_app }}) | Warn's pods, its database, its login, the login database, the database operator, the backup plugin, its scaling |
| Shared ({{ ev.single_points_open_shared }}) | the control plane, the ingress address, the ingress, admission |
| Supporting ({{ ev.single_points_open_supporting }}) | delivery, the copies of the keys, the stored logs and traces |

**Accepted by the owner** until the first [launch gate](saas.html) for a business app: the public entrance and the entry node, mains
power, the internet line, the core switch, the home router and the house name service. The image registry is accepted until a mirror serves the
cluster. Accepted as supporting points: monitoring, the backup store, the signing key, the settings of the house network, two
rehearsal stores and the owner.

**The rule:** a point on an app's own path is never accepted, only fixed or open. A row becomes fixed only when the machine that
held it was powered off and the app went on.

**What comes next:** the second power-off drill again, a faster failover, then the login database and the server with the ingress
address. Every power-off needs the owner at the machines. The order is on [Progress](progress.html).

---

## Read next

- **[DevSecOps, end to end](devsecops.html)**: the gates from commit to running pod.
- **[How the platform builds and ships things](platform.html)**: the delivery chain and every machine.
- **[Testing and quality gates](quality.html)**: what stops a merge, and how we grade ourselves.
- **[Live status](status.html)**: the figures that move, measured again.

---

<sub>Written for publication. Machines, addresses, hostnames and credential locations are
absent by construction and enforced by a guard that fails the build.</sub>
