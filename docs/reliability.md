---
title: High availability — what has it, what does not, and how we know
tldr_what: "The platform's failure tolerance, measured: which pieces survive losing a machine, which do not, and what happened when they were tested by killing pods and powering machines off. V2.0 is on this page; the first version's record moved to History on 2026-12-14."
tldr_why: "Highly available on paper failed in practice: two DNS replicas stalled lookups for 51 s under a real power-off. A connection pooler that cached a failed login slowed a database failover to 48.6 s, then 27.9 s after the fix. The first version lost synchronous commit for 23 days unnoticed."
tldr_use: "Failure scenarios and timings to hold against your own cluster, a single-points register where only a power-off can mark a row fixed, and a set of stories about controls that looked correct and were not."
reread: 2026-12-14
body_read: 2026-11-20
summary:
  - "**Where it stands, 2026-11-26:** the request path has a written design, hop by hop, and 17 live software drills ran against its pieces (15 pass, 2 fail, no acknowledged write lost). Power-off drills: on 2026-11-19 1 passed and 1 failed on cluster DNS; after the fix, on 2026-11-25, 1 passed and 2 passed in part. Nothing here is an uptime claim."
  - "**Single points register (read 2026-11-26):** 30 rows, 15 accepted, 1 fixed and 14 open. 7 of the 14 open rows are on an app's path, 4 on the shared path and 3 supporting. The fixed row is cluster DNS, by a power-off on 2026-11-25. A point on an app's path is never accepted, and only a power-off record makes a row fixed."
  - "**The biggest finding:** two cluster DNS replicas looked highly available and failed on timing under a real power-off: lookups stalled 51 s and two of the probe's test inserts failed. The fix, DNS on every node, each node using its own, is live since 2026-11-20. In the morning power-off of 2026-11-25 no lookup on another node failed or took over 1 s; in the evening run one outside name took over 1 s."
  - "**Also found:** a connection pooler that cached a failed login (fixed: a primary failover went from 48.6 s to 27.9 s), extra seconds when both backup plugin pods are down (open), and a sign-in probe that cannot see a login database outage (open). Restores: 3 drills pass; a fourth (2026-11-24) was partial, an older backup stopping silently at a segment the store listed and could not serve."
  - "**Kept as record:** V1.0's stories (patching loop that never rebooted, a replica out of the stream for 14 days, an alert that could not fire) moved to [History](history.html#v10-reliability-what-the-old-platform-measured) on 2026-12-14, whole and dated."
---

# Single-fault tolerance, measured rather than assumed

{% include tldr.html %}

{% include in-short.html %}

"Highly available" is the easiest claim in infrastructure to make and the hardest to keep
true. This page is the audit: which failure domains survive losing one machine, which do not,
and what happened when the assumptions were exercised. It is about the
**new platform, read on 2026-11-20**. V1.0's record, until 2026-11-10, is kept whole and dated on
[History](history.html#v10-reliability-what-the-old-platform-measured), because what it taught still applies and
because deleting history is how a page stops being honest.

Status words used on this page: **proven** (seen working on a live run, with a date),
**built** (in place, nothing has been switched off to see),
**planned**, **open**. Defined once on [how we work](how-we-work.html).

{% assign ev = site.data.stats.evidence %}
{% assign ob = site.data.stats.observability %}

---

## The new platform, 2026-11-20

V1.0 was torn down on 2026-11-10 and replaced by a new cluster of six machines: three
control-plane servers and three laptop agents. That is too young to say anything about uptime,
and this page does not. Every row below comes from a dated record or a live reading.

**What changed since 2026-11-11.** On 2026-11-11 nothing had been switched off and this page
could only list what was built. Since then 17 software failure drills ran on the live site
(2026-11-16 and 17), the first two power-off drills ran (2026-11-19), and four simulations on
throwaway clusters. The login service moved from one replica in development mode to two replicas
on its own three-instance database. The register grew by five rows (the control plane, the
floating address, the house name service, delivery and the login database), all open. The
power-off drills found one design flaw that a review on paper had passed, and its fix is half
live. There is still no count of tolerant domains: a new score waits for the power-off proofs.

### The design: the request path, hop by hop

From a phone to a write in the reference app (the warning app), as it runs on 2026-11-20.

| Hop | How many | Spread | What takes over | Target (a proposal) | Status |
|---|---|---|---|---|---|
| Name in the house | 1 house name service | none | nothing | none | open |
| Public entrance | none yet: a private overlay name, then a public entrance, is decided and not built | - | - | - | planned |
| Floating ingress address | 1 holder of 3 servers, by a short lease | one candidate per server | another server takes the lease | back within 30 s | built |
| Ingress | 2 | soft: both may land on one machine (an open finding) | the other replica | back within 30 s | built |
| Reference app | 2 to 4, autoscaled, disruption budget | hard, one per machine | the other pods | no failed request beyond those in flight | proven by pod kill and drain |
| Login service | 2, production mode, sessions in its database | hard, one per machine | the other replica; a login in progress is lost with its pod | sign-in back within 30 s | proven by pod kill |
| Login database | 3 instances, reached directly | required, one per machine | a standby is promoted | back within 30 s | proven by switchover and kill |
| Connection pooler | 2 | required, one per machine | the other pod | writes back within 10 s | proven by pod kill |
| App database | 3 instances, quorum commit to 1 of 2 standbys, durability required | required, one per machine | a standby is promoted | 30 s, no committed write lost | proven by kill and drain |
| Database operator, backup plugin | 2 each, leader election | the same two machines | the other takes the lease | 30 s or 60 s (an owner question) | operator proven by kill; plugin missed |
| Backup store | 1 small always-on Mac | none | nothing | at most 5 minutes of data lost | accepted (supporting) |

Under the path: three servers with embedded quorum storage and a floating API address; cluster
DNS (one per node since 2026-11-20, below); admission with 2 replicas that fails closed; one
replica of each reconciler controller (an open row, delivery); metrics on 2 replicas and alert
routing on 3, with {{ ob.scrape_targets }} scrape targets and {{ ob.alert_rules }} alert rules
read on {{ site.data.stats.generated_at | date: "%Y-%m-%d" }}; alerts reach a chat channel only, and
nothing pages a person. Block storage is node-local by design: a database instance stays with its machine, so the
data survives a machine only through its three instances.

**Accepted single points** (owner, 2026-11-08): the public entrance, the entry node, the mains
supply, the internet line, the core switch and the home router until the first launch gate is
passed for a business app; the external image registry until a mirror serves the cluster; and, as
supporting points, monitoring, the backup store, the signing key, the owner and two rehearsal
stores. **The rule:** a point on an app's own path is never accepted, only fixed or open, and a row
becomes fixed only through a record that powered the first one off and saw the app go on.

### The scenarios and how each piece fared

Software drills (a pod or process killed, a node drained) and power-off drills ran on the live
site under a probe that times requests, sign-ins, lookups and writes. Simulations ran on throwaway
clusters. Pass or fail is the record's own; a missed time target is a fail; owed means planned.

| Piece | Process kill (live) | Drain (live) | Power-off (live) | Simulation |
|---|---|---|---|---|
| A plain worker | - | pass, 610 of 610 and 608 of 608 requests (2026-11-17) | **pass**, drill 1 (2026-11-19): 0 failed requests, lookups or inserts; whole 2.6 min after power-on | - |
| Reference app pods | pass, 578 of 578 (2026-11-16) | with the worker above | owed | owed |
| Ingress | pass, 567 of 567 (2026-11-16) | - | owed | owed |
| Connection pooler | pass, 185 of 185 writes, gap 0.41 s (2026-11-16) | - | owed | owed |
| App database | standby pass, 5.3 s; primary **fail**, 48.6 s (2026-11-16), then pass, 27.9 s after the pooler fix (2026-11-17) | standby's machine 5.4 s, primary's machine 11.6 s, both pass (2026-11-17) | owed | owed |
| Login database | switchover pass, 11.4 s (2026-11-16); primary kill pass, 21.5 s (2026-11-17) | - | owed | owed |
| Login service | pass, 378 of 378 (2026-11-16); a login started on one replica and finished on the other not shown | - | owed | owed |
| Database operator | both pods with the primary, pass, 27.6 s (2026-11-17) | - | owed | owed |
| Backup plugin | both pods with the primary, **fail**, 35.2 s and 34.9 s against 30 s; one pod, pass, 26.0 s (2026-11-17) | - | owed | owed |
| Cluster DNS | pass, 280 of 280 lookups, one waited 5.03 s (2026-11-16) | - | **fail**, drill 2 (2026-11-19): lookups stalled 51.1 s, 2 of the probe's inserts failed | node loss pass, change-over rehearsal pass (2026-11-19) |
| Admission | pass, 47 of 47 (2026-11-16) | - | held with one replica in drill 2; not counted, the drill failed | owed |
| API address and quorum | - | - | owed | drain, 30 of 30 API probes (2026-11-11) |
| Ingress address | - | - | owed | owed |
| Monitoring and logs | - | - | drill 1: node-loss alerts in chat about 6.5 min after dark | alerting trial pass (2026-11-18); log agent with the log store away, 0 lines lost (2026-11-19) |

**Totals, 2026-11-20:** live software drills 17 run, 15 pass, 2 fail (the first primary kill,
fixed; both plugin pods with the primary, open); neither failure lost an acknowledged write.
Power-off drills 2 of 7 run, 1 pass, 1 fail, and the series starts again from the first.
Simulations 4, all pass, plus one test of the log agent in Docker (pass). Restores 3, all pass.
None of this is a power-off proof of a register row: drill 1's machine held no row, on purpose.

| Restore | What | Result |
|---|---|---|
| 2026-11-08 | V1.0, three databases from the network storage copy | pass: 134 s, 179 s, 968 s |
| 2026-11-10 | The reference app's database into a scratch cluster, from the store alone | pass: about 60 s, a few MB, an on-demand backup |
| 2026-11-15 | The login database into a scratch cluster | pass: backup 12 s, restore 81 s, 13 MB |
| not run | An off-site copy, point-in-time, total loss, a second restore of each | open |

### What the scenarios found

| Found | Flaw | Status |
|---|---|---|
| 2026-11-16, app primary kill | The connection pooler cached the failed login to the old primary for 15 s, so writes came back about 25 s after the database could take them | fixed: retry after 2 s; 48.6 s down to 27.9 s against a 30 s target, a thin margin |
| 2026-11-16, same drill | About 16 s of that is the wait for the primary's lease to expire | by design, it stays |
| 2026-11-17, plugin kill | With both backup plugin pods down, the operator starts the failover about 13.5 s after the kill instead of about 3 s | open |
| 2026-11-19, power-off drill 2 | Two DNS replicas, spread over machines, looked highly available and failed on timing. A dead machine's DNS pod stays in the service until the node is marked not ready (about a minute), and a lookup's retries go to the same dead pod: a 51 s stall on the other nodes and two failed inserts, where a pod kill (the endpoint dropped at once) had passed. A simulation reproduced it in minutes | fix in progress: DNS on every node, each node using its own. Steps 1 and 2 of 5 live since 2026-11-20; steps 3 and 4 (the old add-on switched off) wait on a clean soak, and step 5 (proving it stays) follows them. The row stays open until a power-off passes |
| 2026-11-19, simulation | A surge rollout of the per-node DNS stalled after a silent node outage in 10 of 20 runs | worked around: rolls one node at a time; not reported upstream yet |
| 2026-11-19, rehearsal | The change-over's service still reached the old pods, and a server restarted 8 s after another gave a 10 s failed lookup | fixed in the run sheet before the live change-over |
| 2026-11-17, sign-in probe | The service-level sign-in probe does not need the database, so it stayed 61 of 61 good through a login database outage of about 20 s | open: a probe that needs the database is to be designed |
| 2026-11-17, drains | Node-local storage ties each database instance to its machine: two of three while the machine is out | by design; replicated storage wanted back later, decision first |
| 2026-11-10, restore | The store given as a LAN broadcast name, a full quota, default-deny blocking the recovery job, the reconciler reverting every hand patch | fixed at the time; only a change in git held |
| 2026-11-19, drills 1 and 2 | Three alerts that a lost node fires were missing from the run sheet's expected list | fixed in the run sheet |

**The DNS change-over, live on 2026-11-20.** Step 1 put a DNS pod on every node beside the old
pair; step 2 made each node's lookups go to its own pod; steps 3 to 5 removed the old add-on, which
stayed gone across four server restarts. After step 1 the probe on every node counted no failed
lookup. In step 1's soak one node failed 2 of about 7,600 lookups, both fast, and no DNS pod logged
an error: the cause is not known, so a log line per failed lookup went in, and only after a clean
soak with it did steps 3 to 5 run. A process slip on the way: step 2 was merged in the same command
that read step 1's baseline, so the two failures were seen after the merge. The lesson: read the
referee, then merge.

**Default-deny, 2026-11-10: fail, not retried.** A new pod is not under default-deny for its first
one to three seconds (1, 2 and 2 probes got through in three timed runs). Fix candidates exist and
none has been tried.

### Where it stands, 2026-11-20

| | Reading |
|---|---|
| Register of single points | {{ ev.single_points_accepted | plus: ev.single_points_fixed | plus: ev.single_points_open }} rows: {{ ev.single_points_accepted }} accepted, {{ ev.single_points_fixed }} fixed, {{ ev.single_points_open }} open ({{ ev.single_points_open_app }} on an app's path, {{ ev.single_points_open_shared }} shared, {{ ev.single_points_open_supporting }} supporting) |
| Open, on the reference app's path | its pods, its database, its login, the login database, the database operator, the backup plugin, its scaling |
| Open, shared and supporting | the control plane, the floating address, the house name service, cluster DNS, ingress, admission; delivery |
| Power-off proofs | **0**; V1.0 had 16 and none carried over |
| Not tried at all | a control-plane server or the floating address holder powered off, two machines at once, a whole-site power cut and the cold start after it, a network cut between machines, a full disk |

**What comes next, in order:** finish the DNS change-over after a clean soak with the new
logging; build a throwaway cluster shaped like the home site (three servers, three agents) and
run one scenario per point that claims a second one there, nightly, so that from 2026-11-20 no
live drill runs before its scenario has passed in simulation; then the owner runs the power-off
drills again from the first, one machine at a time with an abort rule; then the leftovers of the
software drills (the plugin's extra seconds, a login finished on the other replica, the second
restores). Every power-off needs the owner at the machines.

A reliability page that only lists wins is marketing. These tables are the list the next tests
are for.

---

## V1.0, until 2026-11-10

*Moved on 2026-12-14.* V1.0's reliability record (its 13 failure domains, the drain that removed its own control
surface, the patching loop that never rebooted, the alert that could not fire, the four-day shutdown, fault injection
and the gap register) is kept whole and dated on
[History](history.html#v10-reliability-what-the-old-platform-measured). None of it is current.

---

## Read next

- **[DevSecOps, end to end](devsecops.md)** — the gates from commit to running pod, and the
  measurement traps that produced confident wrong numbers.
- **[The operations agent](aiops.md)** — what a local model is actually permitted to do to a
  running cluster, and the split that makes that safe.
- **[How the platform builds and ships things](platform.md)** — the delivery chain and the
  deploy contract.
- **[Testing, quality gates, and grading our own maturity](quality.md)** — where the rollout
  and rollback claims on this page are exercised, and where autoscaling still only reacts
  rather than decides.
- **[Live status](status.md)** — every figure on this page that moves, regenerated, with the
  command beside it.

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
