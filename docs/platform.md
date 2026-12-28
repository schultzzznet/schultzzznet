---
title: How the platform builds and ships things
tldr_what: "How a change gets from a pull request into the running cluster, and every machine around it: required checks, a signed artifact built from main, Flux pulling it, admission checking every image, the CI builders, the entrance, and how each machine is managed."
tldr_why: "The cluster pulls; nothing pushes into it. The pipeline holds no cluster credential, yet a merge is live within minutes, and the cluster checks the signature first. The page also names the gaps: hosts still pushed from one workstation, nodes nobody patches yet."
tldr_use: "A worked pull-based delivery chain to compare with your own, a role-level map of a small estate with how each machine is managed, the contract an app must meet, and a split between hosted runners for keys and a throwaway VM per job at home."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**How a change arrives:** pull request, three required checks (since 2026-12-10), squash merge, a signed artifact built from main (since 2026-12-08). Flux, inside the cluster, looks for a new one every 2 minutes and checks its signature before applying it (since 2026-12-13). The pipeline holds no cluster credential."
  - "**Every machine, by role ([below](#every-machine-in-the-estate-and-how-it-is-managed)):** six cluster nodes, four CI builders, an edge and a referee, an always-on Mac for backups and the local AI, the operator workstation, two NAS, a DNS box and an embedded build host. The cluster is pulled; the hosts are pushed from one workstation, on a closed list with end dates."
  - "**CI:** every pull request job runs at home, one throwaway VM per job with no secret in it; jobs that hold a key stay on hosted runners. With an image mirror and a package cache since 2026-12-11, the median time of the main trial-cluster gate fell from 35.8 to 21.0 minutes."
  - "**The entrance:** Loc8, Talk and Warn are served over HTTPS, at home and away, to the owner's own devices only (all three since 2026-12-26). Nothing is open to the public."
  - "**Open:** nothing patches or reboots the nodes; node access is a known gap being worked on (no login: decided 2026-12-12, not built); a new pod is outside default-deny for 1 to 3 s (2026-11-10)."
---
{% assign st = site.data.stats %}

# The delivery chain

{% include tldr.html %}

{% include in-short.html %}

An app does not have to live in the platform's repository to run on it. It meets a contract, and the platform checks that
contract instead of trusting it. This page shows the way from a pull request to a running app, and every machine in the
estate: all the machines and services we run at home.

Status words: **proven** (a record or a live check shows it), **built** (in place, not proven), **planned**, **open**.
Measured counts are on the [status page](status.html). V1.0's delivery chain is on
[History](history.html#v10-delivery-the-satellite-and-the-old-chain).

---

## The whole stack in one picture

*Redrawn 2026-12-14. Since then Loc8 and Talk have gone live at home, and the entrance is in use.*

<a href="assets/diagrams/stack.pdf"><img src="assets/diagrams/stack.png" alt="The home site as one stack: clients, entry, apps, platform services, the Kubernetes core, six nodes, host OS and hardware on the left; GitHub, CI on home runners, backups, how each layer changes (pull, push, by hand) and node logins in the middle; every machine beside the cluster and the security and supply chain on the right" width="1679" loading="lazy" style="max-width:100%;height:auto"></a>

[The PDF](assets/diagrams/stack.pdf) zooms and prints; the source is [stack.tex](assets/diagrams/stack.tex). The right-hand
column shows how each layer changes:

- **Pull:** Flux, inside the cluster, pulls the apps, the entry and the platform services.
- **Push, by a person:** a bootstrap script for Flux itself, and Ansible for K3s, the nodes and the host OS.
- **By hand:** the OS install and the cables.

The colours count copies: **green** is more than one copy, spread over nodes; **orange** is a single copy; **dashed** is
planned; **dotted** was wanted when the picture was drawn (replicated storage was dropped on 2026-11-26). Green is not the same as proven by a drill: see
[Reliability](reliability.html).

**The design booklet** ([PDF, 22 A3 pages](assets/booklet/design.pdf), [source](assets/booklet/design.tex)) explains the
picture: the intended end state, the single points of failure, 27 failure scenarios, and 31 core decisions with what was not
chosen. Its parts 3 to 8 are as read on 2026-11-21, the rest on 2026-12-14. Where it disagrees with this page, this page wins.

---

## Why the cluster pulls

The house sits behind carrier-grade NAT, so GitHub's cloud has no way in to push a deploy. V1.0 answered that by running
every job on my own machines. The new cluster turns it around: it reaches out and fetches what to run, on a timer. The
pipeline needs no route into the house and holds no cluster credential. Proven in use since 2026-11-10.

---

## How a change reaches the cluster

```mermaid
flowchart LR
  GH["GitHub<br/>triggers and checks"]
  subgraph CI["CI"]
    V["fresh VM per job at home<br/>every pull request job<br/>no secret in it"]
    H["hosted runners<br/>on main: anything<br/>that holds a key"]
  end
  REG[("registry<br/>signed images,<br/>signed artifact")]
  subgraph CL["Cluster, behind NAT"]
    F["Flux pulls<br/>every 2 minutes,<br/>checks the signature"]
    A{"admission"}
    T["tenant namespaces"]
  end
  GH -->|pull request| V
  GH -->|merge to main| H
  H --> REG
  F --> REG
  F --> A
  A --> T
```

1. **A pull request with three required checks:** the main check, the objectives line (which goal the change serves) and
   `ci-gate`, which sums up the others.
2. **A squash merge into main.**
3. **A publish job on main** builds the artifact with the manifests, signs it by digest, and pushes it to the registry.
4. **Flux** looks for a new artifact every 2 minutes, checks its signature, and applies it. Each unit (a Kustomization;
   {{ st.reconciler.kustomizations }} on {{ st.generated_at | date: "%Y-%m-%d" }}) is applied again every 5 minutes, with pruning on.

There is no deploy job. Workloads are named by content, a digest, not by a tag that could quietly change. What the signature
does not close: the key is reachable from main, so whoever can merge to main decides what the cluster runs. Further hardening
is a known gap being worked on.

**Decided 2026-12-10, partly built:** the live site is to move only to a commit on which every gate is green. The reasons and
the design are in [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk).

**Hand patches do not stay.** A quota patched by hand on 2026-11-10 was put back by Flux within minutes. "Git is the only way
in" is now enforced by a controller, not by a daily diff.

**Secrets** are encrypted units, one per namespace. A single unit deadlocked the first bring-up: it had to exist before the
thing that decrypts it.

**Charts.** Flux has also owned the four Helm releases since 2026-12-01: ingress, certificates, the database operator and
admission. Flux's own version is still pushed by the script (open).

---

## The contract an application must meet

The platform gives an app a namespace of its own (a tenant), the registry, signing, ingress, storage, sign-in and tracing. The app
brings an image and a manifest. A checker tests the manifest before a merge; the namespace and admission refuse the rest.

| Rule | What it does | Status |
|---|---|---|
| Pod Security `restricted` | Refuses a container that runs as root or asks for privilege | built, applied. Since 2026-11-21 admission also refuses what breaks a baseline pod policy |
| Default-deny network policy | Nothing in or out but DNS, traffic inside the namespace, and outbound 443 with the tracing port. Anything else is written per app | steady state proven live 2026-11-10; **fails for about 1 to 3 s after a pod starts** (same probe, not run again; open). Ingress from outside and DNS limits not tested |
| Quota and default limits | Each tenant has a ceiling and defaults per container | built, applied |
| Limits, probes, budgets | The checker fails a manifest without them | built, checked in CI |
| Image signature | An image of ours must carry the CI signature | proven live 2026-11-20: an unsigned image refused, the signed one admitted (dry runs). Covers all seven images of ours that run there (2026-12-28) |
| Vendor images | A closed list, each pinned by digest | an off-list image was refused live on 2026-11-10 |

**Vendor images are an open gap against our own rule.** The rule says images are admitted by signature. Vendor images pass
because a reviewer put their digest on a list. That trusts the digest on a reviewed pull request, nothing more. Nor is it
proven that the checker and admission agree on every case.

One lesson from V1.0 still sets a rule: a contract defines the floor for everything built on it, and what it leaves out is a
permission.

---

## The gate

- **A kind gate for a change that touches an app or the platform under it:** a trial run on a throwaway local cluster with the
  same namespace rules and admission. For Warn it includes contract fuzzing against the app's OpenAPI description.
- **`ci-gate`, the check that sums up the others, is required on main since 2026-12-10.** It waited until then because of a
  test on 2026-11-10: a red result from a cancelled run won over a green one, and the pull request stayed blocked 28 minutes
  after a green run existed. A change to Loc8 or Talk also waits for that app's kind gate.

---

## Where CI runs

- **Every pull request job runs at home since 2026-11-12**, one throwaway VM per job with no secret in it, after November's
  included hosted minutes and a $20 limit ran out. How it works: [Academy: CI at home](academy-ci.html).
- **Jobs that hold a key stay on hosted runners:** on main, the image build, the signing and the publish. A check fails a
  workflow that sends them anywhere else.
- **Four builder hosts since 2026-12-10**, each running one job VM at a time. Two 2013 all-in-one desktops take every job and
  are asked first; a 2014 laptop and a 2014 desktop take the small ones. The desktop sleeps when idle and is woken when a job
  waits (**built**, not proven).
- **The job VM's only ways out** are an allow-list proxy and an allow-list DNS; it has no route to the home network. Proven by
  breaking it on purpose on 2026-11-09, on the earlier host OS; no record shows the same test on today's hosts.
- **Caches since 2026-12-11:** an image mirror and a package cache on the two gate hosts. The kind gate's median fell from 35.8
  minutes (138 passed jobs, 3 to 10 December) to 21.0 (23 jobs, 11 to 16 December). Several changes landed within hours, so the
  gain is not the caches' alone.
- **The first proofs (2026-11-10):** about 33 minutes at home against 24 to 27 hosted. The case was saved hosted minutes, not
  speed; a hosted gate costs roughly $0.15 (an estimate).
- **Liveness:** a probe on the always-on Mac checks the runner controllers every two minutes.

---

## Every machine in the estate, and how it is managed

*Roles only: no machine names, addresses or places. Read 2026-12-13; rows that changed were corrected on 2026-12-28.* The
private map is generated from registers in git, and a hook fails when it is out of step. What cannot be declared (the router,
the NAS, the wiring) is kept as a dated capture, valid for six months.

| Machine, by role | What it does | How it is managed | State |
|---|---|---|---|
| **Six cluster nodes** | All six are retired laptops. Three business laptops run the control plane, etcd and workloads; three older laptops run workloads. One of these is the target for fault injection | Operating system and K3s by playbook, pushed from the operator workstation; everything inside the cluster pulled by Flux | **live**, all on the same Ubuntu LTS and K3s release. Nothing patches the operating system or reboots the nodes yet: a reboot coordinator is picked and not installed (**planned**). Scheduled fault injection on the live site is **planned**; it runs on throwaway clusters only. Decided 2026-12-11: the newest Ubuntu LTS on every machine and VM we install, the CI job VM first (**decided, not built**; the nodes still run the previous LTS) |
| **Four CI builders** | One job VM at a time each (above) | Playbooks pushed from the operator workstation | **live** |
| **The edge** (a small single-board computer) | The only public entrance: the public tunnel goes to a proxy, which goes to the cluster's ingress | Only the proxy's configuration comes from git; the rest is as V1.0 left it | **live**: carries Loc8 (since 2026-12-17), Talk (2026-12-22) and Warn (2026-12-26) to the owner's own devices; from the internet every path answers 404 |
| **The referee** (a small single-board computer) | Kept off the private network. Every night it runs the public attack cases through the tunnel | Its schedule comes from git; its old outside prober is as V1.0 left it | **live**; a daily guard reads its result and reports a failed or missed night in the chat channel |
| **The always-on Mac** | The backup store (copy 1 of the database backups, and the second copy of the rover release files); the local model for the operations agent; the model router in front of the local model and one small hosted model; the read-only operations agent; the runner liveness alert; the wake-up for the sleeping builder; the camera recorder | The agent, the model, the alert script and the wake-up by playbooks pushed from the workstation; the backup store, its container VM and the camera recorder by hand | backup store **proven** by restores on 2026-11-10 and 2026-11-15; agent read-only **live** since 2026-11-25; router **live** since 2026-12-07 (the hosted second answer only on the owner's click); an alert when the agent can no longer read the cluster, **live** since 2026-12-14; the daily live guards **live**, their missed-run alarm seen firing on time and clearing on 2026-12-14. Details: [the operations agent](aiops.html#the-ai-brain-on-the-new-platform-december-2026) |
| **The operator workstation** | Every play and every cluster command runs from here | By hand (a written exception); its own backup and the hourly copy of the secrets to a password manager come from git since 2026-12-28 | **live**; a single seat, a known single point |
| **The owner's laptop** | The mobile operator seat | Only its VPN watchdog from git | **live** |
| **The house NAS** | Pulls copy 2 of the database backups every hour, with a read-only key. Since 2026-12-28 it keeps 7 days of Loc8's and Talk's; Warn's and the login service's it keeps for good. It sends copy 3 outside the house every hour, since 2026-11-17; no restore from that copy has been tried. Also holds an older V1.0 share | Only the pull script from git; the shares and the schedule by hand | **live**; the older share is a known gap being worked on |
| **A second NAS at another site** | Not part of the backup chain | Unmanaged | not used for backups |
| **The DNS box** (a home-automation single-board computer) | The house's only DNS, with the wildcard for the home names | By hand, in its own web console; no backup or restore record | **live**; an accepted single point until the first launch gate |
| **The embedded build host** (a single-board computer) | Builds the [embedded images](yocto.html) and signs them | Partly by playbook since 2026-11-26; the build folders and the build hash server by hand | **live**; its disk filled twice (2026-11-26 and 2026-11-29), a free-space alert is owed and nothing scrapes it. The keys' restore was never tried |
| **The embedded devices** (the rover test rig, a small board) | Run the [embedded image](yocto.html) with signed A/B updates | Updated over the air from the build host; they no longer report to the platform (V1.0's heartbeat target retired 2026-11-10) | **live** on the bench; removing the old heartbeat target from the image is decided, not built |
| **Router, switches, internet line, mains** | The network and power | Not managed; captured, not declared | one feed, no UPS: accepted single points |
| **The VPN account** | The private network between the machines, and the public tunnel | Nothing in git declares it; its access rules and the tunnel setting live only in the account | **live**; undeclared settings are a known gap |

**Pull and push, honestly.** The target is that every change reaches every machine by pull. Today only the cluster pulls. The
hosts are pushed from the operator workstation by playbook. Each push path is on a closed list in git, and a check fails on
any play or script that is not on it. The rule: *never replace anything pull, and only trivial things in a push.* The pushes to
the nodes, the builders, the embedded build host and the always-on Mac are allowed until 2027-03-31; the edge and the referee
are up for review on 2027-01-31. A pull timer on each host is decided and not built: it needs a deploy key and an identity per host.

```mermaid
flowchart LR
  GIT[("git, main branch<br/>signed artifact")]
  WS["Operator workstation<br/>runs the playbooks"]
  subgraph CL["Six cluster nodes"]
    FLUX["Flux inside the cluster<br/>PULLS and checks the<br/>signature (live)"]
    OS["Node OS and K3s"]
  end
  HOSTS["CI builders, edge, referee,<br/>always-on Mac, build host"]
  ALERT["Chat channel"]
  GIT -->|pull| FLUX
  WS -->|"push by playbook, closed list<br/>(allowed until 2027-03-31)"| OS
  WS -->|push by playbook| HOSTS
  GIT -.->|"pull timer per host<br/>(decided, not built)"| HOSTS
  OS -.->|"every login<br/>(decided, not built)"| ALERT
```

Solid lines run today; dashed lines are decided and not built.

**Who may log in to a node.** Decided on 2026-12-12, **not built**: no interactive login, one Ansible key for the plays, one
offline emergency key, and every login reported to the chat channel. Until then node access is a known gap being worked on.
The reasons are on [Choices](choices.html#node-access-no-login-two-keys-an-alert-on-every-login). The machines outside the
cluster are hardened first.

---

## The public entrance: private first, public later

**Today (2026-12-28).** Loc8 (since 2026-12-17), Talk (2026-12-22) and Warn (2026-12-26) are served over HTTPS, at home and
away, to the owner's own devices only. Three things keep others out: the device must be on the owner's private network, the app asks
for a sign-in, and the sign-in has a second step. From the internet every path answers 404; a machine kept off the private network checks that over the internet every night.

**Later.** The same entrance opens to others only after end-to-end encryption in Talk, written terms and the [launch gates](saas.html), the list
that must be done before a stranger signs up.
The public name comes from the VPN service; there is no domain of our own.

**Known gap.** The tunnel setting and the access rules of the private network are not declared in git.

---

## Dependency updates

Renovate proposes updates every night. It waits 3 days after a release, 14 for a major. Patches and digests merge themselves
once every check is green, and so do minor updates of the apps' Java libraries. Everything else waits for the owner's tick.
Security tools and the admission and signing engines wait 14 days and always need the owner. At most 3 of its pull requests are open at once.

The first update merged itself on 2026-12-08, an app patch. The first rebuilt image did so on 2026-12-28; until then a fault
held them all ([lesson 20](lessons.html#20-a-rule-that-was-on-and-never-acted)). More: [how an update gets in](update.html).

---

## Supply chain

The full chain, with the state of every link, is on
[DevSecOps](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13). In short: our own images are scanned before the push,
signed, and carry a list of their parts (an SBOM) and a statement of how they were built. A check of vendors' own signatures only reports, for the four that
sign. Every running image is scanned again daily since 2026-12-15, and a failed scan alerts the chat channel.

**A scanner only matches what it can identify.** An SBOM whose components carry only generic identifiers gives zero findings
even when real vulnerabilities exist. "Zero findings" and "nothing was evaluated" look the same on a dashboard. We learned
that on the [embedded side](yocto.html).

---

## Read next

- **[DevSecOps, end to end](devsecops.html)**: every gate from commit to running pod, and what each proves.
- **[High availability, audited](reliability.html)**: what survives losing a machine, and what does not.
- **[The operations agent](aiops.html)**: a read-only agent outside the cluster, its alerts and the daily live guards.
- **[The embedded side](yocto.html)**: from zero findings to a hundred raw matches on one image.

---

<sub>Machines, addresses, hostnames and topology are deliberately absent. This page was
written for publication, not scrubbed after the fact.</sub>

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
