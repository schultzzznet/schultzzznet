---
title: The estate
tldr_what: "The estate: one house's retired laptops, turned into a software platform, with the apps and robots that use it. Three phone apps run on it, for their owner only: [Warn, Loc8 and Talk](apps.html). [A small robot](mower.html) draws on the floor; a real mower is next."
tldr_why: "It is pushed until it breaks, and the misses are published. Cluster DNS stalled for 51 s in a power-off: fixed, and proven by a later power-off. An upgrade silently dropped a data guarantee for 23 days: restored and guarded. Seven controls sat green, doing nothing."
tldr_use: "Failover timings to hold against your own cluster, a drill method, exercises for a laptop, and four runnable files in [examples](https://github.com/schultzzznet/schultzzznet/tree/main/examples)."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**The apps:** Warn, Loc8 and Talk are in use on two phones, at home and away, by one user: the owner. Nothing is open to the public or for sale. Talk is not end-to-end encrypted yet; that comes before anyone else gets in."
  - "**Direction:** on 2026-12-23 the owner judged that there was too much platform and too little product. Product work comes first now."
  - "**Proven, with limits:** in 17 software failure drills and 7 power-offs no acknowledged write was lost. 15 of the 17 passed; of the power-offs 2 passed, 4 passed in part and 1 failed. Databases of a few megabytes were restored from backup."
  - "**Not there:** a restore from the backup copy outside the house, alerts that page a person, scheduled patching of the machines, and an outside user. [The known gaps](#what-is-not-there-yet)."
  - "**Age:** this cluster was built on 2026-11-10, so no uptime is claimed. V1.0 ran on the same six machines from 2025-12-21 until that day: [History](history.html), and [what changed](versions.html)."
---
{% assign s = site.data.stats %}
{% assign c = s.cluster %}
{% assign rc = s.reconciler %}
{% assign ad = s.admission %}
{% assign db = s.databases %}
{% assign ev = s.evidence %}
{% assign rp = s.repo %}
{% assign ob = s.observability %}
{% assign hv = site.data.history.v1 %}
{% assign p = site.data.progress %}

# I built an app. Then what?

**It needed somewhere to run, a safe way to ship every change, eyes on it once it runs, and care for years. For one person
or a small team, that work easily eats the time meant for the product. So I built a platform to carry it.**

{% include tldr.html %}

**Where next:** [the apps](apps.html), [the robot](mower.html), [what is moving now](now.html), or
[pick what you want to know](#where-to-start).

## Why it exists

The purpose is to **make an app and sustain it**: the killer app, meaning one that customers love enough to pay for. It does
not exist yet. The platform is kept ready so that on that day the app is the only new work. Until then it is a place to learn,
on hardware nobody would choose: if it runs here, it should run anywhere.

**What learning looks like here:** [one sentence, one Linux image](one-image.html). An AI and one person built the system for a new robot
computer in a day, on top of the one its older sister runs. It started at the first try, and the eight mistakes on the way are the part worth reading.

1. **A great team makes products customers love.** Here that team is one person with AI agents, and the agents still ask that
   person.
2. **A platform takes away what keeps the team from its customers:** issues, bugs and fights with the tools.
3. **Success is still not given.** Customers decide it, and removing an obstacle never makes a bad idea great.

So far most of the work went into the platform. On 2026-12-23 the owner judged that to be too much platform and too little
product, and product work comes first now. AI has made it cheap to try an idea; building it properly is still the hard half.
How ideas are tested and cut into thin slices is on [Product practice](product.html), and the whole way from idea to customer
is on [The loop](sdlc.html).

## The apps

| App | What it does | At home since |
|---|---|---|
| **Warn** | Warns out loud about road hazards that people report, also with the phone locked | 2026-11-10; new phone app 2026-12-26 |
| **Loc8** | Shares your location inside invite-only groups | 2026-12-15 |
| **Talk** | Groups, chat, and events with a live map. Not end-to-end encrypted yet | 2026-12-22 |
| **Pipe view** | Shows the platform's own build line, in the browser | 2026-12-01 |

They have one user, the owner, and none is in an app store. What runs, what was measured and how they sign in:
[The apps](apps.html). What it would take to offer one to others: [SaaS](saas.html).

## The robots

An indoor LEGO model has drawn a heart, a 1 m portrait and a 2 m Santa on the floor. A second robot is being built on the body
of an old robot mower: it has drawings and a build guide, and it has not driven yet. [The robot](mower.html),
[its software](robot-software.html), [the Linux image it runs](yocto.html) and [the printed parts](printing.html). Or
[draw something for it](draw.html).

{% include in-short.html %}

## Where to start

| You want | Read |
|---|---|
| **What is moving this week** | [Now](now.html), and [Recently](#recently) below |
| **How far it is** | [Progress](progress.html) for the counts, [Status](status.html) for the measured figures |
| **One story** | [One incident, in full](incident.html): a quorum loss that nothing detected, on V1.0 |
| **What went wrong, and why** | [What I'd do differently](lessons.html), probably the most informative page here, also if you are hiring |
| **How it works** | [How we work](how-we-work.html), then [the delivery chain](platform.html), with the whole stack in one picture |
| **Failure drills** | [Reliability](reliability.html): the scenarios and how each piece fared |
| **Security** | [The supply chain, link by link](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13), and [the measurement traps](devsecops.html#6-measurement-traps-found-by-checking) |
| **The AI** | [AI in development](ai-dev.html), and [the operations agent](aiops.html), which only reads |
| **To try it yourself** | [Academy](academy.html): exercises for a laptop |
| **Why these tools** | [Tool choices](choices.html), with what was turned down |
| **To be a customer one day** | [Customers' corner](customers.html): security notices, known issues, how to report a problem |
| **Quality and the law** | [Quality](quality.html) and [Compliance](compliance.html) |
| **How it got here** | [History](history.html), and [V1.0 against V2.0](versions.html), including where V1.0 did better |

## Recently

What changed, newest first. The full account is on the page each line links to.

<ul class="recently">
{%- for r in site.data.recently %}
  <li><strong>{{ r.date | date: "%-d %b" }}.</strong> {{ r.text | markdownify | replace: "<p>", "" | replace: "</p>", "" | strip }}</li>
{%- endfor %}
</ul>

## The path, layer by layer

One app's way from an idea to production, and through the years after. The same path as a loop, with the status of every step:
[The loop](sdlc.html).

1. **Decide and make the app.** Four questions before a feature is built: will people value it, can they use it, can it be
   built, does it work for the business. Then thin slices, the riskiest first, on a real phone. The warning app's API is a
   written contract, and a change that breaks it is stopped. Test first is an aim, not yet a rule.
   [Product practice](product.html), [Quality](quality.html#the-contract-testing-story-and-the-trap-inside-it)
2. **Ship it.** Every pull request is checked on four old home machines, one throwaway virtual machine per job. Images are
   signed, and the cluster refuses what is not signed or not on the list. [The delivery chain](platform.html),
   [How an update gets in](update.html)
3. **Run it.** {{ c.nodes }} machines in one K3s cluster. Flux pulls everything in it from git. Every database runs three
   copies. [Reliability](reliability.html)
4. **Watch it and keep it.** {{ ob.scrape_targets }} scrape targets, {{ ob.alert_rules }} alert rules and
   {{ ob.dashboards }} dashboards. Alerts reach a chat channel, not yet a person. [Status](status.html)
5. **AI agents, in building and in running.** A frontier cloud model writes the changes, and each passes the same checks as a
   person's. A small local model answers questions about the cluster and changes nothing.
   [AI in development](ai-dev.html), [the operations agent](aiops.html)

## Hybrid, on purpose

- **In the cloud:** the frontier AI model, the code host, this site, the few CI jobs that hold a key, the third copy of the backups, and a small hosted model
  that gives a second answer when the owner asks.
- **At home:** the cluster and its data, everyday CI, the local model and the first two copies of the backups.
- **The price:** the code lives with the code host, and the frontier model sees what it is given. Running a copy on a cloud
  cluster is a planned test, never run.

## Don't code it. Declare it.

Write down what should be true, and let the platform keep it true. The cluster's setup is files in git, and a hand edit is put
back. The other half matters as much: code what must never go wrong.
[How we work](how-we-work.html#dont-code-it-declare-it)

## What we hold ourselves to

Four aims and fifteen objectives. Each objective is a promise with a page of rules, and a rule counts as built only when a
check proves it. So most are aims today: on {{ p.as_of }}, {{ p.counts.rules_built }} of {{ p.counts.rules_total }} rules are
built and {{ p.counts.rules_partly }} partly built ([Progress](progress.html)). Each quarter is scored from 0 to 1, where
about 0.7 is good. No quarter has been scored yet.

| Aim | Objective | In plain words | Rules: built, partly, of |
| --- | --- | --- | --- |
{% assign o = p.objectives | where: "name", "Product first" | first %}| Product and Flow | **Product first** | We decide what is worth building with the people it is for, before we build it, and say "no customers" until there are some. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Flow" | first %}| Product and Flow | **Flow** | A change reaches a user fast and safely: small slices, test first, and DORA's four keys against the best published band. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Contracts" | first %}| Production Ready | **Contracts** | Every app states in a written contract what it offers and who may call it, before the code. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Production-ready apps" | first %}| Production Ready | **Production-ready apps** | An app is ready for a stranger to install, trust and get help with, and every new app starts from the same base. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Recover" | first %}| Production Ready | **Recover** | Backups count when restored and failover counts when someone pulled the plug. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Portable" | first %}| Production Ready | **Portable** | The same git repository runs on a cloud cluster or in someone else's hosting, with a way out of every service. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Many hands" | first %}| Production Ready | **Many hands** | A new developer, a person or an AI with no memory, joins and ships from the docs alone. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Physical protection" | first %}| Production Ready | **Physical protection** | The machines are protected as physical things too, not only as computers. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Git is the only way" | first %}| State of the Art | **Git is the only way** | Every change is in git first and the machines pull it; a hand fix is found and reverted. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Secure by default" | first %}| State of the Art | **Secure by default** | Security is in the first version and graded by outside tools, not by us. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Observe and operate" | first %}| State of the Art | **Observe and operate** | We know something is wrong before a user does, and every alert is tested by making it fire. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "AI in development" | first %}| Learning Platform | **AI in development** | The AI that writes code is a developer with its own login, least access and its work reviewed. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "AI in production" | first %}| Learning Platform | **AI in production** | AI watches and advises, a person decides, and its answers are graded. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Learning" | first %}| Learning Platform | **Learning** | We try what teaches most, and the tests decide what stays. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |
{% assign o = p.objectives | where: "name", "Shown in the open" | first %}| Learning Platform | **Shown in the open** | Plain words, dated claims, misses next to wins, tested on readers from outside. | {{ o.built }}, {{ o.partly }}, of {{ o.rules }} |

## Why it is worth your time

Seven findings, each with what was done about it and whether that is proven.

- **Two replicas is a count, not a property.** Two cluster DNS replicas on two machines passed a pod-kill drill, then failed a
  real power-off: lookups on the other nodes stalled for 51.1 s. **Done:** DNS on every node, **proven** by a power-off on
  2026-11-25. [Lesson 15](lessons.html#15-highly-available-on-paper-is-not-highly-available)
- **Failover timings, fails included.** A database primary kill took 48.6 s against a 30 s target, because the connection
  pooler cached a failed login. **Done:** fixed, and the re-run took 27.9 s, a thin margin. **Open:** when the primary's whole
  machine was switched off on 2026-12-03, writes stopped for about 74 s. No acknowledged write was lost.
  [The timings](reliability.html#the-scenarios-and-how-each-piece-fared), [the drills](progress.html#drills)
- **An upgrade that kept the uptime and lost the guarantee.** On V1.0 a database upgrade silently dropped synchronous commit.
  For 23 days this site said no committed write could be lost, and that was not true. An audit found it, not an alert.
  **Done:** restored the same morning, and a guard now fails a new cluster that lacks a setting its predecessor had.
  [The account](history.html#the-upgrade-that-kept-the-uptime-and-lost-the-guarantee)
- **Seven controls that were deployed, green and doing nothing.** One reported every hour, for weeks, that no reboot was
  needed, while 16,002 patched-but-not-running findings piled up. **Done:** each was fixed on V1.0. An alert when a control
  goes quiet is a written rule, **not built yet**. [Lesson 5](lessons.html#5-believing-status-output-repeatedly)
- **A quorum loss that nothing detected.** A mains drop of under a minute crashed two of three control-plane machines, and for
  9 minutes 12 seconds the cluster could not decide anything. A person felt the lights go out. **Done:** alerts on V1.0.
  **Not yet** carried over to the new platform. [The post-mortem](incident.html)
- **CI on old desktops, one throwaway virtual machine per job.** The hosted minutes and a $20 limit ran out, so the jobs moved
  home. A job's machine holds no secret and has almost no way out. 470 jobs ran in five days, and a job that waits on no other
  started after a median of 1.2 minutes. [Academy: CI at home](academy-ci.html)
- **What the AI got wrong, counted.** On V1.0 none of 41 pull requests had the AI review this site said was required, and an
  operations agent wrote "critical" in 79 of 96 summaries, with no critical alert firing in 69. **Done:** the claim is gone,
  and the agent only reads. An independent reviewer is still owed.
  [AI in development](ai-dev.html#who-reviews-honestly), [the agent](history.html#the-agent-since-2026-10-26)

## What you can take away

- **Code.** [`examples/`](https://github.com/schultzzznet/schultzzznet/tree/main/examples): an alert rule for a signal that
  keeps crossing its threshold, reboot-daemon arguments, a systemd timer trap, and a host scan script with a self-test that
  shows its own bug. Also [the guard scripts](https://github.com/schultzzznet/schultzzznet/tree/main/scripts) that stop this
  site from publishing a hostname or a stale number.
- **Three questions for your own cluster.** Does DNS survive a machine that stops without warning? Does the pooler cache a
  failed login after a failover? Is every replica streaming? [Reliability](reliability.html)
- **A drill method.** A probe as referee, a time target where a miss is a fail, and a rehearsal on a simulated cluster first.
  [How we work](how-we-work.html#10-failure-scenarios-simulate-then-pull-the-plug)
- **A way of reporting.** Four status words (proven, built, planned, open), a date on every claim, and *not measured yet* in
  place of a zero.

The platform itself is private, and not a service anyone else can use.

## Right now

Measured **{{ s.generated_at }}** by a script that reads the running cluster. How each figure is counted is on
[Status](status.html). It says what exists, not how long it has stayed up.

{% assign ready_color = "2EA44F" %}{% if c.nodes_ready != c.nodes %}{% assign ready_color = "D9534F" %}{% endif %}
{% assign kust_color = "2EA44F" %}{% if rc.kustomizations_ready != rc.kustomizations %}{% assign kust_color = "D9534F" %}{% endif %}
![nodes ready](https://img.shields.io/badge/nodes%20Ready-{{ c.nodes_ready }}%20of%20{{ c.nodes }}-{{ ready_color }}?logo=kubernetes&logoColor=white)
![control plane](https://img.shields.io/badge/control%20plane-{{ c.control_plane }}%20servers-419EDA)
![pods](https://img.shields.io/badge/running%20pods-{{ c.pods_running }}%20of%20{{ c.pods_total }}-326CE5)
![reconciler](https://img.shields.io/badge/Kustomizations%20Ready-{{ rc.kustomizations_ready }}%20of%20{{ rc.kustomizations }}-{{ kust_color }})
![postgres](https://img.shields.io/badge/PostgreSQL%20instances%20ready-{{ db.instances_ready }}%20of%20{{ db.instances }}-4169E1?logo=postgresql&logoColor=white)
![policies](https://img.shields.io/badge/admission%20policies-{{ ad.policies_ready }}%20of%20{{ ad.policies }}-575757)
![fleet](https://img.shields.io/badge/fleet-{{ c.cores }}%20cores%20%C2%B7%20{{ c.ram_gb }}%20GB-575757)

- **The cluster** is {{ c.age_days }} days old: three servers and three agents, all retired laptops, and all six run workloads.
- **{{ db.clusters }} database clusters**, one each for Warn, Loc8, Talk and the login service, with {{ db.instances }}
  instances in all. In the last 24 hours {{ db.backups_24h }} backups completed; {{ db.backups_failed }} of the
  {{ db.backups_total }} on record failed. The latest restore drill was on {{ ev.restore_drill_home_last }}, result
  {{ ev.restore_drill_home_result }}. A weekly job restores the databases of Warn, Loc8 and the login service.
  Talk's joined on 2026-12-28 and passed its first run, started by hand.
- **Single points of failure:** {{ ev.single_points_fixed }} proven fixed by a power-off, {{ ev.single_points_open }} open,
  {{ ev.single_points_accepted }} accepted.
- **The repository** has {{ rp.commits }} commits and {{ rp.adrs }} decision records since 2026-11-05. The one before it had
  {% include thousands.html n=hv.commits %}, from {{ hv.first_commit }} to {{ hv.last_commit }}.

The cluster describes itself here. One outside referee, a switch that reports when the alerts go silent, tells the owner, not
this page.

## What is not there yet

Read 2026-12-28.

- **Backups:** two copies are in the house. There is a third copy outside the house since 2026-11-17, from which no restore has been tried. Restores are proven on small databases only.
- **Alerts:** they reach a chat channel; nothing pages a person. V1.0's alerts for the cluster's own state store are not carried
  over yet, so trouble there could be seen late; they are owed.
- **The machines:** no scheduled patching or reboots, and the rule that nobody logs in to a node is decided, not built.
- **The network:** a new pod was open for 1 to 3 seconds before its rules applied. That probe failed on 2026-11-10 and has not
  been run again.
- **Images from others:** they must be on a list and pinned, but their signatures are only reported on, not enforced.
- **Recovery:** reading the secrets with the workstation switched off has not been tried.
- **Review:** a pull request and its checks are required; an approval is not. One person merges.
- **Load and users:** no load test, and no outside user. The checklist that must pass before this counts as the main platform
  has **not** been passed.
- **Left out by choice:** a vulnerability tracker. Images are scanned daily instead.

## The stack

All open source, so each choice maps onto what you would use in a datacentre. The reasons are on [Tool choices](choices.html),
and the whole stack in one picture is on [The delivery chain](platform.html#the-whole-stack-in-one-picture).

| Layer | What runs |
|---|---|
| Platform | K3s with embedded etcd, flannel, CoreDNS on every node, Traefik, kube-vip; Ansible for the hosts |
| Change and secrets | Flux, from a signed artifact it checks before use; SOPS with age |
| Data and identity | CloudNativePG with PgBouncer, on node-local disks; an S3-compatible store (Garage); Keycloak |
| Supply chain | cosign, Kyverno, Syft, Grype, gitleaks, Renovate. Patches merge themselves on green since 2026-12-08, rebuilt images since 2026-12-28; [until then a fault held them](lessons.html#20-a-rule-that-was-on-and-never-acted) |
| Entrance | A public tunnel to a proxy on a small edge computer, then the ingress. The apps answer only the owner's own devices |
| Observability | Prometheus, Alertmanager, Grafana, Loki, Tempo |
| Apps | Java and Spring Boot for the services, Flutter for the phones |
| Embedded | Yocto with signed A/B updates (RAUC), on a Raspberry Pi |

## What it costs

| | |
|---|---|
| **Hardware** | Next to nothing: all of it is retired or second-hand. Old on purpose. |
| **Software licences** | **Zero.** Open source, a community edition or a free tier, as a standing rule. |
| **Cloud** | A paid subscription for the frontier AI model. Hosted CI cost about $0.15 per heavy run, until the jobs moved home on 2026-11-12. The saving is not measured. |
| **Power** | Not measured on this cluster. On V1.0 one fix cut about 13.1 W, measured with the CPUs' own counters. |
| **Time** | Evenings and weekends, over months. The largest cost was working out the same context again, which is why decisions are written down. |

## Never done, by design

> **ship → observe → learn → harden → prove → repeat.**

> *The age of agents has brought us endless execution. Every idea, every hunch, every
> experiment is now within immediate reach. Working with agents truly is magic — in the best
> possible sense of the word. What a time to be alive. Nay, what a blessing.*
> — DHH, [Endless execution](https://world.hey.com/dhh/endless-execution-4157e065) (August 2026)

<sub>Written for this public site, not copied from the private repository. A guard checks every commit and fails the build on
hostnames, addresses and credential paths.</sub>
