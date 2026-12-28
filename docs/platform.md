---
title: How the platform builds and ships things
tldr_what: "How a change gets from a pull request into the running cluster, and every machine around it: required checks, an artifact built from main, Flux pulling it, admission checking every image, the CI builders, the edge, the backup and AI host, and how each machine is managed."
tldr_why: "The cluster pulls; nothing pushes into it. The pipeline holds no cluster credential and there is no inbound path, yet a merge is live within minutes, and the cluster checks the signature first. The page also names the gaps: hosts still pushed from one workstation, nothing published."
tldr_use: "A worked pull-based delivery chain to compare with your own, a role-level map of a small estate with how each machine is managed, the contract an app must meet, and a split between hosted runners for keys and a throwaway VM per job at home."
reread: 2026-12-14
body_read: 2026-12-14
summary:
  - "**How a change arrives (proven 2026-11-10/11):** pull request, three required checks (since 2026-12-10), squash merge, a publish step builds and signs an artifact from main (since 2026-12-08), and Flux on the cluster pulls it every 2 minutes and checks its signature before applying it (since 2026-12-13). No inbound path; the pipeline holds no cluster credential."
  - "**Every machine, by role ([below](#every-machine-in-the-estate-and-how-it-is-managed), read 2026-12-13):** six cluster nodes, four CI builders, an edge and a referee, an always-on Mac for backups and the local AI, the operator workstation, two NAS, a DNS box and an embedded build host. The cluster is pulled; the hosts are pushed from one workstation, on a closed list with end dates."
  - "**Where CI runs:** every pull request job at home since 2026-11-12, one fresh VM per job with no secret, on four builder hosts since 2026-12-10, with an image mirror and a package cache since 2026-12-11 (the kind gate's median fell from 35.8 to 21.0 minutes). Jobs that hold a key run hosted. [Academy: CI at home](academy-ci.html)."
  - "**Public entrance:** an edge configured from git since 2026-11-25 publishes nothing. The plan is a private name for the owner's devices first, a public tunnel only when someone else uses an app (decided, not built)."
  - "**Open:** nothing patches or reboots the nodes; node access is a known gap being worked on (no login decided 2026-12-12, accepted 2026-12-13, not built); nothing is published; a new pod is outside default-deny for 1 to 3 s (2026-11-10)."
---

# The delivery chain

{% include tldr.html %}

{% include in-short.html %}

An application does not have to live in the platform's repository to run on it. It meets a
contract, and the platform checks that contract instead of trusting it. This page was first written
on 2026-11-11, about 13 hours after a new cluster was brought up on 2026-11-10 and 2026-11-11 to
replace the one torn down. It was read in full again on 2026-11-26, when the cluster was 16 days old, and on
2026-12-13 and 14, when the machines around the cluster were added; each section says which date it describes. Every claim carries a date and a status: **proven** (a
record or a live check shows it), **built** (in place, not proven), **planned** or **open**. V1.0's delivery chain moved to
[History](history.html#v10-delivery-the-satellite-and-the-old-chain) on 2026-12-13; this page is about V2.0. Measured counts for the new cluster are on the [generated stats](status.md)
page as that page's measurement catches up; anything not measured there is "not measured yet" here too.

---

## The whole stack in one picture

*New platform, state on 2026-11-21: the counts were read from the live cluster that day.*

Every layer of the home site in one picture, from the hardware up to the apps. GitHub sits above all of it. The right-hand
column shows how each layer changes:

- **Pull:** Flux, inside the cluster, pulls the apps, the entry and the platform services.
- **Push, by a person:** I run a bootstrap script for Flux itself, and Ansible for K3s, the nodes and the host OS. The four Helm
  releases moved from that script to Flux on 2026-11-30 and 2026-12-01.
- **By hand:** the OS install and the cables.

The colours count copies:

- **green:** more than one copy runs, spread over nodes;
- **orange:** one copy, a single point;
- **dashed:** planned, not built;
- **dotted:** wanted, not designed yet (Rook-Ceph).

Green is not the same as proven by a drill. A simulation of the third power-off drill showed that losing a node that
carries the ingress or a database pooler fails about half of the requests for about 45 seconds, and a few more up to
about 90 seconds. That fix is open, and on 2026-11-26 the live drill had not run: only worker machines had been powered
off. Only the app's own images are signed; every other image must be pinned by digest to a listed vendor. The picture
was first drawn in pencil and redrawn in TikZ.

<a href="assets/diagrams/stack.pdf"><img src="assets/diagrams/stack.png" alt="The home site as one stack: clients, entry, apps, platform services, the Kubernetes core, six nodes, host OS and hardware on the left; GitHub, CI on home runners, backups, how each layer changes (pull, push, by hand) and node logins in the middle; every machine beside the cluster and the security and supply chain on the right" width="1679" loading="lazy" style="max-width:100%;height:auto"></a>

[The PDF](assets/diagrams/stack.pdf) zooms and prints; the source is [stack.tex](assets/diagrams/stack.tex).

**Redrawn on 2026-12-14** from the private repository (no live read). New since the picture of 2026-11-21: the apps
(the pipe view live, Loc8 on a test cluster, Talk and Warn's web page as designs), the signed delivery artifact that
Flux checks before it applies anything, Renovate acting, Flux's helm controller owning the four operators, four CI
builders with their caches, the decided no-login rule, and two panels on the right: every machine beside the cluster
by role (detail in [the table below](#every-machine-in-the-estate-and-how-it-is-managed)), and the security and
supply chain from the commit to the public listing, each item in the colour of its state (detail on
[DevSecOps](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13)).

### The design booklet

*The public edition of my private design booklet: state on 2026-11-21, brought up to date on 2026-12-14 in its new
parts. Parts 2 and 2a to 2e (every machine, how a change arrives, the apps, the supply chain, logins and pull against
push), 9 (the side projects) and 10 (V1.0 as history) are new or redrawn; parts 3 to 8 are as read on 2026-11-21, with
dated updates where a fact changed. Where the PDF and this page disagree, this page and
[DevSecOps](devsecops.html) win.*

The picture shows the stack; the [design booklet](assets/booklet/design.pdf) (PDF, 22 A3 landscape pages) explains it. It holds
this picture, the intended end state drawn the same way, every row of the single-points register with its decision, 27 failure
scenarios with what a user would notice and whether each is proven live, only simulated or not proven at all, the 31 core
decisions with what was not chosen and the cost accepted, the safety net of checks, scans, signing, patching and drills, and
the open items ordered by risk. The public edition keeps the reasoning and every proven or not-proven status; it leaves out
machine names, addresses, versions and the detail of open security gaps, which it names only as known gaps being worked on.
The source is [design.tex](assets/booklet/design.tex).

---

## Why the cluster pulls

*History, kept because the reasoning still holds. Written 2026-08 to 2026-10, on V1.0.*

The house internet connection is behind carrier-grade NAT: no port forward, and no inbound
path for GitHub to reach the image registry or the Kubernetes API server. So a build running in
GitHub's cloud cannot push a deploy to the cluster. On V1.0 that was answered by
running every job on my own machines. A billing gap ended the cloud half in August 2026 (hosted jobs
were refused from 2026-08-15 because the account had no payment method), and by 2026-08-26 the last
hosted job had moved to a self-hosted runner. The CGNAT story was true; the billing gap is what made it total.

**That reasoning is exactly why the new cluster pulls.** If nothing can reach in, the cluster reaches
out: it fetches what to run from the registry on a timer. The pipeline therefore needs no route into
the house and holds no cluster credential. Proven in use 2026-11-10/11.

---

## How a change reaches the cluster

*New platform, state on 2026-11-11; the CI box in the picture is that day's (since 2026-11-12 every pull request job runs at home, see [Where CI runs](#where-ci-runs)). V1.0's staged plan is on [History](history.html#v10s-four-stages-to-2026-11-10).*

```mermaid
flowchart LR
  GH["GitHub<br/>triggers and checks"]
  subgraph CI["CI"]
    H["hosted runners<br/>anything that holds a key"]
    V["fresh VM per job at home<br/>heavy jobs with no secret<br/>hosted fallback via a watchdog"]
  end
  PUB["publish workflow<br/>on main: builds an OCI artifact"]
  REG[("registry")]
  subgraph CL["Cluster, behind NAT"]
    F["Flux pulls<br/>every 2 minutes<br/>no inbound path"]
    K["Kustomizations"]
    T["tenant namespaces"]
    A{"admission"}
  end
  GH --> H
  GH --> V
  H --> PUB
  PUB --> REG
  F --> REG
  F --> K
  K --> A
  A --> T
```

Images are built in CI, signed there with a key only the main branch can use, pushed to the
registry and pulled from it; admission checks them when a pod is created. The pipeline holds no
credential for the cluster.

**The path (proven 2026-11-10/11).**

1. A pull request, with required checks.
2. A squash merge into main.
3. A publish workflow builds an artifact from main and pushes it to the registry.
4. Flux on the cluster polls the source every 2 minutes; each Kustomization re-applies every 5 minutes, with pruning on. The live count of Kustomizations and their state is on the [status page](status.md); a number written here would go stale.

**Next for this path (decided 2026-12-10, partly built).** Since 2026-12-10 three checks are required on main: the main check, the objectives line and the aggregate `ci-gate`; strict up-to-date is off since 2026-12-09. Every check runs on every pull request, and the app tests, image scan and manifest render are to become required; the heavier kind gates (trial runs on a throwaway local cluster) run before the merge only for the area a change touches, and in full on the newest main commit after it; and the live site moves only to a main commit on which every gate is green. The measured reasons and the design are in [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk).

**Hand patches do not stay (seen live 2026-11-10).** When a tenant's quota was patched by hand, Flux
put it back within minutes. That is the old rule, "git is the only way in", now enforced by a
controller instead of a daily diff.

**Secrets** are per-namespace encrypted units, split out after the first bring-up deadlocked on
a single secrets unit that had to exist before the thing that decrypts it (built, applied 2026-11-10; the
deadlock itself was recorded on the day).

**The open items of 2026-11-11, and what became of them (read 2026-12-14):**

- **The artifact was unsigned (2026-11-11). It is signed and checked now (read 2026-12-14).** Since 2026-12-08 the
  publish step signs the artifact by digest with the CI key before the tag moves. Since 2026-12-13 Flux on the home site
  checks that signature before it applies anything, and reported the source as verified that day. What this does not
  close: the key is reachable from main, so whoever can merge to main still decides what the cluster runs. Further
  hardening is a known gap being worked on.
- **Helm-chart software was not reconciled.** Operators, ingress, the admission engine, certificate
  management and the database operator were installed by the bootstrap script (read 2026-11-11 and again 2026-11-26). *Update 2026-12-04:* no longer true. Flux's helm controller
  adopted the ingress controller and certificate management on 2026-11-30, the database operator the same day and the admission engine on 2026-12-01; 4 of 4 Ready on the [status page](status.html). *Update 2026-12-14:* the controller that hands out load-balancer
  addresses had two writers, the host layer and Flux; since 2026-12-14 Flux is its one writer. Flux's own version is
  still pushed by the script. Open for that part only.
- **Default-deny has a gap at pod start (probed live 2026-11-10, recorded as a failed probe).** For about 1 to 3 seconds after a pod starts, its egress and ingress are open; after that the rules hold. Not tested: egress from the first packet under another engine, ingress from outside the cluster, DNS limits. The probe had not been run again by 2026-11-26. Open.
- **Keycloak ran in its dev profile on an in-memory database** (seen by the same probe, 2026-11-10), so it lost state on a restart. *Update 2026-11-26:* no longer true. Since 2026-11-15 the login service runs two replicas on its own three-instance database, and account deletion in it is live since 2026-11-16.
- **Monitoring is running and read on the new cluster (2026-11-11).** The monitoring tenant was merged into the private repository on 2026-11-11; its first live run failed on a missing namespace in the node exporter manifests, and a one-line fix landed the same day. At 07:00 UTC on 2026-11-11 all 18 Kustomizations were Ready, the metrics, alert, dashboard and state-metrics pods had been Running for under ten minutes, and the node exporter ran on all six machines. Read afterwards on the same day: 18 of 18 scrape targets up, 12 alert rules, 0 recording rules, 0 dashboards, about an hour of history. No alert was known to reach a person that day. *Update 2026-11-26:* alerts reach a chat channel since 2026-11-16, an outside dead-man's switch watches the alert heartbeat since the same day, and the metrics store runs two replicas since 2026-11-19. Nothing pages a person yet (open). The SBOM figure stays not measured yet.

---

## The contract an application must meet

*New platform, built 2026-11-09 to 2026-11-10; the namespace rules are applied on the real site, the
rest as noted.* The platform provides the tenant namespace, the registry, the signing chain, ingress,
storage, identity and tracing. The application brings an image and a manifest, and meets an **app
standard**, which a manifest checker tests before a merge (built; the checker runs in the gate below).

What the tenant pack enforces:

| Rule | What it does | Status 2026-11-11 |
|---|---|---|
| Pod Security `restricted` | A container that runs as root, or asks for privilege, is refused at creation. | built, applied |
| Default-deny network policy | Nothing in or out except three allows: DNS, same-namespace traffic, and one combined outbound 443 plus tracing-port allow. Anything else is written per app. | steady state proven on the live site 2026-11-10; **fails for about 1 to 3 s after a pod starts** (recorded as a failed probe); ingress from outside and DNS limits not tested |
| ResourceQuota and LimitRange | Each tenant has a ceiling and per-container defaults. | built, applied; the quota was patched by hand once and reverted by Flux |
| Resource limits, probes, budgets | The manifest checker fails a manifest without them. | built, checked in CI |
| Image signature | A first-party image must carry the CI signature. | covers one named first-party image. Policy Ready with action Deny, and first-party pods running in an enforcing namespace (live check 2026-11-11). Proven on a throwaway local cluster 2026-11-07. *Update 2026-11-26:* proven on the real site on 2026-11-20, when a probe around a live admission upgrade saw an unsigned image of ours refused and the signed one admitted (dry runs; no pod was started). *Update 2026-12-13:* the policy now covers four images of ours (the warning app, the location app, the pipe view and the image scanner); six are signed in CI |
| Vendor images | A closed list, each pinned by digest. | a separate digest-pin policy, Ready; refused an off-list image on the real site 2026-11-10 (in the day's history, not a gate record) |

**"Nothing enforces them" is no longer true.** V1.0 shipped limits, probes and a
budget in a template and checked none of them; here the namespace and admission refuse what breaks the
rules, and the checker catches the rest before merge. That the checker and admission agree on every
case is not proven; the tenant-rights faults found on 2026-11-09 were fixed one by one. *Update 2026-11-26:* a
baseline pod policy is enforced by admission (Deny) since 2026-11-21, and the admission engine runs three replicas
since 2026-11-25.

**Vendor images are an open gap against our own rule.** The rule says images are admitted by signature.
Vendor images are not signed by this platform; they pass because a reviewer put their digest on a list.
That trusts the digest as pinned on a reviewed pull request, nothing more. Open.

---

## What a deploy actually does

*New platform, proven 2026-11-10/11.* There is no deploy job. A merge publishes an artifact and Flux
applies it. The tag-versus-digest question is better than before: workloads are identified by
content, not by a tag that a rollout could silently re-resolve; further delivery hardening is still open
(above). Rolling out from git on merge, which V1.0 listed as
not built, exists.

---

## The gate

*New platform, 2026-11-10.*

- **A kind gate on pull requests that touch the reference app:** the app is deployed onto a throwaway
  local cluster running the same tenant pack and admission, and exercised there.
- **Contract fuzzing** against the app's OpenAPI description, in the same gate.
- **An aggregate check, `ci-gate`, required on main since 2026-12-10.** It was left out until then because of Proof B,
  run on a throwaway branch pattern on 2026-11-10: after a watchdog fallback, a red aggregate result won over a green
  run, and the pull request stayed blocked 28 minutes after a green run existed. Since 2026-12-08 the merge train waits
  for `ci-gate` on the head commit, and since 2026-12-10 the location app's kind gate is one of the checks it waits for.
  The trunk design around it is [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk).

---

## Where CI runs

*New platform. First written 2026-11-11; rewritten 2026-12-13 from the private repository's main branch and its records.*

- **Every pull request job runs at home since 2026-11-12**, one throwaway VM per job with no secret in it, after the
  included hosted minutes and the $20 limit ran out. How it works: [Academy: CI at home](academy-ci.html).
- **Jobs that hold a key stay on hosted runners.** On main, the image build, the signing and the publish run on
  GitHub-hosted runners only; a check fails a workflow that routes them anywhere else.
- **Four builder hosts since 2026-12-10.** Two 2013 all-in-one desktops serve both pools (the kind gates and the small
  jobs) and are asked first. A 2014 laptop and a 2014 desktop with 8 GB serve the small pool only. The desktop came back
  on 2026-12-10 after a hardware fault was fixed; it sleeps when idle and the always-on Mac wakes it when a job waits
  (applied 2026-12-10, **built**, not proven). One more small-pool host, an 8 GB laptop, is **planned**. Each host runs one job VM at a time
  and is set up by playbooks pushed from the operator workstation.
- **The job VM's only ways out** are an allow-list proxy and an allow-list DNS on its own bridge; it has no route to the
  home network. Isolation was proven by breaking it on purpose on 2026-11-09, on the earlier host operating system; no
  record shows the same test on today's hosts (**built** there, not re-proven).
- **Caches, applied 2026-12-11, not yet recorded.** An image mirror on the two gate hosts, after a public registry's
  anonymous pull limit stopped two gates: a gate copied all eight pinned images from it and the host tests passed. And a
  read-through cache for Java packages on the job bridge of both gate hosts. Both are **built**; the records are owed.
- **The first proofs (2026-11-10):** the full kind gate passed at home on attempt 3 in 32 minutes 20 seconds after two
  flakes of the gate itself, and a first real pull request passed in one run in 33 minutes 12 seconds. The case was saved
  hosted minutes, not speed: about 33 minutes at home against 24 to 27 hosted. A hosted gate costs roughly $0.15 (an
  estimate).
- **Liveness:** a probe on the always-on Mac checks the runner controllers every two minutes. Its script comes from git;
  its schedule file was placed by hand. A message from it reaching a person has not been seen.

---

## Every machine in the estate, and how it is managed

*Added 2026-12-13, read from the private repository's registers that day. Roles only: no machine names, addresses or
places.* Since 2026-12-12 the private estate map is generated from three registers (machines, systems, and the
playbooks' host list), and a hook fails when the map is out of step or a machine in the host list is missing from it.
Where they disagree, the playbooks' host list wins for machines. Things that cannot be declared (the router, the NAS,
the wiring) are kept as dated captures, and a capture counts as declared while it is under six months old.

| Machine, by role | What it does | How it is managed | State, 2026-12-13 |
|---|---|---|---|
| **Six cluster nodes** | All six are retired laptops. Three business laptops run the control plane, etcd and workloads; three older laptops run workloads. One of these is the target for fault injection | Operating system and K3s by playbook, pushed from the operator workstation; everything inside the cluster pulled by Flux | **live**, all on the same Ubuntu LTS and K3s release. Nothing patches the operating system or reboots the nodes yet: a reboot coordinator is picked and not installed (**planned**). Scheduled fault injection on the live site is **planned**; it runs on throwaway clusters only. Decided 2026-12-11: the newest Ubuntu LTS on every machine and VM we install, the CI job VM first (**decided, not built**; the nodes still run the previous LTS) |
| **Four CI builders** | One job VM at a time each (above) | Playbooks pushed from the operator workstation | **live** |
| **The edge** (a small single-board computer) | The only public entrance: the public tunnel goes to a proxy, which goes to the cluster's ingress | Only the proxy's configuration comes from git; the rest is as V1.0 left it | **live, publishes nothing**: on 2026-11-25 the backend was up, the host name pinned, and every name answered 404 |
| **The referee** (a small single-board computer) | Kept off the private network. Every night it runs the public attack cases through the tunnel | Its schedule comes from git; its old outside prober is as V1.0 left it | **live**; its result alerts nobody yet |
| **The always-on Mac** | The backup store (copy 1 of the database backups, and the second copy of the rover release files); the local model for the operations agent; the model router in front of the local model and one small hosted model; the read-only operations agent; the runner liveness alert; the wake-up for the sleeping builder; the camera recorder | The agent, the model, the alert script and the wake-up by playbooks pushed from the workstation; the backup store, its container VM and the camera recorder by hand | backup store **proven** by restores on 2026-11-10 and 2026-11-15; agent read-only **live** since 2026-11-25; router **live** since 2026-12-07 (the hosted second answer only on the owner's click); an alert when the agent can no longer read the cluster, **live** since 2026-12-14; the daily live guards **live**, their missed-run alarm seen firing on time and clearing on 2026-12-14. Details: [the operations agent](aiops.html#the-ai-brain-on-the-new-platform-december-2026) |
| **The operator workstation** | Every play and every cluster command runs from here | By hand (a written exception); only its VPN watchdog from git | **live**; a single seat, a known single point |
| **The owner's laptop** | The mobile operator seat | Only its VPN watchdog from git | **live** |
| **The house NAS** | Pulls copy 2 of the database backups every hour, with a read-only key. Also holds an older V1.0 share | Only the pull script from git; the shares and the schedule by hand | **live**; the older share is a known gap being worked on |
| **A second NAS at another site** | Not part of the backup chain yet | Unmanaged | a third, cloud copy through it is **planned** |
| **The DNS box** (a home-automation single-board computer) | The house's only DNS, with the wildcard for the home names | By hand, in its own web console; no backup or restore record | **live**; an accepted single point until the first launch gate |
| **The embedded build host** (a single-board computer) | Builds the [embedded images](yocto.html) and signs them | Partly by playbook since 2026-11-26; the build folders and the build hash server by hand | **live**; its disk filled twice (2026-11-26 and 2026-11-29), a free-space alert is owed and nothing scrapes it. The keys' restore was never tried |
| **The embedded devices** (the rover test rig, a small board) | Run the [embedded image](yocto.html) with signed A/B updates | Updated over the air from the build host; they no longer report to the platform (V1.0's heartbeat target retired 2026-11-10) | **live** on the bench; removing the old heartbeat target from the image is decided, not built |
| **Router, switches, internet line, mains** | The network and power | Not managed; captured, not declared | one feed, no UPS: accepted single points |
| **The VPN account** | The private network between the machines, and the public tunnel | Nothing in git declares it; its access rules and the tunnel setting live only in the account | **live**; undeclared settings are a known gap |

**Pull and push, honestly.** The target is that every change reaches every machine by pull. Today only the cluster
pulls. The hosts are pushed from the operator workstation by playbook, and each push path is on a closed list in git; a
check fails on any play or script that is not on it. The owner's rule, in a decision record: *never replace anything pull, and
only trivial things in a push.* The node, builder and embedded-host pushes and the always-on Mac's are allowed until
2027-03-31; the edge and the referee are accepted, for review on 2027-01-31. A pull timer on each host is decided and
not built: it needs a deploy key and a per-host identity.

How a change reaches each kind of machine, and who may log in, as decided and as built on 2026-12-14:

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

Solid lines run today; dashed lines are decided and not built. The decided node access: no interactive login, one
Ansible key for the plays, one offline emergency key, and every login reported to the chat channel.

**Who may log in to a node.** Today node access does not follow the decision below yet: a known gap being worked on. On 2026-12-12 the owner decided: no interactive login on the
nodes, an Ansible key and one offline emergency key only, and every login reaches the chat channel. The decision record
was merged as accepted on 2026-12-13. **Decided, not built**; the reasons, and why an API-only node OS was turned down, are on
[Choices](choices.html#node-access-no-login-two-keys-an-alert-on-every-login). The machines
outside the cluster are hardened first.

---

## The public entrance: private first, public later

*Added 2026-12-13.* Nothing on the home site is published to the public, and nothing is served on a private name either.

*Update 2026-12-27:* the private half is live. Loc8 (2026-12-17), Talk (2026-12-22) and Warn (2026-12-26) are served over HTTPS, at home and away, to
the owner's own devices only. Nothing is open to the public. The list below is as it stood on 2026-12-13.

- **Decided 2026-11-17 and 2026-11-18, not built.** The core apps get HTTPS and a name from the VPN service, on one name:
  first its private route, which only the owner's devices can reach, then its public tunnel (the service calls it
  Funnel) when anyone else uses the app.
  No own domain and no own certificate authority.
- **Used once, as a trial.** On 2026-12-07 the private route served the location app's first trial from the operator
  workstation, in front of a throwaway cluster, on the private network only. The home site has no such route yet. Loc8 is
  the exception, by design: location data stays on the private route and never goes through the public tunnel.
- **The edge is ready and empty.** The public tunnel reaches the edge, the edge reaches the ingress, and every name
  answers 404 (2026-11-25). Publishing the warning app through it is **planned** and waits for the private-name step to be built first.
- **Known gap.** The tunnel setting and the access rules of the private network are not declared in git.

---

## Dependency updates

*Added 2026-12-13.* Renovate runs as a hosted app on the private repository. It waits 3 days after a release (14 for a major) and runs
early on Monday mornings (UTC). Patches and digests merge themselves once every check is green (the owner's choice of 2026-11-27);
everything else waits for a tick on its dashboard. At most 3 of its pull requests are open, and 2 an hour; it rebases
only on a conflict since 2026-12-11. A hook checks the markers that tell it where a version lives. The first update
it merged by itself was on 2026-12-08, an app patch. *Update 2026-12-28:* the first rebuilt image merged by itself; until then a fault held them all ([lesson 20](lessons.html#20-a-rule-that-was-on-and-never-acted)). Security tools and the
admission and signing engines wait 14 days and always need the owner. Details: [DevSecOps](devsecops.html#5-secrets-and-the-supply-chain-honestly).

*Update 2026-12-15:* Renovate works every night instead of on Mondays, and minor updates of the apps' Java libraries and patches of the dashboard, log and trace services now merge themselves too ([how an update gets in](update.html)).

---

## Supply chain

*New platform, rewritten 2026-12-13.* The full chain, with the state of every link, is on
[DevSecOps](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13). In short:

- **Own images** (six on 2026-12-13) are scanned before the push, signed by digest with a key that only main can use,
  and carry SBOM and provenance attestations. Admission refuses an unsigned image of ours: proven on the real site on
  2026-11-20.
- **Vendor images** are admitted by a closed list plus a digest pin (Deny). A keyless check of the vendors' own
  signatures runs in report-only mode for the four that sign; for the rest the digest is the only trust. Open.
- **What runs is rescanned**: our pinned images daily, and every running image daily too since 2026-12-15 (weekly before). A
  failed scan of the running images alerts the chat channel. No vulnerability tracker runs, by choice; an SBOM store is planned.
- **The delivery artifact** is signed since 2026-12-08, and Flux checks that signature before applying it since 2026-12-13.

One lesson holds regardless of the cluster: **a vulnerability scanner only matches what it can
identify.** An SBOM whose components carry only generic package identifiers produces zero
findings even when real vulnerabilities exist. Zero findings and "nothing was evaluated" look
identical on a dashboard. Check that components resolve to real ecosystem identifiers before
believing a clean report. The [embedded side](yocto.md) is where that was learned.

---

## V1.0, the old delivery chain

*Moved on 2026-12-13.* The satellite repository and V1.0's delivery chain (its runners, its contract and deploy workflow,
its release gate and its four stages to GitOps) are history now. They are kept in full, dated, on
[History: V1.0 in detail](history.html#v10-delivery-the-satellite-and-the-old-chain). The one lesson that still sets a rule
here: a platform contract silently defines the floor for everything built on it, and what it omits is a permission.

---

## Read next

- **[DevSecOps, end to end](devsecops.md)**: every gate from commit to running pod, and what each proves. *Rewritten for V2.0; the whole supply chain with its states since 2026-12-13; V1.0 on [History](history.html#v10-security-the-old-chain).*
- **[High availability, audited](reliability.md)**: which failure domains survive losing a machine. *Rewritten for V2.0 on 2026-11-11. On 2026-11-26: worker machines have been powered off in five drills since 2026-11-19, two passed, one failed and two passed in part; no server has been powered off yet.*
- **[The operations agent](aiops.md)**: a read-only agent outside the cluster since 2026-11-25, its alerts and the daily live guards; V1.0's agent with a narrow write path is kept on [History](history.html).
- **[The embedded side](yocto.md)**: from zero findings to a hundred raw matches on one image.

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
