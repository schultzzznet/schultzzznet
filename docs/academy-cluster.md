---
title: "Academy: The K3s cluster"
tldr_what: "Module 4 of the Academy: the machines and the objects on them. Nodes, pods, the controllers that recreate pods, embedded etcd and why it needs a majority, disruption budgets, and what node-local disks mean when a node dies."
tldr_why: "It is taught from one real six-node cluster: which pods come back on another node when a machine dies, which cannot and why, and what a planned drain does differently from a crash."
tldr_use: "A compact model of how a small Kubernetes cluster survives the loss of a machine, a set of graded questions to test it, and pointers to the modules built on it."
reread: 2026-12-07
body_read: 2026-12-07
summary:
  - "**What it is:** six machines: three servers that run the API and a member of etcd each, and also run workloads, and three workers that run workloads only."
  - "**The rule under it all:** etcd accepts a change only with a majority, two of three, so one server may be lost; with two lost the cluster keeps running what it runs but changes nothing."
  - "**What comes back where:** pods managed by a Deployment are recreated on another node after a dead node's grace period; a database instance cannot be, because its data is on that node's own disk."
  - "**Draft:** the mechanism section is a draft for the owner's review; operation, the proven record and the exercise follow."
---

# Academy 4: The K3s cluster

{% include tldr.html %}

{% include in-short.html %}

[Academy](academy.html) · module 4 of 13

## The problem it solves

A single machine running containers is simple until it dies, and then everything on it is gone until a person rebuilds it. A
cluster spreads the work over several machines and keeps a written record of what should be running, so that when a machine
dies, something notices and recreates the lost work elsewhere, without a person. This module is about what does the noticing,
what can and cannot be recreated, and what the cluster needs in order to keep making decisions at all.

## How it works

> **Draft, for the owner's review:** written by the assistant from the owner's learning sessions of 2026-12-03, at the owner's request of 2026-12-07.

A cluster rests on four ideas: machines that do the work, one shared record of what should be running, controllers that compare
that record with what is running and close the gap, and rules for when work may be taken away. This section takes the first
three in that order, follows one machine as it dies, looks at disks that cannot follow, and ends with the rules for planned
removals.

### Nodes

A node is one machine in the cluster. K3s has two kinds. A **server** runs the API server, the controllers and the scheduler,
and holds a member of etcd, the store behind the API. An **agent**, the worker, only runs pods: its kubelet asks the API what it
should run and starts it. Nothing stops a server from running pods too, and here the servers do, because three workers alone would
be too few for the workloads and for spreading a database over three machines.

### etcd and the majority

Everything the cluster knows is in etcd: every node, every pod, every Deployment, every disk claim. The API server is the only
door to it, and every other part reads and writes through that door.

etcd is a group of members that must agree. One member is the leader. A change is accepted only once a majority of the members
has written it, and a leader is elected only with a majority of votes. That one rule decides how many machines may fail:

| Members | Majority | May be lost |
|---|---|---|
| 1 | 1 | none |
| 2 | 2 | none |
| 3 | 2 | one |
| 4 | 3 | one |
| 5 | 3 | two |

Two members are worse than one. The majority of two is two, so either one stopping stops everything, and there are now two
machines that can do it. Four members tolerate one failure, the same as three, with one more machine that can fail. That is why
etcd groups have odd sizes.

The majority also settles a split. If the network breaks three members into two groups, the split is always two against one, so
exactly one side can still decide. If every member is cut off from every other, a dead switch for example, no side has a majority
and none decides. With two members, a split is one against one and decides nothing. In no case can two sides both hold a
majority, so there are never two clusters taking decisions at once.

Losing the majority does not stop what is already running. Containers keep running on their nodes. What stops is change: no pod is
rescheduled, no database fails over, and nothing from git is applied, because each of those is a write to the record and the
record accepts none.

### Pods, and what recreates them

A **pod** is one or more containers that run together on one node. A pod never moves. When its node dies, the pod is gone, and
something else must create a new one somewhere else. That something is a **controller**: a loop that reads what the record says
should exist, looks at what does exist, and acts to close the gap. Which controller owns a pod decides what happens to it.

- **Deployment, ReplicaSet, pods.** For pods that are interchangeable, such as a web service. A Deployment says "two of this
  version". For each version it makes a ReplicaSet, and the ReplicaSet keeps the count: when a pod is gone, it creates a new one,
  on whichever node the scheduler picks. On an update the Deployment scales the new ReplicaSet up and the old one down to zero; the
  old ones are kept at zero, so a rollback is only a change of which one is scaled up.
- **StatefulSet.** For pods that are not interchangeable. Each pod has a stable name and its own disk claim, which follows the
  name, not the pod. This is the usual home for databases.
- **An operator.** Our databases use neither. Their operator creates plain pods and one disk claim per instance itself, because
  it must also decide which instance is the primary, and neither of the built-in controllers knows what a primary is (module 7).

### When a node dies

Nothing in the cluster sees a machine stop. What it sees is that a message stops arriving. Every node's kubelet renews a small
record of its own, a Lease, every 10 seconds. The steps after that, in order:

```mermaid
sequenceDiagram
  participant N as Dying node (kubelet)
  participant C as Node controller
  participant E as Eviction
  participant R as ReplicaSet
  participant S as Scheduler
  participant O as Another node (kubelet)
  loop every 10 s
    N->>C: renew the node's Lease
  end
  Note over N: power lost, renewals stop
  C->>C: no renewal within the grace period (50 s)
  C->>C: mark the node not ready, taint it unreachable
  C->>C: mark its pods not ready, so services stop sending to them
  Note over E: pods tolerate the taint for 300 s by default
  E->>E: delete the pods on the node (they stay Terminating)
  R->>R: count is short, create a replacement pod
  S->>O: bind the new pod to a live node
  O->>O: pull the image, start, become ready
```

1. **Not ready.** The node controller, inside the control plane, waits for a grace period before it believes the silence: 50 s by
   default in current Kubernetes. Then it marks the node not ready, puts an *unreachable* taint on it, and marks the pods on it not
   ready, which takes them out of their services. In the five power-off drills of 2026-11-19 and 2026-11-25 the node was marked
   not ready 48 to 60 s after it went dark.
2. **The wait.** Pods are not replaced yet. Each pod tolerates the unreachable taint for a set time, 300 s, about five minutes,
   unless it says otherwise. This is deliberate: a short network blip should not reshuffle the cluster, and recreating a pod has
   its own cost. Our database operator gives its instances 30 s instead.
3. **Replaced.** When the time runs out, the pod is deleted. The kubelet that should confirm the deletion is dead, so the pod stays
   *Terminating* until its node returns. A ReplicaSet does not wait for that: it counts the pod as gone, creates a new one, the
   scheduler places it on a live node, and that node's kubelet starts it. A StatefulSet does wait. Two pods of the same name must
   never run at once, so it creates the replacement only once the old pod is really gone.
4. **Back.** When the machine returns, its kubelet finishes deleting the old pods, and the node takes new work again.

On 2026-11-25, a powered-off worker was marked not ready 50 s after it went dark. About five minutes later the replacement for a
pod it held appeared on another node, and it was ready about 6.5 minutes after the loss.

**What carries the service meanwhile** is the other replicas, on other nodes. That is why every service here that matters runs two
or more. Until the node is marked not ready, though, its pods still count as ready. For those 50 s or so, a share of the requests
can still go to a pod that no longer answers. A power-off drill on 2026-11-19 found exactly that for the cluster's name service:
lookups on the other nodes stalled for 51 s. The name service now runs on every node and each node asks its own, and when the
same drill ran again on 2026-11-25, no lookup on another node failed or took over 1 s.

### Disks that stay on their node

Storage here is node-local. A disk claim is bound to a folder on one node's own disk, and the volume records that node. A pod with
such a claim can be scheduled on that node only. If the node is dead, the pod waits. It cannot run anywhere else, because its data
is not anywhere else.

So redundancy for data does not come from a disk that follows the pod. It comes from several copies on several nodes, each kept
by an instance on its own disk (module 7). When a node with a database instance dies, the database carries on with the copies on
the other nodes, and the lost instance waits for its node to come back.

### Planned removals: disruption budgets

A crash gives no warning. Maintenance does: before work on a machine, it is *drained*. A drain first marks the node so that nothing
new is placed on it, then asks the API to evict all its pods, each one on its own request.

A **disruption budget** is a rule that eviction honours: "at least one of these must stay", or "at most one may be away". If an
eviction would break the rule, the API refuses that one, and the drain tries it again a few seconds later while the others go
ahead. A budget only covers these planned evictions. A crash breaks it freely, because nobody asked.

A budget that allows no eviction at all holds the drain until something else moves the work first. Our databases' primaries
have such a budget. On 2026-11-17, a drain of the node holding a primary began; the first eviction of the primary's pod was
refused, and the drain kept retrying it. The database operator then switched the primary role to a standby on another node, the
old primary's pod, now a standby, was evicted, and the drain finished 11.2 s after it started. The role moved; the data stayed on
the node, so the evicted pod waited, Pending, until the node was uncordoned, and then ran there again.

## Our shape

- **Three servers** with embedded etcd, reached through one virtual address for the API, and **three workers**. Workloads run on
  all six.
- Every service that matters runs **at least two replicas**, meant to sit on different nodes (for the ingress this is only a
  preference today, so both pods may share one), with a disruption budget that keeps at least one.
- Databases: three instances on three different nodes (module 7); their pools: two.
- Storage: node-local disks.

## How we operate it

> To write: upgrades node by node (servers first, one at a time, each back and ready before the next); drains and what holds
> them; the power-off drills and their referees.

## Proven and not proven

> To write, from the dated drill records: what a machine's power-off did to the services and the databases, and what is open.

## Try it yourself

> To write: a kind cluster with three control-plane nodes, a Deployment of two replicas, and a node container stopped: watch the
> node go not ready, the grace period pass, and the replacement pod appear; then stop a second control-plane node and try to
> change anything.

## Check yourself

<details markdown="1">
<summary>1. Three etcd members. How many servers can be lost before the API stops accepting changes? And with two members?</summary>

Three: one may be lost (two of three is a majority). Two: none, because a majority of two is two, and with one gone every
decision is a 1-1 stalemate. Two members are worse than one: twice the machines that can stop it.
</details>

<details markdown="1">
<summary>2. A worker holding a database primary, one of the login service's two replicas, a connection pool's pod and one of the operator's two pods loses power. What comes back on another node, and what cannot?</summary>

The login service stays up on its other replica; its lost pod, the pool's pod and the operator's pod are recreated elsewhere
by their ReplicaSets, after the grace period of about five minutes. If the lost operator pod held the lease, the other one takes
it over first. The database promotes a standby (a role move, about a minute). The lost database instance cannot come back
elsewhere: its data is on that node's disk. It waits for the node, then rejoins as a standby.
</details>

<details markdown="1">
<summary>3. One server dies, and it held a standby of two different databases. What is each database, and the cluster, now one failure away from?</summary>

The cluster: two of three etcd members are left, a majority, so it works; one more server lost and it can change nothing. Each
database: one standby left, enough for writes, but the next loss of its primary is a refusal until an instance returns. Nothing
heals by itself while the node is away: the instances wait for their disks.
</details>

<details markdown="1">
<summary>4. You drain a node that holds a database primary, whose disruption budget allows no eviction. What happens?</summary>

The drain is held; the database operator switches the primary role over to a standby first, then the old primary, now a standby,
is evicted and waits, Pending, for its node to return. The role moves; the pod and its data do not.
</details>

## Further reading

- Kubernetes: [nodes](https://kubernetes.io/docs/concepts/architecture/nodes/),
  [workloads](https://kubernetes.io/docs/concepts/workloads/),
  [disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/).
- etcd: [failure modes and the majority](https://etcd.io/docs/latest/op-guide/failures/).
- K3s: [high availability with embedded etcd](https://docs.k3s.io/datastore/ha-embedded).
- On this site: module 7 for the databases on top of this.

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
