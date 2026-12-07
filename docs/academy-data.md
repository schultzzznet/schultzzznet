---
title: "Academy: Data"
tldr_what: "Module 7 of the Academy: how a Postgres database runs as three copies on three nodes under an operator, what a commit waits for, how a failover picks the new primary, and when it must refuse to."
tldr_why: "Measured, not assumed: in a split that cut the primary off with one standby, the operator promoted the other standby and lost 121-123 acknowledged rows in 3 of 3 runs; with one more check it refused in 5 of 5 and lost none."
tldr_use: "A worked model of synchronous quorum replication and quorum-checked failover that carries over to any small cluster, five failure scenarios to reason through, and a laptop exercise that breaks it on purpose."
reread: 2026-12-07
body_read: 2026-12-07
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

> **Draft, for the owner's review:** written by the assistant from the owner's learning sessions of 2026-12-03, at the owner's
> request of 2026-12-07.

### Three pieces, kept apart

A database here is the work of three pieces. None of them acts on another directly: each reads and writes one shared record.

| Piece | Where it runs | What it does |
| --- | --- | --- |
| The API server and etcd | The cluster's control plane | Hold the record of what should be and what is: the pods, their labels, the database's declared shape |
| The operator | Two pods; one is active | Watches each database object and decides which instance should be primary. It acts only by writing to the API |
| The instance manager | The first process in every database pod | Runs Postgres, reports its state, and promotes its own Postgres when it is told to and holds the lease |

**The operator** runs as two pods, but only one works at a time. The active one holds a lease; if it stops renewing it, the
other takes over. It is a control loop. For each database object it asks every instance how far it is in the write-ahead log,
compares that with what the object asks for, and writes what should change to the API: which instance should be primary, and
the labels that decide where the app's connections go. It never touches Postgres itself.

**The instance manager** is the piece inside the pod. It starts Postgres, reports how it is doing, and promotes its own Postgres
only when two things are true:

1. the record in the API names this instance as the primary, and
2. it holds the database's primary *lease*, a Kubernetes Lease object. A new primary can take the lease only once the old one
   releases it or it expires. In the home drills this wait was about 16 s of a failover.

So one decision is made in one place (the operator writes it to the API), and it takes effect in another (the instance manager
reads it and acts). The lease makes sure two instances cannot both act on it at once.

The instance manager on the primary also watches for one danger: being cut off. When it cannot reach the API, and cannot reach
one or more of the other instances, it treats itself as isolated. (That is what the code of the release we run does; older
documentation says it must reach "any" other instance.) So a primary cut off from the API with one standby still beside it
counts as isolated, because the other standby is out of reach. It then fails its own liveness probe, and Kubernetes restarts Postgres. The shutdown is a smart one: open
sessions get a short grace before they are ended. When the instance comes back, it looks at the record. If another instance was
made primary meanwhile, it comes back as a standby. If not, it is the primary again as soon as it reaches the API.

### How an app finds the primary

The app never connects to an instance by name. It connects to a Service called `<db>-rw` (here through a connection pool, which
connects to that Service in turn). The path from the label to a working connection has three steps:

1. The Service selects the pod that carries the primary label, the label the operator moves.
2. The control plane turns that selection into a list of addresses.
3. The proxy on every node reads that list and programs it locally, on that node.

So when the operator moves the label, every node's proxy follows a moment later. The other side of that: a node that is cut off
from the API keeps the last list it had, and goes on sending connections to the old primary.

### What a commit waits for

The field `number` sets what "committed" means. A commit goes like this:

```mermaid
sequenceDiagram
  participant A as App
  participant P as Primary
  participant S1 as Standby 1
  participant S2 as Standby 2
  A->>P: COMMIT
  P->>P: write the change to its own disk
  P->>S1: stream the change
  P->>S2: stream the change
  S1-->>P: on disk
  Note over P: number of confirmations reached (here 1)
  P-->>A: committed
  S2-->>P: on disk too, a little later
```

Every standby receives everything. But only `number` of them are *guaranteed* to have a commit at the moment the app hears
"committed", and the primary does not record which ones. With `method: any` and `number: 1`, the primary waits for any one of
the two standbys, whichever answers first. Count the copies at "committed": the primary's own, plus `number`, so `number + 1`.
Here that is two.

### When standbys are missing: `dataDurability`

What happens when fewer than `number` standbys are there to confirm? `dataDurability` decides.

- With `required`, commits wait. The primary will not tell the app "committed" on its own copy alone, so writes stop until a
  standby is back.
- With `preferred`, the primary goes on writing with one copy, and the promise of `number + 1` copies lapses until the standbys
  return.

We use `required`: it turns too few standbys into a wait, never into a commit that exists only once. With two standbys and
`number: 1`, one standby may be down and writes go on; only when both are gone do commits wait.

### Failover

When the primary is gone, three things happen in order:

1. The operator promotes the most advanced standby: the one furthest along in the write-ahead log.
2. The operator moves the primary label to it, so the Service and every node's proxy follow.
3. When the old primary returns, it is rewound to follow the new one; if the rewind fails, it is rebuilt from the new primary.
   The operator does not do this step: the old instance's own instance manager does, when it comes back as a standby.

The third step has a consequence worth stating plainly. Anything the old primary committed that the new one never received is
thrown away in the rewind. Usually that is nothing the app was told about: with `number: 1`, every acknowledged commit was on at
least one standby, and the operator picked the most advanced of those it could see. Commits not yet acknowledged, written on the
old primary but not yet confirmed by a standby, may be lost; the app never heard "committed" for them. The next case is where
that "usually" breaks: the operator does not see every standby.

### The split case

The network splits so that the primary and one standby are cut off together from the rest, and the operator is on the other side.
Each side sees something different:

- **Side A (the primary and one standby).** Commits still succeed: the standby on that side confirms them, which is all
  `number: 1` asks for. This goes on until the isolated primary's liveness probe fails, about a minute in, and Postgres stops.
- **Side B (the operator and the other standby).** The operator sees a primary that is lost and one standby it can reach. Without
  a quorum check, it promotes that standby.

When the split heals, the old primary cannot simply rejoin. It must be rewound to follow the new primary, or, as on the test copy
after every such run, destroyed and rebuilt from it. Either way, the commits made on side A after the cut are gone, though every
one of them was acknowledged to the app, with two copies, as promised. The standby on side B never received them, and it is now
the primary.

### The quorum check (`failoverQuorum`)

The quorum check adds one question before every promotion: can the operator be sure that the standby it is about to promote holds
every acknowledged commit? It answers by counting the standbys it can see.

Each commit is on at least `number` standbys, but nobody records which. So every standby the operator cannot see might be one of
the few holding the latest commits. To be sure, it must see enough standbys that at least one of them must be among those that
confirmed. That is **standbys − number + 1**. With two standbys and `number: 1`: 2 − 1 + 1 = 2, so it must see both. If it sees
fewer, it refuses to promote and waits.

In the split case, side B sees one standby of two, so it refuses. Side A's primary stops when its liveness probe fails. Writes stop
until the split heals. On the test copy, in 5 of 5 runs, the old primary, which holds every acknowledged commit, then carried on as
the primary. One race was not seen and is not ruled out: the other standby promoted just after the split heals. It is plausible
from the code, and 5 runs can miss it (see "Open" below).

The same rule, in a general form: *the number who must confirm a write, plus the number you must see before you trust a new
leader, must be greater than the total.* Then the two groups always overlap, and the overlap holds the latest write. etcd uses the
same rule, with a majority on both sides (module 4).

### Planned moves are not failovers

A failover is for a primary that is already gone. When a person takes a node away on purpose, for example by draining it for an
update, the primary is still there, and the path is gentler:

1. The drain tries to evict the primary's pod. A disruption budget allows no eviction of the primary, so the drain is held.
2. The operator does a **switchover**: the primary stops taking writes, a standby catches up completely, and that standby is
   promoted.
3. The old primary, now a standby, may leave, and the drain goes on.

No commit is lost, because the new primary caught up before it took over. The pause is seconds.

### Local disks

Each instance keeps its data on its own node's disk. A pod with local data cannot start on another node, so when something moves,
it is the *role* that moves (by a failover or a switchover), not the data. An instance whose node is down waits for that node. A
fresh copy on another node is made only one way: by building a new standby from the primary.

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
