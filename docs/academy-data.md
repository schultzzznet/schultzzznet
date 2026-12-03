---
title: "Academy: Data"
tldr_what: "Module 7 of the Academy: how a Postgres database runs as three copies on three nodes under an operator, what a commit waits for, how a failover picks the new primary, and when it must refuse to."
tldr_why: "Measured, not assumed: in a split that cut the primary off with one standby, the operator promoted the other standby and lost 121-123 acknowledged rows in 3 of 3 runs; with one more check it refused in 5 of 5 and lost none."
tldr_use: "A worked model of synchronous quorum replication and quorum-checked failover that carries over to any small cluster, five failure scenarios to reason through, and a laptop exercise that breaks it on purpose."
reread: 2026-12-03
body_read: 2026-12-03
summary:
  - "**What it is:** every database at home is three instances on three different nodes, each on its own node's local disk. One primary takes writes; a commit waits until at least one of the two standbys has it on disk."
  - "**Failover:** an operator in the cluster watches the instances. When the primary is lost it promotes a standby; with the quorum check on, only one that is sure to hold every acknowledged commit."
  - "**Measured (2026-12-03, a test copy):** a split that cut off the primary with one standby lost 121-123 acknowledged rows in 3 of 3 runs without the check, and none in 5 of 5 with it. A single node's loss still failed over in a median 66-68 s."
  - "**The price:** no data loss is bought with waiting. In that split, writes stop until it heals; with the check on, a standby already down makes the next primary loss an outage until an instance returns."
  - "**Open:** the check is being rolled out to the live databases one at a time; no primary's node has been powered off at home yet; a standby lost and then the primary has not been drilled."
---

# Academy 7: Data

{% include tldr.html %}

{% include in-short.html %}

[Academy](academy.html) · module 7 of 13

## The problem it solves

Most of the platform can be thrown away and recreated: a web server's pod dies, and an identical one starts on another node a
few minutes later. A database cannot be treated that way. Its value is the data, and the data is in one place until something
copies it. Three questions follow, and this module is about them:

- **Where are the copies,** at the moment the database tells an app "committed"?
- **Who decides** which copy becomes the new writer when the old one is gone, and how does it know that copy is complete?
- **What does it cost** when it cannot know?

Two dated lessons shaped the answers here. On the platform's first version the databases ran without synchronous replication for
23 days while the documents said "no data loss"; nothing checked the written claim against the running system. And a routine
update once restarted a primary in place, leaving two databases with no writer for three minutes; the update path now moves the
primary first. Both are now held by a check that runs on every change (see "Our shape").

The rule the platform holds itself to: **availability may wait; no single failure may lose data.** Every choice below follows
from it, and the scenarios show where it costs.

## How it works

> **Draft: the owner writes this section.** The notes below are the material from the sessions it comes from; they become prose
> in the owner's words. Nothing here is final until that is done.

Notes, in the order the section should go:

1. **Three pieces, kept apart.**
   - The **API server and etcd**: the cluster's record of what should be and what is (pods, labels, the database's declared
     shape). Nothing acts on anything else directly; everything reads and writes here.
   - The **operator**: two pods, one active (it holds a lease; the other takes over if it lapses). A control loop: watches each
     database object, asks each instance for its position in the write-ahead log, and acts only by writing to the API: which
     instance should be primary, and the labels that decide where the app's connection goes. It never touches Postgres itself.
   - The **instance manager**: the first process in every database pod. It runs Postgres, reports its state, and promotes its
     own Postgres only when two things hold: the record names it as the primary, and it holds the database's primary *lease*
     (a Kubernetes Lease, taken over only once the old primary releases it or it expires; in the home drills this wait was about
     16 s of a failover). On the primary it also runs an isolation check: when it cannot reach the API and cannot reach at least
     one other instance (so says the code of the release we run; older documentation says "any"), its liveness probe fails and
     Postgres is restarted, with a smart shutdown that gives open sessions a short grace. It comes back as a standby only if
     another instance was made primary meanwhile; otherwise it is the primary again once it reaches the API.
2. **How an app finds the primary.** The app connects to a Service (`<db>-rw`, here through a pool). The Service selects the pod
   labelled primary; the control plane turns that into a list of addresses; every node's proxy programs that list locally.
   A node cut off from the API keeps the last list it had.
3. **What a commit waits for (`number`).** The primary writes the change to its own disk, streams it to both standbys, and waits
   until `number` of them confirm it is on disk. Only then does the app hear "committed". All standbys get everything; only
   `number` are *guaranteed* to have it at the moment of "committed", and which ones is not recorded. With `method: any` and
   `number: 1`: any one of the two. Copies guaranteed at "committed": `number + 1`.
4. **`dataDurability: required`.** If fewer than `number` standbys are there to confirm, commits wait rather than go ahead on the
   primary alone. The alternative (`preferred`) keeps writing with one copy.
5. **Failover.** The primary is gone; the operator promotes the most advanced standby, moves the label, and the old primary,
   when it returns, is rewound to follow the new one (or, if that fails, rebuilt from it). Anything the old primary committed
   that the new one never received is thrown away.
6. **The split case.** The primary and one standby are cut off together from the operator. On their side, commits still succeed
   (the standby there confirms them), until the isolated primary's liveness probe fails about a minute in. On the other side,
   the operator sees a lost primary and one standby, and promotes it. On heal the old primary cannot simply rejoin: it must be
   rewound or, as on the test copy after every such run, destroyed and rebuilt from the new primary. Either way the commits made
   on its side after the cut are gone, though every one was acknowledged.
7. **The quorum check (`failoverQuorum`).** Before promoting, the operator must see enough standbys to be sure one of them
   holds every acknowledged commit. Because each commit is on at least `number` of the standbys, it must see at least
   **standbys − number + 1**. Fewer, and it refuses. The same rule in a general form: *those who must confirm a write + those
   you must see before trusting a new leader > the total*; the two groups then always overlap. etcd uses the same rule with a
   majority on both sides (module 4).
8. **Planned moves are not failovers.** A drain of the primary's node is held by a disruption budget that allows no eviction of
   the primary; the operator first does a **switchover** (the primary stops taking writes, a standby catches up completely and
   is promoted), then the old primary, now a standby, may leave. No commit is lost; the pause is seconds.
9. **Local disks.** Each instance's data is on its own node's disk. A pod with local data cannot start on another node: the
   *role* moves (failover, switchover), the data does not. A fresh copy elsewhere is made only by building a new standby from
   the primary.

## Our shape

Every database is built from one shared component, so the fields learnt in incidents are written once and no database can drop
them. A database's own folder says only what is truly its own: its name, image, size, bootstrap and backup store. A check that
runs on every change renders every app and every site and fails a database that lacks any of the shared fields.

- **Three instances, never two,** on three different nodes at home (a hard rule, not a preference: a preference would let them
  pile up). A test site with one node may run one instance and drop the synchronous standby; the check allows that only there,
  and refuses two everywhere. With two, either a failover can lose committed data (asynchronous) or losing the one standby stops every write (synchronous,
  required). Three with a quorum of one avoids both.
- **Synchronous quorum:** `method: any`, `number: 1`, `dataDurability: required`.
- **The quorum check (`failoverQuorum: true`):** proven on a test copy on 2026-12-03 (below); being turned on for the live
  databases one at a time, each followed by a power-off drill, before it moves into the shared component and the check requires
  it everywhere.
- **Updates go ahead without a person,** and the operator moves the primary to an up-to-date standby first (switchover), so an
  update is a pause of seconds rather than minutes without a writer.
- **Local disks:** each instance on its node's own disk, for speed and simplicity; the copies are the redundancy.
- **A connection pool** in front of each database, two instances on different nodes; the app connects through it, and schema
  migrations go to the primary directly.
- **Backups** to an object store, continuously (the write-ahead log) and as base backups, with a restore drill.

| Losses survived, per database | Today (check off) | Once the quorum check is on |
|---|---|---|
| Standbys that may be down while writes go on | 1 | 1 |
| Standbys that may be down while a failover is still allowed | 1 | 0 |
| A split that cuts off the primary with one standby | can lose acknowledged rows | nothing lost |

With the check on, the two "may be down" rows always add up to standbys − 1. A higher `number` moves tolerance from the first row to the second, at
the price of every commit waiting for one more confirmation.

## How we operate it

- **A node to update:** drain it. If it holds a primary, the operator switches over first; the instance there waits, as a
  standby, for its node to return (its data is on that node), and the database runs with one standby meanwhile.
- **A standby down:** bring it back before anything else. While it is down, writes go on, but once the quorum check is on, the
  next loss of the primary is an outage until an instance returns: the check cannot prove the remaining standby complete.
- **A node lost for good:** the operator waits for the instance's disk. It builds a new standby on another node from the primary
  only after the old instance is removed: its pod and its disk claims, for example with `kubectl cnpg destroy <cluster>
  <instance>`. That removal is a person's decision, made when the node is known not to come back. (Not yet rehearsed here.)
- **Changing the replication fields:** the quorum check changes only the operator's own rule and restarts no pod. Its record is
  a small object per database (`FailoverQuorum`) that the operator creates and the primary fills in: the primary's name, the
  method, the standbys that could confirm a commit, and how many must. While it is empty (briefly, after a reload or a
  promotion) no failover is allowed; a filled-in object is the way to see the check is live.

## Proven and not proven

**Proven** (dated, with the failures):

- **2026-11-16/17, at home, before the quorum check:** primaries were killed hard under a write probe and failed over with no
  acknowledged write lost. For one app, writes through the pool stopped for 48.6 s at first, and for 26-28 s after a pool fix;
  sign-in was back after 21.5 s. A standby killed under a write probe paused writes for at most 5.3 s.
- **2026-11-17, at home:** the node holding a primary was drained. The primary's disruption budget refused the eviction, the
  operator switched over, writes through the pool paused 11.6 s, no acknowledged write was lost, and the old primary waited,
  Pending, until its node returned. The cluster upgrade the next day moved a primary away the same way.
- **2026-12-03, a test copy of the cluster on a workstation**: the split case, run against a fresh control each time. Without the
  check, the operator promoted the cut-off side's opposite standby in 3 of 3 runs and 121-123 acknowledged rows were lost each
  time. With it, it refused in 5 of 5 and none were lost. The operator's own words when refusing: "Strong consistency check
  failed. Preventing failover." A single node's loss still failed over, no slower than without the check (a new primary at a
  median 66-68 s; the longest write gap 72-90 s). The cost, measured in the same runs: in that split, reads stop for the whole
  cut (about 300 s, the length of the test's cut) instead of about 80-90 s; writes were blocked for the whole cut either way.
  In no run of either arm were there two primaries at once: the cut-off primary had stopped acknowledging (about 60 s) before
  the other side promoted (65-74 s). The rows were lost all the same, because what side A acknowledged never reached the
  promoted standby; after each such run the old primary had to be destroyed and rebuilt. Turning the check on restarted no pod.
- **2026-12-03, the pipeline's throwaway cluster:** a database was backed up, destroyed and restored from the object store in
  217 s, with the log since the backup, as a part of every change's gate.

**Built, not yet proven live:** the quorum check on the first live database (the change is open; a power-off drill follows it).

**Open:**

- No primary's node has been powered off at home yet: the power-off drills that hold a primary have not run. At home, a
  failover has been seen through pod kills and drains only.
- The quorum check on the second database is inferred from the first one's test runs, not tested.
- A standby lost and then the primary (scenario B below) has not been drilled.
- The heal race (the other standby promoted just after a split heals) was not seen in 5 runs, and 5 runs can miss it; cuts
  longer than about five minutes were not run.
- A standby has been rebuilt from the primary on test clusters by removing its disk claim; rebuilding one on another node after
  a node is lost for good has not been rehearsed.
- What, physically, could cut one pair of nodes off together at home is an open question; the split case is proven harmful on the
  test copy, not observed at home.

## Five scenarios

Three instances: the primary P and standbys S1 and S2; `number: 1`, `dataDurability: required`, the quorum check on.

| Scenario | Writes | Failover | Data lost |
|---|---|---|---|
| The primary's node dies alone | blocked 1 to 1.5 minutes | yes: both standbys visible, the more advanced is promoted | none |
| A split cuts off P and S1 together | go on on P's side for about a minute (until its liveness probe fails), then none until the split heals | refused | none (121-123 rows without the check) |
| A: a standby's node dies | unaffected at the database (the other standby confirms); new connections through a pool pod on the same node can fail for about a minute (seen at home, 2026-12-01) | none needed | none |
| B: a standby, then the primary | none until an instance returns | refused: one standby seen, two needed | none |
| C: both standbys die | wait (reads go on) until one returns | none needed | none |

Every row ends with no data lost; every price is paid in waiting. That is the rule from the top of this page, written out.

## Try it yourself

> To write: a laptop exercise with kind (one control plane and three workers, whose default storage is node-local like ours),
> the operator from its installation page, a database of three instances with the shape above, and three breaks: stop the
> primary's node container (a failover), stop a standby's node and then the primary's (scenario B: a refusal), and read the
> `FailoverQuorum` object before and after. Stopping a kind node container is a fair stand-in for pulling a machine's power.

## Check yourself

Questions in rising order. Answer before you open the answer.

<details markdown="1">
<summary>1. What does <code>number: 1</code> promise at the moment the app hears "committed"?</summary>

That the commit is on the primary's disk and on the disk of **at least one** standby: two copies. Not that it is on every
standby (they all get it, but only one is waited for), and not which standby has it.
</details>

<details markdown="1">
<summary>2. In the split case, side A has the primary and one standby; side B has the operator and the other standby. Why are the commits made on side A after the cut real commits, and why are they lost without the quorum check?</summary>

They are real: each one was confirmed by the standby on side A, as `number: 1` asks, so two copies existed. They are lost
because side B's operator promotes the standby it can see, which never received them; on heal the old primary must be rewound
or rebuilt from the new one (on the test copy it was destroyed and rebuilt every time), and its rows go with it.
</details>

<details markdown="1">
<summary>3. Standing where the operator stands on side B, how many standbys must you see to be sure the one you promote holds every acknowledged commit? Give the rule.</summary>

Standbys − number + 1 = 2 − 1 + 1 = 2. A commit may live on only one standby and you do not know which, so every standby you
cannot see could be the only one holding the latest commit. Seeing 1 of 2, the operator refuses.
</details>

<details markdown="1">
<summary>4. With three standbys and number: 1, how many standbys may be down before a primary loss turns into a refusal? What would buy more tolerance?</summary>

None: the operator must see 3 − 1 + 1 = 3, all of them. More standbys at `number: 1` do not help. A higher `number` does: three
standbys with `number: 2` must see 2, so one may be down, at the price of every commit waiting for two confirmations, and of
writes waiting when two standbys are down.
</details>

<details markdown="1">
<summary>5. In the split, can any app ever write to two primaries at once with the check on? And without it?</summary>

With it: no. Side B has no primary (the operator refused), and side A's primary stops about a minute in, when its liveness
probe fails. Without it: only if side B promoted before side A's primary stopped. On the test copy that never happened (side A
stopped at about 60 s, side B promoted at 65-74 s), so there were never two writers at once, and the rows were lost anyway:
what side A acknowledged never reached the standby side B promoted. Losing data does not need two primaries at once.
</details>

<details markdown="1">
<summary>6. You drain the node that holds a primary. The primary's disruption budget allows no eviction. What happens, and why is that a feature?</summary>

The drain is held; the operator switches over first (a planned handover: no commit lost, a pause of seconds); the old primary,
now a standby, may then be evicted. It waits, Pending, for its node to return, because its data is on that node's disk. The
budget forces the planned path instead of an abrupt failover.
</details>

<details markdown="1">
<summary>7. The same shared component carries the database shape, and each database's folder can carry fields too. If a field is in both, which wins here, and why does it matter?</summary>

The shared component is applied as a patch over each database's file, so the component wins. A copy of the field in a
database's own file changes nothing, and misleads: someone edits it, sees it in the file, and believes it changed. Keep the base
right and keep the per-database files to what is truly theirs.
</details>

## Further reading

- The operator's own documentation: [replication](https://cloudnative-pg.io/docs/current/replication),
  [failover](https://cloudnative-pg.io/docs/current/failover),
  [failure modes](https://cloudnative-pg.io/docs/current/failure_modes) and
  [Kubernetes upgrades and node drains](https://cloudnative-pg.io/docs/current/kubernetes_upgrade).
- PostgreSQL: [synchronous replication](https://www.postgresql.org/docs/current/warm-standby.html#SYNCHRONOUS-REPLICATION)
  and `synchronous_standby_names`.
- On this site: [High availability](reliability.html), and module 4 for the cluster under the databases.
