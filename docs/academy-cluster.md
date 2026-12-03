---
title: "Academy: The K3s cluster"
tldr_what: "Module 4 of the Academy: the machines and the objects on them. Nodes, pods, the controllers that recreate pods, embedded etcd and why it needs a majority, disruption budgets, and what node-local disks mean when a node dies."
tldr_why: "It is taught from one real six-node cluster: which pods come back on another node when a machine dies, which cannot and why, and what a planned drain does differently from a crash."
tldr_use: "A compact model of how a small Kubernetes cluster survives the loss of a machine, a set of graded questions to test it, and pointers to the modules built on it."
reread: 2026-12-03
body_read: 2026-12-03
summary:
  - "**What it is:** six machines: three servers that run the API and a member of etcd each, and also run workloads, and three workers that run workloads only."
  - "**The rule under it all:** etcd accepts a change only with a majority, two of three, so one server may be lost; with two lost the cluster keeps running what it runs but changes nothing."
  - "**What comes back where:** pods managed by a Deployment are recreated on another node after a dead node's grace period; a database instance cannot be, because its data is on that node's own disk."
  - "**Draft:** the mechanism section is being written by the owner; operation, the proven record and the exercise follow."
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

> **Draft: the owner writes this section.** The notes below are the material from the sessions it comes from; they become prose
> in the owner's words.

1. **Nodes.** A node is a machine in the cluster. A *server* runs the API server and a member of etcd; an *agent* (worker) only
   runs pods. Here the servers run workloads too.
2. **etcd and the majority.** etcd holds the cluster's state. It accepts a change only when a majority of its members confirm it,
   and elects a leader only with a majority of votes. Three members: a majority is two, so one may be lost. Two members: a
   majority is two, so none may be lost: worse than one. With three members, a split into two groups always ends 2-1, so one
   side can decide; if every member is cut off from the others (a dead switch, say), no side can. With two, a 1-1 split decides
   nothing. At most one side can ever hold a majority, so there are never two clusters deciding. That is why etcd clusters have
   odd sizes: four members still tolerate only one failure, the same as three, with one more machine that can fail. Without a majority,
   running pods keep running, but nothing changes: no rescheduling, no database failover, no GitOps apply.
3. **Pods.** One or more containers that run together on one node. A pod never moves; when its node dies, the pod is gone, and a
   controller must create a new one.
4. **The controllers that recreate pods.**
   - **Deployment → ReplicaSet → pods**: for interchangeable pods. A Deployment says "two of this version"; it makes a ReplicaSet
     per version (old ones are kept at zero for rollback); the ReplicaSet keeps the count, on any node.
   - **StatefulSet**: pods with stable names and their own disks, the usual answer for databases.
   - **An operator**: our databases use neither; their operator creates plain pods and one disk claim each itself, because it
     must also decide which instance is the primary (module 7).
5. **A dead node.** The control plane marks it not ready after a short grace period; pods on it are replaced only after a longer
   one (by default about five minutes), so a short network blip does not reshuffle the cluster. Replicas on other nodes carry the
   service meanwhile, which is why the services here run two or more.
6. **Disks on the node.** Storage here is node-local: a disk claim is a folder on one node's disk. A pod with such a claim can only
   run on that node. Redundancy for data therefore comes from copies on several nodes (module 7), not from a disk that follows the
   pod.
7. **Disruption budgets.** Rules for *planned* removals (a drain before maintenance), not for crashes: "at least one must stay".
   A budget that allows zero evictions holds the drain until something else moves the work first.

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
