---
title: "V1.0 and V2.0: what changed"
tldr_what: "A row-by-row diff of the platform's first version (V1.0, retired 2026-11-10) against its rebuild (V2.0, on the same six machines): 70 rows in 15 areas, each with a status word."
tldr_why: "Rebuilds are usually written up as progress. This one lists 19 rows where the old version was still better on 2026-12-28, among them replicated storage, OS patching, quick rollback and scheduled fault injection, and 5 things not rebuilt yet."
tldr_use: "A template for planning or reviewing your own platform rebuild: which capabilities to carry over, change, drop or defer, and an honest way to report the step backwards that every rebuild takes."
description: A dated diff list between the retired cluster (V1.0) and the K3s home site (V2.0), area by area, with a status word on every V2.0 row.
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** V1.0 (2025-12-21 to 2026-11-10) against V2.0 (built on 2026-11-10 and 11), 70 rows in 15 areas, the V2.0 side read against the records on 2026-12-28."
  - "**Counts:** 18 kept, 39 changed, 6 new, 2 dropped, 5 not rebuilt yet (17 on 2026-11-11, 8 on 2026-11-26). Of the V2.0 sides, 40 are proven, 14 built, 3 planned, 11 open; 2 are outside the cluster."
  - "**Moved since 2026-11-26:** three phone apps behind an edge for the owner's own devices, weekly restore drills, operators under Flux, a signed delivery bundle, daily guards and scans, an hourly copy of the secrets."
  - "**Where V1.0 was still better:** 19 rows (22 on 2026-11-26, 30 on 2026-11-11). [The list](#what-v10-did-better)."
  - "**V1.0 does not run.** It is kept as a dated reference and is never evidence about V2.0 ([History](history.html))."
---

# V1.0 and V2.0: what changed

{% include tldr.html %}

{% include in-short.html %}

On 2026-11-10 I took V1.0 down and built V2.0 on the same six machines. For each area this page says what V1.0 did, what
V2.0 does today, and how far V2.0 has got. The V2.0 side was read against the platform's records and registers on
2026-12-28; where nothing newer was on record, the row keeps its older date. No row is an uptime claim. [Reliability](reliability.html) and [Status](status.html) hold the current state.

## The key

| Word | Meaning |
|---|---|
| **V1.0** | The retired platform: Docker Swarm until 2026-06-09, K3s from 2026-04-04, torn down on 2026-11-10. A row without another date was read from its notes between 2026-11-05 and 2026-11-10. |
| **V2.0** | The K3s home site. |
| **proven** | Seen working, on the date given. |
| **built** | Written and applied, but not shown to do its job. |
| **planned** | Decided or intended, not built. |
| **open** | Not decided, not done, or a known gap. |

**Kept** is the same idea carried over, **changed** a different way of doing it, **new** something V1.0 did not have,
**dropped** removed on purpose, and **not rebuilt yet** something V1.0 had and V2.0 does not. A dash means the row is
outside the cluster.

## Counts by change type

| Change | Rows |
|---|---|
| kept | 18 |
| changed | 39 |
| new | 6 |
| dropped | 2 |
| not rebuilt yet | 5 |
| **All** | **70** |

| V2.0 status | Rows |
|---|---|
| proven | 40 |
| built | 14 |
| planned | 3 |
| open | 11 |
| outside the cluster | 2 |

On 2026-11-11 most of what V1.0 had for watching, scanning and surviving a lost machine was missing. Most of it is
rebuilt, often thinner. Still missing: OS patching, fault injection and load, and a version that goes back by itself.

## The diff list, by area

### Hardware and OS

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **The machines** | Six retired laptops, the oldest from 2011: three control-plane servers that also ran workloads, three agents. | The same six, wiped and rebuilt on 2026-11-10, in the same roles. | kept | proven | 6 of 6 Ready on 2026-12-28. The old hardware is the handicap on purpose: if it runs here it runs on better. |
| **A live reference** | V1.0 stayed up as the working reference until 2026-11-10. Its own daily guards had been red every day from 2026-11-02 to 2026-11-09 and nobody read them. | None. V1.0 was torn down before the new site passed its gates, because the site needed the same machines. | changed | proven | Teardown record 2026-11-10. **V1.0 was better:** it was a live thing to compare against. Comparisons now rest on notes, and the outside-tool baseline I wanted before the wipe was never filed. |
| **Operating system** | Ubuntu Desktop with the desktop stripped by a play; Debian on some CI builders. | One server distribution on every node, installed from a stick built from the repository. | changed | proven | Six blank machines became a Ready site in one supervised session, 2026-11-10. One image to maintain. |
| **Host rules** | Rules learned from incidents lived in playbooks: frequency governor, temperature caps, sleep masked, swap off, inotify limits, one stable node address, time synced first. | A written host baseline and a host play. The 2026-11-08 review found most of V1.0's rules missing from it; I have not re-checked rule by rule. One came back the hard way: network power saving is off on the two laptop nodes since 2026-11-25, after the same fault hit twice. | changed | built | Baseline applied to six machines 2026-11-10; the power-saving play kept its setting across a reboot, 2026-11-26. Each of those rules cost an incident. |
| **Power-off drills** | A make target, 16 proofs, and a record of each server's battery, power path and disk, after a real mains cut on 2026-08-20 took two of three servers down for 9 min 12 s. | Seven live drills from 2026-11-19 to 2026-12-03, with a probe as referee: 2 passed, 4 in part, 1 failed (cluster DNS stalled about 51 s; fixed, and proven by a power-off on 2026-11-25). None since. 1 of the 16 old proofs is carried over. | changed | proven | Run records; [Progress](progress.html). **V1.0 was better:** it had 16 proofs and knew which servers had a battery. |
| **Supporting machines** | A workstation, a small always-on Mac, an edge board, a probe board and a Yocto build board. The Mac also ran a home camera recorder. | Same machines. The Mac holds the backup store and the read-only operations agent; the house NAS pulls a second backup copy since 2026-11-24; the edge board carries the apps for the owner's devices since 2026-12-17; the probe board attacks that entrance every night. The camera recorder stays out of scope. | kept | proven | Restore from the NAS copy 2026-11-24; edge and probe records 2026-12-17 and 22. |
| **Adding a node** | Install by hand at the console with a shared password, add to the inventory, run make. | Build an installer stick, install, add to the inventory, dry-run the host play, then run it. The shared password is gone. | changed | open | The whole blank site is proven (2026-11-10); joining one node to a live site is not on record. |

### Cluster software

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Kubernetes** | A lightweight distribution, three servers with embedded etcd, a floating API address since 2026-10-20. | Same distribution and shape, installed fresh. Flags go only in config files, because the installer once dropped a flag on upgrade. | kept | proven | Six of six nodes Ready. A power-off of the server that holds the ingress address is still owed. |
| **Kubernetes upgrades** | A playbook: etcd snapshot, servers one at a time, then agents. Run once, 2026-10-21. | A play again. On 2026-11-18 it took all six nodes up one minor version in 11.5 minutes. Letting the cluster upgrade itself by plan is proposed, not accepted. | changed | proven | Record 2026-11-18, partial: a network policy gap showed afterwards. |
| **OS patching** | Unattended upgrades, reboots gated on a block list of alerts, a host scan, patch alerts. It had stopped silently five different ways, each with a test. | Nothing installs updates or reboots the nodes. A reboot tool is picked, not installed. | not rebuilt yet | planned | Plan read 2026-12-28. **V1.0 was better,** and it paid for it in five failures. |
| **Bundled add-ons** | Left on; cluster DNS at two replicas. | The bundled load balancer and ingress are off in favour of explicit ones, each with one owner; cluster DNS runs on every node. | changed | proven | DNS change-over 2026-11-20. Two writers for one object is a fault I have seen; the last such pair was closed on 2026-12-14. |
| **Pod network and policy engine** | No encryption between nodes. A policy controller ran, but 0 policies were in force outside the GitOps namespace, because of a belief nobody tested for 71 days. | An encrypted tunnel between nodes and an enforcing policy controller, which since 2026-11-21 also refuses pods that break the baseline rules. | changed | built | Baseline rules seen refusing, 2026-11-21. No packet capture proves the encryption. |
| **DNS loss** | A measured 3 to 4 percent loss, fixed per pod, and a probe that measured it. | DNS and a lookup probe on every node. The per-pod fix is not carried. | changed | proven | In the power-off of 2026-11-25 no lookup on another node failed. A loss like V1.0's has not been measured here. |

### Networking and ingress

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **The front door** | A public name through a tunnel service and a small edge machine. An outside probe read 99.95 percent over 7 days (a note of 2026-10-27; I did not find the probe record). Exposure was attacked on a schedule, and a pentest's findings were fixed on 2026-11-01. | Loc8 (2026-12-17), Talk (12-22) and Warn (12-26) are reached through the edge at home and away, by the owner's own devices only. To the rest of the internet every path answers 404. | changed | proven | The public attack cases run every night from outside the private network; all six passed on 2026-12-17 and 22. **V1.0 was better:** its door was open to others, with an uptime figure. |
| **Ingress and TLS** | The ingress controller ran on the cluster. | Same controller. The apps are served over HTTPS, and the stretch from the edge to the ingress is encrypted with certificates on both ends. Warn's old plain-HTTP way in closed on 2026-12-28. | kept | proven | Edge record 2026-12-17. |
| **House names** | A LAN DNS service and mDNS names. | One wildcard rewrite on the house DNS, since 2026-11-11. Pods cannot use mDNS, so the backup store is addressed by IP; a check in the bootstrap script stops that mistake from coming back. | changed | proven | House DNS record 2026-11-11. |
| **Switch, router, line** | One switch carried every etcd and storage host; one router held the address reservations. | The same. | kept | open | The single-points register has 30 rows: {{ site.data.stats.evidence.single_points_accepted }} accepted, {{ site.data.stats.evidence.single_points_fixed }} fixed, {{ site.data.stats.evidence.single_points_open }} open. The switch and the router are accepted. |

### Storage and databases

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Volumes** | Replicated block storage: three copies across all six nodes. | Node-local volumes only. A volume dies with its machine; the databases copy themselves to three nodes instead. | dropped | proven | Dropped by decision on 2026-11-26: one disk per laptop, and no room for more. In the power-off of 2026-12-03 no acknowledged database write was lost. **V1.0 was better:** a machine could die without losing any volume. |
| **PostgreSQL** | Operator-managed, 13 clusters on 2026-10-27; one per app or service. | {{ site.data.stats.databases.clusters }} clusters of three instances, one each for Warn, Loc8, Talk and the sign-in service. The three apps go through a pooler; the sign-in service connects directly. | kept | proven | All instances ready, 2026-12-28. One failure stays in one place. |
| **Synchronous commit** | Read back on each primary on 2026-10-09, after I found it silently dropped for 23 days. | Asked for in every database. A stricter failover rule is on for Warn's since 2026-12-03 and the sign-in service's since 2026-12-09. | kept | proven | Power-off of Warn's primary, 2026-12-03: none of 4,612 acknowledged writes lost, but writes stopped for about 74 s against a 30 s target. Not drilled for the others. |
| **Major-version upgrade** | Without downtime: a parallel cluster by logical replication, then a pooler pause of 87 to 142 s, no errors (2026-09). | None live. One passed on a scratch cluster (2026-11-11). The database operator was upgraded live on 2026-11-25 with no failed request. | not rebuilt yet | open | **V1.0 was better:** the procedure ran live, scripted and measured. |
| **Pruning** | Push delivery, so nothing pruned database objects. | Prune is on everywhere. Every database, its backup store and its schedule carry a do-not-prune mark, and a check refuses a database without it. | new | built | Tried on a throwaway cluster, not on the home site. Correction: on 2026-11-11 this row said database objects were pruned. |
| **Sign-in service** | A durable identity provider on its own replicated database; the apps signed people in on its page. | Two replicas on a three-instance database since 2026-11-15. All three phone apps sign in through it, with a second step. | kept | proven | Pod kill passed 2026-11-16. A sign-in that starts on one replica and ends on the other has not been shown. |

### Backup and restore

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Copies** | An in-cluster object store plus a nightly mirror to a NAS: two copies. | A store on the always-on Mac outside the cluster, and a NAS in the same house that pulls every hour with a read-only key. Since 2026-12-28 the NAS keeps 7 days of Loc8's and Talk's backups, and keeps Warn's and the sign-in service's for good. There is a third copy outside the house since 2026-11-17, from which no restore has been tried. | changed | proven | Restored from the first two copies, 2026-11-24. |
| **Restore drills** | Weekly, rotating over 8 databases. 3 of 8 passed on 2026-11-08. | A weekly job restores Warn's and the sign-in service's databases since 2026-12-09 and Loc8's since 2026-12-16, and compares them with the live ones. Talk's was restored by hand on 2026-12-22. It joined the job on 2026-12-28 and passed its first run, started by hand. | changed | proven | Every weekly run on record passed. An older backup stopped at a missing log segment on 2026-11-24, since put back. Not shown: real size, or a point in time. |
| **Keys and images** | Timed, checked backups of the registry and the signing keys. The in-cluster registry kept images available with no internet. | Secrets and the recovery key are copied to a password manager every hour since 2026-12-28, with an alert after 24 hours. Image pulls need the internet. | changed | built | One secret read back and equal, 2026-12-28; a recovery with the workstation off is owed. **V1.0 was better:** images did not depend on the internet. |
| **Rebuild from blank** | Never run. | One supervised bring-up, about 4.5 hours from merge to converged, three faults fixed on the way. | new | proven | Record 2026-11-10. Not one command, and not timed from power-on. |
| **RPO and RTO** | An RPO of zero was documented while the database was asynchronous, for 23 days. | Numbers are proposed, none decided. | changed | open | Decision register, 2026-12-28. I do not repeat a number I have not measured. |

### Identity and secrets

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Who writes to the cluster** | One admin identity, on the workstation and the deploy runner. | No CI job holds a cluster credential. The admin credential stays on the workstation for emergencies. The operations agent has its own read-only token since 2026-11-25. | changed | built | Tenant identity proven on a test cluster 2026-11-09. Neither version has an identity per person. |
| **Secrets in git** | Encrypted with SOPS and age from 2026-10-25, applied by make. | SOPS and age, two recipients, decrypted by the cluster, one unit per namespace. | kept | proven | In use since 2026-11-10. The split came from a deadlock at the first bring-up. |
| **Recovery key** | Rotation was open and the key had no safe second home. | It has a second home since 2026-11-26. A decrypt with the workstation off is still owed, and so is a first rotation. | kept | open | Status board 2026-12-28; planned for January. |
| **Signing key** | A file on the deploy runner. | In an environment only the main branch can use, plus one local copy; rotated 2026-11-08. | changed | built | Settings read 2026-11-11. A pull-request run could once read the key; that is closed. |

### Delivery

The first four rows name their cell of the two axes, what is written and who applies it, explained in
[How we work](how-we-work.html#two-axes-what-you-write-and-who-applies-it).

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Cluster changes** | Push: a person or a runner with admin credentials ran make (about 150 to 190 targets) and Ansible (about 65 playbooks). A partial Flux handover had 12 of 17 units suspended. | **Declarative + pull.** A merge publishes an artifact; the cluster fetches it every 2 minutes, applies and prunes. | changed | proven | {{ site.data.stats.reconciler.kustomizations_ready }} of {{ site.data.stats.reconciler.kustomizations }} units Ready. No deploy machine, no credential in CI. |
| **Drift** | A daily guard compared git with the cluster. It ran red from 2026-11-02 to 2026-11-09 unread. | **Declarative + pull.** The reconciler reverts a hand edit. Daily guards, a drift guard among them, look for what git does not mention, since 2026-12-12; nine on 2026-12-28. | changed | proven | Hand patches reverted 2026-11-10; the seven guards of that day passed, and the missed-run alarm fired and cleared, 2026-12-14. |
| **Operators and add-ons** | Installed through Helm by make. | **Declarative + pull.** Flux adopted the ingress controller, certificate manager and database operator on 2026-11-30 and the admission engine on 2026-12-01. Flux's own version is still pushed by a script. | changed | proven | {{ site.data.stats.reconciler.helm_releases_ready }} of {{ site.data.stats.reconciler.helm_releases }} releases Ready. |
| **Hosts** | Ansible from the workstation. | **Declarative in style + push.** The same. A pull timer for hosts is decided, not built. | kept | planned | With a pull timer, a bad merge would reach every host within one interval. |
| **Rollback** | Undo the rollout, or revert the pin and ship. A health gate with a canary was drilled, report-only. | Git revert, merge, wait. A health gate that takes a bad version back is rehearsed on a throwaway cluster only. | changed | open | Rehearsal 2026-11-11. **V1.0 was better:** rollback was quick and drilled. |
| **Change and see** | Seconds, with a direct apply. | Every change is a pull request. The full gate takes a median of 21 minutes, down from 36 before the CI caches of 2026-12-11. | changed | proven | Gate times 2026-12-16. A slow loop is the cost of one door. |
| **Image pins** | After a green build, CD wrote the new image reference back. | A person moves the pin in a second pull request. Since 2026-12-10 one command does it, and a check warns when a pin ages. | changed | built | Plan read 2026-12-28. **V1.0 was better:** no hand step. |
| **Older builds** | A guard refused to deploy an older build. | A guard is written and rehearsed, not on the live path. | not rebuilt yet | open | Rehearsal 2026-11-11. **V1.0 was better:** it prevented the stale-checkout rollback of 2026-10-21. |
| **Registry** | In the cluster, with its own backup. | Hosted. | dropped | proven | Fewer things to run. **V1.0 was better** on independence: it needed no internet. |
| **Signed deliverable** | A signed image. | The bundle the cluster pulls is signed too since 2026-12-08, and checked before it is applied since 2026-12-13. | new | proven | Seen verified 2026-12-13; a refused bad signature is not yet seen at home. Whoever can merge to main still decides what is signed. |
| **Maintenance mode** | Make targets opened and closed a window, silenced alerts and recorded a reason. | One command does this for a CI host, and the silence ends by itself. Nothing like it for the cluster. | changed | built | Runbooks read 2026-12-28. **V1.0 was better:** it covered the platform. |

### CI and runners

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Runners** | Mac runners that held the admin credential and the signing key; hard resets, a full disk, a locked keychain. A billing gap cut hosted CI in August 2026. | A fresh virtual machine per job on four old machines at home, with no secret in it. Jobs that hold a key run hosted. | changed | proven | Since 2026-11-12; [CI at home](academy-ci.html). A stolen runner token reaches less. |
| **Cost of CI** | Almost all CI on my own machines from 2026-08-26. | The included hosted minutes ran out on 2026-11-09 and a $20 limit on 2026-11-12. Since then only jobs that need a key run hosted. | changed | proven | 13 days of jobs at home in December would have cost about $120 hosted. The electricity is not measured. |
| **Merge rules** | A private repository on the free plan: nothing enforceable. 112 of 133 commits had a pull request by 2026-10-27. | A pull request, three required checks, linear history, no force push, admins bound. 0 approvals: the scheme was accepted on 2026-11-23, but its reviewer account was never created. | changed | built | The third check, the aggregate gate, is required since 2026-12-10. A test of the protection itself is owed. |

### Admission and security policy

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Vendor images** | No admission control; scripts checked first-party images, 6 of 7 verified on 2026-10-27. | Only from a closed, digest-pinned list; anything else is refused. | new | proven | Refusals seen at home 2026-11-10, 20 and 25; three replicas since 2026-11-25. The list is only as good as its upkeep. |
| **Own images** | Signatures checked by scripts, not by the cluster. | The cluster refuses an image of ours without the CI signature. | new | proven | Seen at home on 2026-11-20: signed admitted, unsigned refused. An image signed with another key was refused only on a test cluster. |
| **Network policy** | Absent outside one namespace. | Default-deny in {{ site.data.stats.admission.tenants_default_deny }} of {{ site.data.stats.admission.tenant_namespaces }} tenant namespaces, with quotas and rules. | new | built | The probe of 2026-11-10 failed: a new pod is open for about 1 to 3 s. Ingress denial and DNS limits not tested. |
| **Vulnerabilities** | Nightly scans, a tracker with triage, host and edge scans; 61 third-party images scanned. | Each image of ours is scanned before it is signed. Pinned images of ours, and every running image, are scanned again each day. [What does the tracker's job instead](devsecops.html#what-does-the-trackers-job-instead). No host scan. | changed | proven | Daily rescan red on 2026-12-06, green on 12-07 after the fix. **V1.0 was better:** it scanned the hosts. [DevSecOps](devsecops.html) |
| **Audit log** | Kubernetes API audit at metadata level, to a log store. | The same, written by the host play since 2026-11-13. | kept | proven | Read by the log agent 2026-11-21. Every write still looks like one admin. |
| **Secret scanning** | At commit and by sweeps. | The full history, at commit and again in CI. | kept | built | No evidence either way that a leaked value never reached a history. |

### Observability and alerting

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Metrics and rules** | 124 scrape targets, 227 rules, 31 dashboards on 2026-10-27 (owner notes; I did not find the record); 257 alerts in the register of 2026-11-08. | {{ site.data.stats.observability.scrape_targets }} scrape targets, {{ site.data.stats.observability.alert_rules }} alert rules, {{ site.data.stats.observability.recording_rules }} recording rules, {{ site.data.stats.observability.dashboards }} dashboards as code, about a week of history. 88 of the 257 alerts carried over, 45 dropped by decision. | changed | proven | A daily guard compares rules and dashboards with the live site; it passed on 2026-12-14. **V1.0 was better:** more targets, more dashboards and a long history. |
| **Alert path** | Chat, a dead-man heartbeat, and a small model that answered alerts. | A chat channel, and an off-site switch that notices when the heartbeat stops, since 2026-11-16. Nothing pages a person. | changed | open | Record 2026-11-16. Known gap: a failed scheduled CI job does not reach the chat channel yet. **V1.0 was better:** a small model answered alerts. |
| **Outside monitors** | Graded the public endpoint and scheduled jobs. | The off-site switch, and a probe board that attacks the entrance every night. | changed | proven | The switch noticed a planted silence in about ten minutes, 2026-11-16. No uptime figure exists to publish. |
| **Logs** | A log store with its own alert rules. | A log store and agent, seven days kept. | kept | proven | The operations agent reads it since December. An agent outage on 2026-11-19 led to an alert for an agent that reads no files. |
| **Fault injection and load** | Hourly on weekdays until it stopped on 2026-10-13, with a synthetic load generator. | Neither runs at home. 17 software failure drills (2026-11-16 and 17) and the power-offs were run by hand, most rehearsed on a simulated cluster. A small standing load is decided, not built. | not rebuilt yet | planned | Plan read 2026-12-28. **V1.0 was better.** Without load nothing can be called stable. |
| **Seeing what runs** | Make targets, dashboards, a container manager, a console and a portal. | Git is the list; two command-line readers, {{ site.data.stats.observability.dashboards }} dashboards, a home portal with the Now board, and the pipe view of the CI line. | changed | proven | Pipe view live since 2026-12-01. V1.0 had more places to look. |

### AI

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Operations agent** | A small local model in chat answered questions, wrote a digest and proposed fixes; an allowlist and a click decided. A cloud model graded its posts. | Back since 2026-11-25, read-only, from outside the cluster. Four alerts watch it, and the owner can ask a small hosted model for a second answer, under hard caps, since 2026-12-07. The monthly graded sample is not built. | changed | built | [Alerting and monitoring](aiops.html). **V1.0 was better:** its quality loop found inflated severity in its first 96 summaries (2026-10-26). |
| **Engineering peer** | A cloud model on every repository. | The same, held to the same checks. It also runs plays, upgrades and drills on the live site, only on the owner's go. | kept | proven | All 320 commits to 2026-11-26 carry the AI co-author line. No independent reviewer exists. |

### Apps

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Number and load** | Six apps at two replicas with synthetic load, plus one from another repository. | Three phone apps, Warn, Loc8 and Talk, and the pipe view, for one user: the owner. None is in an app store. | changed | proven | [The apps](apps.html), 2026-12-28. **V1.0 was better** on load: here the only load is one person's use. |
| **App framework** | The previous major version. | The current major, with contract fuzzing. | changed | proven | The first fuzz run, 2026-11-07 to 08, found eight faults. |

### 3D printing and embedded

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Printing** | Parts as source, OpenSCAD and Python. | Unchanged. V1.0's preview gallery is gone from the cluster. | kept | - | Mechanical work is outside the cluster. |
| **Embedded updates** | Signed A/B over-the-air updates for a Pi, with a bill of materials. | Unchanged. The tracker it fed went with V1.0, and device heartbeats to the cluster are retired. | kept | proven | [The robot's software](robot-software.html). Nothing on the cluster depends on the devices. |

### Process

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Decision records** | 42, and 113 incident records in a register. | {{ site.data.stats.repo.adrs }} decision records (18 accepted, 8 proposed on 2026-12-28) and a decision register. | changed | built | Several proposed records already run things. |
| **Goals** | A maturity ladder, a radar score of 3.47 (2026-08-06), 7 of 13 failure domains. | 15 objectives with {{ site.data.stats.evidence.rules_total }} rules: {{ site.data.stats.evidence.rules_built }} built, {{ site.data.stats.evidence.rules_partly }} partly. The quarter's goals are active since 2026-12-08 and are scored in January 2027. | changed | open | [Progress](progress.html). Far more is written than built. |
| **Lessons carried** | 113 incident records. | All 113 are in a lessons file by failure class. 88 of 257 alerts, 17 of 74 mechanisms and 1 of 16 power-off proofs carried; 71 of 188 review findings closed. | changed | open | Carry-over register 2026-12-28. Closed means a rule is written, not that something acts. |
| **Run records** | Learnings in session notes outside the repository. | In the same pull request as the change: {{ site.data.stats.repo.records }} records, {{ site.data.stats.repo.records_pass }} pass, {{ site.data.stats.repo.records_fail }} fail, never edited. | changed | built | The count shows the habit exists, not that it changes what I do. |

### Cost and power

| Topic | V1.0 | V2.0 | Change | V2.0 status | Evidence and why |
|---|---|---|---|---|---|
| **Cost** | Retired hardware, free licences. | The same. | kept | - | The constraint is kept. |
| **Power measured** | One measured saving of 13.1 W, from fixing the frequency governor on the two busiest nodes (2026-10). | Not measured; one estimate, 2026-12-08. | not rebuilt yet | open | **V1.0 was better:** energy was measured, not estimated. |

## What V1.0 did better

The 19 rows where my own note above says "V1.0 was better" (22 on 2026-11-26, 30 on 2026-11-11). A row can be rebuilt and still be worse.

- **Hardware and OS:** a live reference; power-off drills.
- **Cluster software:** OS patching.
- **Networking and ingress:** the front door.
- **Storage and databases:** volumes; major-version upgrade.
- **Backup and restore:** keys and images.
- **Delivery:** rollback; image pins; older builds; registry; maintenance mode.
- **Admission and security policy:** vulnerabilities.
- **Observability and alerting:** metrics and rules; alert path; fault injection and load.
- **AI:** operations agent.
- **Apps:** number and load.
- **Cost and power:** power measured.

## Not rebuilt yet

V1.0 had these 5 and V2.0 does not (8 on 2026-11-26, 17 on 2026-11-11).

- **Cluster software:** OS patching.
- **Storage and databases:** major-version upgrade.
- **Delivery:** older builds.
- **Observability and alerting:** fault injection and load.
- **Cost and power:** power measured.

Related pages: [the estate](index.html), [status](status.html), [how we work](how-we-work.html), [what I'd do differently](lessons.html).
