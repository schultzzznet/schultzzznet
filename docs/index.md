---
title: The estate
tldr_what: "A platform to make an app and keep it running for years: the killer app. It began with wanting to build one app. Six retired machines, one person, a frontier AI model. In order: make the app (product first, slices, contracts, tests), run it (K3s, GitOps, drills), ship it (CI/CD), watch and keep it, and AI agents in both."
tldr_why: "Pushed to the edge, and every miss gets a fix, a test and a date. Cluster DNS stalled 51 s in a power-off: now on every node, proven by the next power-off. An upgrade silently dropped synchronous commit for 23 days: restored and guarded. Controls sat green doing nothing: the rule against it is written, not built."
tldr_use: "It is kept ready to make the killer app and sustain it; the product half (deciding what to build) is the youngest part. You can take failover timings to hold against your own cluster, a drill method, exercises and four runnable files in [examples](https://github.com/schultzzznet/schultzzznet/tree/main/examples)."
reread: 2026-11-26
body_read: 2026-11-26
summary:
  - "**What it is:** a platform to make an app and sustain it, the killer app; it began with wanting to build one app. It is also a training system on retired hardware, built from the current state of the art, with DevSecOps as one layer. Reliability is the aim, not yet a claim."
  - "**Proven, with limits (dated):** admission refused an off-list image (2026-11-10); restore drills of two databases passed (2026-11-10 and 2026-11-15, megabytes), and one on 2026-11-24 was partial (an older backup stopped at a segment the store could not serve). 17 software failure drills (2026-11-16 and 17): 15 passed, none lost an acknowledged write. The default-deny probe failed (a 1-3 s gap at pod start)."
  - "**Power-off drills:** on 2026-11-19 the second found cluster DNS stalling for about 51 s; the fix, DNS on every node, went live on 2026-11-20, and in the power-off of 2026-11-25 no lookup on another node failed. Cluster DNS is the first single point proven fixed, 1 of 30 ([Progress](progress.html)). Every failure scenario is now rehearsed in a simulated cluster shaped like home before it runs live."
  - "**Not live (2026-12-14):** alerts that page a person (they reach a chat channel), replicated storage, an off-site backup copy (a second copy sits on the house NAS), a public name, node patching and reboots, and the no-login rule on the nodes (decided, not built)."
  - "**History:** the cluster is new; the platform is not. V1.0 ran from 2025-12-21 to 2026-11-10 (Docker Swarm first, k3s from 2026-04, Swarm retired 2026-06-09): 2,051 commits and 226 merged pull requests, written up here in public since 2026-04-18. V2.0 is its next step on the same six machines: [History](history.html)."
  - "**V1.0 against V2.0:** [a dated diff list](versions.html), including where V1.0 did better. V2.0 is declarative and pull in the cluster, scripted and push at the edges, so not fully GitOps yet ([two axes](how-we-work.html#two-axes-what-you-write-and-who-applies-it)). V1.0's own figures moved to [History](history.html#v10-in-detail) on 2026-12-14; none is a claim about the new cluster."
---
{% assign s = site.data.stats %}
{% assign c = s.cluster %}
{% assign st = s.storage %}
{% assign rc = s.reconciler %}
{% assign ad = s.admission %}
{% assign db = s.databases %}
{% assign ev = s.evidence %}
{% assign ci = s.ci %}
{% assign rp = s.repo %}
{% assign hw = s.hardware %}
{% assign hv = site.data.history.v1 %}
{% assign gen_date = s.generated_at | date: "%Y-%m-%d" %}

# I built an app. Then what?

**It needed somewhere to run, a safe way to ship every change, eyes on it once it runs, and care for years. For one person
or a small team, that work easily eats the time meant for the product. So I built a platform to carry it.**

{% include tldr.html %}

## Why it exists

> **Discovery just became cheap. Delivery still has to be solid.** Proper product discovery means testing an idea with
> real people before building it, and Marty Cagan's case for it rests on prototypes being cheap. In September 2025 he wrote
> that AI tools have brought the cost of live-data prototypes, a thin working slice in front of real users, "way down",
> calling it "truly game changing for serious product creators", and that such prototypes are not the product
> ([The purpose of prototypes](https://www.svpg.com/the-purpose-of-prototypes/)). This platform is the other half: when a
> slice earns its place, it is built properly on the same platform, signed, traced, backed up and drilled. Together that
> makes proper discovery and proper delivery affordable for one person or a small team. Today the slices and the four-risk box are
> practised; no live-data prototype has met a real outside user yet. [Product practice](product.html#dual-track-discovery-and-delivery);
> the whole loop on one page, with Brooks' surgical team and the agents in it: [The loop](sdlc.html)

It started with an app. Running it for real meant building everything around it: somewhere to run it, a way to ship
every change safely, eyes on it once it runs, and a way to keep it up to date for years. That infrastructure became the
bigger part of the work, and the larger part of this site.

The real purpose is still the app: to **make an app and sustain it**, the killer app, when it comes. The platform is kept
ready so that on that day the app is the only new work. The other aims still hold: learn on hardware nobody would choose,
use the current state of the art, and be production ready, proven by drills rather than claimed. No killer app is named
yet; the reference apps stand in for it.

Why that matters, in three steps:

1. **The enabler: a great team that makes products customers love.** It decides what to build, can do all of it, and owns
   the result. Here that team is one person with AI agents, and the agents still ask that person.
2. **Fewer disablers.** A bad platform and bad engineering keep a team away from its customers, with issues, bugs and
   fights with the tools. Taking those away is this platform's job.
3. **Then success comes a bit more easily.** It is still not given; customers decide it.

The two are not opposites: a disabler can stop a great idea, but removing it never makes a bad idea great. Lasting success
needs both, and so far most of the work here has gone into removing disablers.

This is not a pivot: the work stays platform first. But a platform is judged by what gets built on it, and in the end
that means **delighting real customers who pay**. So product practice comes first on the path. Before a feature is
built, Marty Cagan's four big risks are answered: will people value it, can they use it, can it be built, does it work
for the business ([SVPG](https://www.svpg.com/four-big-risks/)). It is then built in Henrik Kniberg's thin slices, each one
testable, usable or lovable, the first on a real phone (*Making sense of MVP*, Crisp). There are no paying customers yet,
and the product layer is the youngest part. [Product practice](product.html)

The platform will be judged the same way. DORA's research on
[platform engineering](https://dora.dev/capabilities/platform-engineering/) measures a platform by the success of the work
built on it, not by its features. DORA's four keys (how often a change ships, how long a change takes to reach production,
how many changes fail, how fast service comes back after a failure) are planned as the platform's own figures, read
from git, the pull requests, the cluster's pull loop and the drill records. None is published yet (2026-11-27).
Decided 2026-12-10, **planned**: fast delivery on trunk without loosening a rule, with a promotion gate in front of the
live site ([How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk)).

**What it is made of:** a complete SDLC platform, from idea to running app, on open-source software. It is built on one Apple silicon
Mac with a frontier model as a reviewed peer, watched by a home AI on a second, always-on one, and run on six retired laptops,
one of them picked to be broken on purpose. CI runs on four old home machines. Two Raspberry Pi 4s stand outside the cluster: one is its front
door, the other attacks that door every night. All of it is pushed to the edge on purpose, through real failures, to
prove it holds.

## The path, layer by layer

One app's way from an idea to production and through the years after, in five layers and in the order the work meets
them. Each line says what is built and what is only the aim, with a date. Read 2026-11-27. The same path drawn as one loop,
from an idea to a happy customer and back, with who does each step: [The loop](sdlc.html).

**1. Decide and make the app: product first, rapid (RAD), test first (XP, TDD), contract first.**
- **Product first, in thin slices** (a practice since 2026-11-17): every feature gets a four-risk box (value, usability,
  feasibility, viability: who judges, the cheapest test, the result), after Marty Cagan. It is built in slices after
  Henrik Kniberg, the riskiest first, and the first slice runs end to end on a real phone before the rest is built.
  [Product practice](product.html)
- **Contracts first** (built for the warning app): its API is a written OpenAPI contract. A pull request that breaks it
  fails a breaking-change gate; the test-cluster gate fuzzes the live app against it (eight faults when added,
  2026-11-07 and 08, and a real bug on 2026-11-11); the phone client is generated from it, and a check fails if the two
  drift. Of the 12 contract rules in the plan, 3 are partly built. Consumer-driven contracts are later.
  [Quality](quality.html#the-contract-testing-story-and-the-trap-inside-it)
- **Rapid application development: an app in a day** (an aim, a plan item since 2026-11-27). After James Martin's
  *Rapid Application Development* (1991): working software early, in short timeboxes, with the user. An app lands by one
  tenant entry, without touching platform code. The warning app did it once, by its author, untimed. The first timed
  run, on 2026-12-01: a read-only view of the CI line went from its first build step (the design done beforehand) to
  live on the home site in 6 h 24 min, with every hold-up recorded. Its timed first use is still owed, so the run passed
  in part. Next: the location app's first slice, from an empty repository made from the template to a real phone.
  [Applications](applications.html)
- **Extreme programming, test first included** (partly real, the rest an aim and a plan item since 2026-11-27). After
  Kent Beck's *Extreme Programming Explained* and *Test-Driven Development: By Example*. Real today: small pull requests,
  continuous integration on every change, the AI as the pair that writes and the checks as the referee. The aim: test
  first (TDD) as a rule for app work, starting with the location app, and a published share of app changes that add or
  change a test with the code. Today tests exist in the warning app, but test first is not a rule and is not measured.

**2. Run it in production: K3s, GitOps, reliability.** {{ c.nodes_ready | default: "6" }} machines in one K3s cluster;
Flux pulls everything in the cluster from git; databases run three copies with restore drills; 17 software failure drills
and five power-offs so far. Reliability is the aim, not yet a claim. [Reliability](reliability.html),
[How we work](how-we-work.html)

**3. Ship it: CI and CD.** Every pull request runs on home machines, one throwaway virtual machine per job, on four
old home machines (two 2013 iMacs for the heavy gates, a laptop and a desktop for small jobs, since 2026-12-10); hosted runners take only the few jobs that hold a key or a write token. Images are signed and
admission refuses anything off the list; the cluster pulls a merged change within minutes.
[The delivery chain](platform.html), [DevSecOps](devsecops.html)

**4. Watch it and keep it: telemetry and maintenance.** {{ s.observability.scrape_targets }} scrape targets,
{{ s.observability.alert_rules }} alert rules and {{ s.observability.dashboards }} dashboards, about
{{ s.observability.metric_history_days }} days of history. Upgrades run as reviewed plays (K3s, 2026-11-18; the database
operator, 2026-11-25); patches and digests merge themselves on green, and other dependency updates wait for the owner's click. Alerts reach a chat channel, not yet a person.
[Status](status.html), [Progress](progress.html)

**5. AI agents, in building and in running.** In development a frontier cloud model writes the changes, and every one
passes the same gates as a person's ([AI in development](ai-dev.html)). In production a small local model answers
questions about the cluster, read-only since 2026-11-25, and executes nothing ([the operations agent](aiops.html)).
Since 2026-12-07 the owner can ask a small hosted model for a second answer, after a filter in code and under hard caps;
nothing goes out automatically.

## Hybrid, on purpose: the best of both

Many teams want exactly this mix: the cloud's frontier features, and local control of data, compute and cost. Here
each part runs where it does best.

- **In the cloud, for its frontier features:** the frontier AI model that builds with us, the code host, this public
  site, the few CI jobs that hold a key or a write token, and a small hosted model that gives a second answer when the
  owner asks, after a filter in code (since 2026-12-07).
- **At home, under local control:** the cluster and its data, everyday CI, the small local model that watches the
  cluster, and the backups.
- **Why it pays:** cost and compute stay in our hands. When the hosted CI minutes and a $20 limit ran out, every pull
  request job moved home (2026-11-12), and a job that waits on no other started after a median of 1.2 minutes (read
  2026-11-20). [Academy: CI at home](academy-ci.html)
- **Not there yet:** running a copy on a cloud cluster is a planned test, never run; there is no off-site backup copy; and the code itself lives with the code host, while the frontier
  model sees what it is given.

## Don't code it. Declare it.

One of our habits in five words: write down what should be true, and let the platform keep it true. The cluster's setup is
files in git, and a hand edit is put back. The other half matters as much: code what must never go wrong.
[How we work](how-we-work.html#dont-code-it-declare-it)

## What we hold ourselves to

{% assign p = site.data.progress %}
Four aims and fifteen objectives, set in the platform's charter and sharpened on 2026-11-27 around the purpose above.
The fifteenth, physical protection, joined on 2026-12-07.
Each objective is a promise with a page of rules, and every rule names the check that would prove it. A rule counts as
built only when its check runs and passes, so most of them are aims today, and they are shown as aims. Counts on
{{ p.as_of }}: {{ p.counts.rules_built }} of {{ p.counts.rules_total }} rules built, {{ p.counts.rules_partly }} partly built,
{{ p.counts.rules_not_built }} not built ([Progress](progress.html)).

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

The key results score the work each quarter from 0 to 1: about 0.7 is a good score and 1.0 is the stretch, on purpose.
Three stretch rungs were added on 2026-11-27: all four of DORA's keys at the top band of the DORA report current at
scoring; every app change carrying a test, enforced; and five readers from outside who, given only this site for ten
minutes, say correctly what it is and why it is interesting. The key results are still a draft, and none has been scored
yet.

## Why it is worth your time

Seven findings, each with a number, **what was done about it**, whether that is proven, and a link to the full account.

- **Two replicas is a count, not a property.** Two cluster DNS replicas on two machines passed a pod-kill drill, then
  failed a real power-off: lookups on the other nodes stalled for 51.1 s. A throwaway cluster reproduced it in six runs of
  six. **Done:** DNS on every node, live on 2026-11-20, **proven** by a power-off on 2026-11-25 in which no lookup on another
  node failed.
  [Lesson 15](lessons.html#15-highly-available-on-paper-is-not-highly-available)
- **Failover timings, fails included.** A database primary kill under a write probe took 48.6 s against a 30 s target,
  because the connection pooler cached a failed login for 15 s. **Done:** the pooler no longer holds on to a failed login;
  the re-run took 27.9 s, a pass with a thin margin. No acknowledged write was lost in the software drills. [The table, piece by piece](reliability.html#the-scenarios-and-how-each-piece-fared)
- **An upgrade that kept the uptime and lost the guarantee.** On V1.0 a PostgreSQL major-version cutover with no
  maintenance window silently dropped synchronous commit. For 23 days the databases were asynchronous while this site said
  no committed write could be lost. An audit found it, not an alert. **Done:** the same morning (2026-10-09) synchronous
  commit and the other lost settings were restored and read back on every primary, and a guard now fails a new cluster
  that lacks a setting its predecessor had. On the new platform it was seen working once, in a power-off (2026-11-19).
  [The account](history.html#the-upgrade-that-kept-the-uptime-and-lost-the-guarantee)
- **Seven controls that were deployed, green and doing nothing.** One of them: a reboot daemon checked a path inside its
  own container and reported hourly, for weeks, that no reboot was needed, while 16,002 patched-but-not-running findings
  piled up. **Done:** each was fixed on V1.0. The lasting fix, every control reporting when it last acted and an alert
  when it goes quiet, is a written rule on the new platform and **not built yet**.
  [Lesson 5](lessons.html#5-believing-status-output-repeatedly) and
  [the measurement traps](devsecops.html#6-measurement-traps-found-by-checking)
- **A quorum loss that nothing detected.** A mains drop of under a minute crashed two of three control-plane machines. For
  9 minutes 12 seconds the survivor was one vote short of a quorum, and nothing monitored the state store. A person felt
  the lights go out. **Done:** state-store alerts on V1.0 (2026-09-03). **Not yet done on the new platform:** the state
  store is not watched; carrying the alerts over is an open plan item. [The post-mortem, in full](incident.html)
- **CI on old desktops, one throwaway virtual machine per job.** Every pull request job runs at home since the hosted
  minutes and the $20 limit ran out. A job's machine takes one job, holds no secret and has no route out except an
  allow-list proxy and DNS. **Done:** this is itself the fix for running out of hosted minutes. 470 jobs in five days; a job that waits on no other started after a median of 1.2 minutes.
  [Academy: CI at home](academy-ci.html)
- **What the AI got wrong, counted.** On V1.0 a request for an AI review was rejected by the code host while the job
  stayed green: none of 41 pull requests had the review this site said was required. An operations agent wrote "critical"
  in 79 of 96 summaries, with no critical alert firing in 69. **Done:** the agent's commands got argument validation, an
  approver list and an audit trail, and on the new platform it is read-only. This site stopped claiming a review that did
  not run; an independent reviewer is still owed.
  [AI in development](ai-dev.html#who-reviews-honestly), [the agent](history.html#the-agent-since-2026-10-26)

## What you can use it for

**The platform itself** is a product production platform: the whole path from an idea to an app that runs and stays up,
deciding what to build, building it, shipping it safely and running it. DevSecOps is the delivery and run layer of it, and
the most proven one; the product layer (testing an idea before building it, cutting it into small slices) is the youngest: [Product practice](product.html).
It is kept ready for any app, so that on the day an app matters, the app is the only thing that needs attention. Until
then it is a training system, on purpose. Today it carries one of three reference app backends (the
hazard-warning one: Spring Boot, with a Flutter client) and its login service. The embedded Linux image, a rover and
printed parts are the other workloads ([Applications of the platform](applications.html)). It is not a service anyone
else can use, and its repository is private.

**What you can take away:**

- **Code.** Four commented, MIT-licensed files in [`examples/`](https://github.com/schultzzznet/schultzzznet/tree/main/examples):
  an alert rule for a signal that sawtooths across its threshold, reboot-daemon arguments, a systemd timer trap, and a host
  CVE scan script with a self-test that shows its own bug. Also the
  [guard scripts](https://github.com/schultzzznet/schultzzznet/tree/main/scripts) that fail this site's build on a leaked
  hostname or a stale number.
- **Checks for your own cluster.** Does cluster DNS survive a machine that stops without warning, not only a pod kill?
  Does the pooler cache a failed login after a failover? Is every replica streaming? The mechanisms are on
  [Reliability](reliability.html) and [Lessons](lessons.html).
- **A drill method.** A probe as referee, a time target where a miss is a fail, an abort rule, a rehearsal on a simulated
  cluster first, and a single point counted as fixed only after a machine was powered off:
  [How we work](how-we-work.html#10-failure-scenarios-simulate-then-pull-the-plug), [Progress](progress.html).
- **Exercises for a laptop.** The same pull-based GitOps loop with kind and the flux command line in about 20 minutes, and
  an allow-list CI job with k3d in about ten: [Academy](academy.html).
- **A way of working with an AI model.** No exemption from the checks, a person approves what is merged, and review
  findings go to a second pass told to refute them: [AI in development](ai-dev.html),
  [lesson 13](lessons.html#13-what-outside-reviews-found).
- **A way of reporting.** Four status words (proven, built, planned, open), a date on every claim, *not measured yet* in
  place of a zero, retractions kept, and [a diff of V1.0 against V2.0](versions.html) that lists where the old one was
  better.

## The short account

**What else is here.** Beside the cluster: an embedded Linux image with signed A/B updates ([Embedded](yocto.html)), the
reference apps ([The apps](apps.html)), and printed parts built from source ([Printing](printing.html)). The platform
itself, with details and dates: [Platform](platform.html), [DevSecOps](devsecops.html), [Reliability](reliability.html),
and [Status](status.html) for what is proven, built, planned and open.

**Why it is built this way.** To prove it is possible: that one person, with AI doing much of the building and a person
approving what is merged, can run this whole stack well on the weakest hardware available. **The hardware is the handicap,
chosen on purpose:** retired laptops and small desktops (the ones audited date from 2011 to 2020). If it runs here it runs
anywhere, and any other hardware is an upgrade. And to learn as much as possible, hands-on, before the day a killer app
appears. Until then nothing is protected for uptime's sake; on that day production becomes the main line and the
experiments move to a branch.

**Where it stands.** The cluster is new; the platform is not. V1.0 ran for {{ hv.days }} days from {{ hv.first_commit }},
with a commit in every calendar month from December 2025 to November 2026 ([History](history.html), month by month, with
receipts in this public repository). On 2026-11-10 it was torn down, and the same six machines were rebuilt as a new K3s
cluster that day and the next: about {{ c.age_days }} days old by the count below, so no uptime is claimed, and
reliability is the aim, not yet a claim. The drills are in the *In short* block below and on
[Reliability](reliability.html). Two things it leaves out: one miss from the software drills
is still open (with both backup-plugin pods down the failover started late), and two failed lookups in the first soak of the
DNS fix are not explained. Single points proven fixed by a power-off: {{ ev.single_points_fixed }} of
{{ ev.single_points_accepted | plus: ev.single_points_fixed | plus: ev.single_points_open }} rows in the register
([Progress](progress.html)).

**No paying customers, no users and no load.** The synthetic load generator went with V1.0, and there is no public name.
Monitoring runs and has been read: merged on 2026-11-11 (its first live run failed on a missing-namespace defect in the
node exporter manifests, fixed the same day), two metrics replicas since 2026-11-19, and at the last reading
{{ s.observability.scrape_targets }} scrape targets up, {{ s.observability.alert_rules }} alert rules and
{{ s.observability.dashboards }} dashboards. Alerts reach a chat channel since 2026-11-16 (about six and a half minutes
after the machine went dark in the first power-off drill); nothing pages a person. **Not measured yet (2026-12-14):** alerts
reaching a person, and electricity cost. A figure below that cannot be measured yet says *not measured yet*. What V1.0
measured and corrected is on [History](history.html#v10-on-the-home-page-what-it-ran-measured-and-corrected), dated; none
of it is a claim about this cluster.

{% include in-short.html %}

## Where to start

| You have | Read |
|---|---|
| **2 minutes** | The *In short* block above, then *Recently* below |
| **How it got here** | [History](history.html): V1.0 from 2025-12-21 to 2026-11-10, month by month, the dated milestones, and receipts anyone can check |
| **What changed since V1.0** | [V1.0 and V2.0: what changed](versions.html): the diff list, area by area, with a status word on every V2.0 row |
| **How it works today** | [How we work](how-we-work.html): changes, secrets, admission, approvals, home CI, and the restore drill, each dated and marked proven or not |
| **5 minutes** | Add [the measurement traps](devsecops.html#6-measurement-traps-found-by-checking), seven controls that were configured, green, and inert (found on V1.0, retired 2026-11-10; the habit carries over) |
| **20 minutes** | Add [reliability](reliability.html), which describes the new platform's failure scenarios and the drills run against them (no uptime; the first machines were switched off on 2026-11-19), and [what outside reviews found](lessons.html#13-what-outside-reviews-found), which is about V1.0 (retired 2026-11-10) |
| **One story** | [One incident, in full](incident.html), from 2026-08-20 on V1.0 (retired 2026-11-10): a SEV1 quorum loss nothing detected, published because omitting it would be more impressive and less true |
| **An hour** | Add [the delivery chain](platform.html), the new platform and every machine around it (V1.0's chain is on [History](history.html#v10-delivery-the-satellite-and-the-old-chain)), and [the operations agent](aiops.html), read-only since 2026-11-25, with its alerts and daily live guards; [AI in development](ai-dev.html) is the cloud half of the AI story |
| **Security, end to end** | [The supply chain, link by link](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13), and [every machine and who may log in](platform.html#every-machine-in-the-estate-and-how-it-is-managed) |
| **A customer, or about to be one** | [Customers' corner](customers.html): dated security notices, known issues with their fix plans, how updates arrive, and how to report a problem. There are no customers yet |
| **Code** | [`examples/`](https://github.com/schultzzznet/schultzzznet/tree/main/examples), four extracted, runnable, commented artifacts, one with a self-test that demonstrates its own bug |
| **Tooling arguments** | [Why these tools, and what got rejected](choices.html) |
| **Hiring** | [What I'd do differently](lessons.html) is probably the most informative page here |
| **The rest** | [Quality and self-graded maturity](quality.html), [legal and regulatory posture](compliance.html), [the embedded side](yocto.html), [the mechanical side](printing.html), [live status](status.html), [where the work stands](progress.html), [what is moving now](now.html). Pages that still describe V1.0 (retired 2026-11-10) say so at the top or carry its dates |

## Recently

What changed, newest first. Each line is dated, the full account is on the page it links to, and
a check fails the build if this list stops being recent.

<ul class="recently">
{%- for r in site.data.recently %}
  <li><strong>{{ r.date | date: "%-d %b" }}.</strong> {{ r.text | markdownify | replace: "<p>", "" | replace: "</p>", "" | strip }}</li>
{%- endfor %}
</ul>

## Right now

Measured **{{ s.generated_at }}** by a script that queries the running cluster, not typed in.
How each figure is counted is on [the status page](status.html). This is a snapshot of a cluster that
was built on 2026-11-10: it says what exists, never how long it has stayed up.

{% assign ready_color = "2EA44F" %}{% if c.nodes_ready != c.nodes %}{% assign ready_color = "D9534F" %}{% endif %}
{% assign kust_color = "2EA44F" %}{% if rc.kustomizations_ready != rc.kustomizations %}{% assign kust_color = "D9534F" %}{% endif %}
![nodes ready](https://img.shields.io/badge/nodes%20Ready-{{ c.nodes_ready }}%20of%20{{ c.nodes }}-{{ ready_color }}?logo=kubernetes&logoColor=white)
![control plane](https://img.shields.io/badge/control%20plane-{{ c.control_plane }}%20servers-419EDA)
![pods](https://img.shields.io/badge/running%20pods-{{ c.pods_running }}%20of%20{{ c.pods_total }}-326CE5)
![reconciler](https://img.shields.io/badge/Kustomizations%20Ready-{{ rc.kustomizations_ready }}%20of%20{{ rc.kustomizations }}-{{ kust_color }})
![postgres](https://img.shields.io/badge/PostgreSQL%20instances%20ready-{{ db.instances_ready }}%20of%20{{ db.instances }}-4169E1?logo=postgresql&logoColor=white)
![policies](https://img.shields.io/badge/admission%20policies-{{ ad.policies_ready }}%20of%20{{ ad.policies }}-575757)
![fleet](https://img.shields.io/badge/fleet-{{ c.cores }}%20cores%20%C2%B7%20{{ c.ram_gb }}%20GB-575757)

Also in that run: {{ c.namespaces }} namespaces, {{ c.restarts_total }} container restarts since the
cluster was built (23 of them by 2026-11-11: the reference app's two pods restarted ten times each during the bring-up, one control-plane server's virtual-address pod twice and the tracing pod once, no cause verified; the failure drills since then kill pods on purpose),
{{ ad.network_policies }} network policies across {{ ad.tenant_namespaces }} tenant namespaces,
{{ db.backups_24h }} database backups completed in the last 24 hours, {{ db.backups_failed }} failed among
{{ db.backups_total }} on record, and WAL archiving on {{ db.archiving_clusters }} of {{ db.clusters }}
database clusters. The latest restore drill (recorded {{ ev.restore_drill_home_last }}, result
{{ ev.restore_drill_home_result }}) and the default-deny probe ({{ ev.default_deny_probe_home_date }}, result
{{ ev.default_deny_probe_home_result }}) are recorded results, not live checks.

| Measured on the new cluster | State at the generation time above |
|---|---|
| Metric scrape targets up | {{ s.observability.scrape_targets }} |
| Alert rules loaded | {{ s.observability.alert_rules }} alerting rules and {{ s.observability.recording_rules }} recording rules; they reach a chat channel (built 2026-11-16), and alerts reaching a person are **not measured yet** |
| Dashboards | {{ s.observability.dashboards }} (committed to git) |
| Metric history held | about {{ s.observability.metric_history_days }} days (the shorter of the two metrics replicas; the second is new since 2026-11-19) |
| Storage replication | none: node-local volumes only (a reviewed trade; replicated block storage is planned again, decision record first, kept on 2026-11-22) |
| Off-site backup copy | none (open). A second copy on the house NAS pulls from the store since 2026-11-24, and the newest backup restored from it that day |
| First-party images that verify against the release key | admission checks this at creation; a count is **not measured yet** |

**The three outside-referee badges are retired.** The scheduled-jobs heartbeat and the two public-endpoint
uptime probes graded V1.0 from outside it. Their monitors were paused when V1.0 was torn down on 2026-11-10, and there is no public endpoint for a probe to watch. Since 2026-11-16 one outside referee is back: an
off-site dead-man's switch on the alert heartbeat, which noticed a planted silence in about ten minutes in its test. It tells the owner, not this page, so the figures above are still the cluster describing itself, and the page says so.

## None of this is a demo

The repository for the platform is {{ rp.age_days }} days old, with {{ rp.commits }} commits, and it is a **new,
private repository started on 2026-11-05**. It follows the old one, kept as a record, whose {% include thousands.html n=hv.commits %} commits run from
{{ hv.first_commit }} to {{ hv.last_commit }}, with {{ hv.merged_prs }} merged pull requests; V1.0 itself was torn down on
{{ hv.retired }} ([History](history.html)). The **current cluster is {{ c.age_days }} days old** and has no uptime to boast about. The one
before it, V1.0's last k3s build, ran from {{ hv.last_cluster_built }} to {{ hv.retired }} and was torn down on purpose;
before that came an earlier k3s build from 2026-04 and a Docker Swarm cluster until 2026-06-09. That is not a hole
in the record, it is the record. Components are meant to be disposable, and
several have been disposed of. What has persisted is the practice around the cluster, not the cluster.

The chains here are meant to be wired end to end: commit, CI-built artifact, signed image, admission, and a reconciler
that pulls the result in; backup, then restore drill. As of 2026-11-26 I have seen the first of these
run on the new cluster ({{ rc.kustomizations_ready }} of {{ rc.kustomizations }} Kustomizations Ready), nightly backups complete, two
restore drills pass (2026-11-10 and 2026-11-15, with limits, described in [how we work](how-we-work.html)) and a third end partial
(2026-11-24: the newest backup restored from the store and from the NAS copy, an older one stopped at a log segment the store
could not serve), database failovers under a write probe in the failure drills of 2026-11-16 and 17, a second backup copy on
the house NAS (since 2026-11-24), and one single point of failure, cluster DNS, proven fixed by a power-off (2026-11-25). Of five
power-off drills, two passed, two were partial and one failed. I have **not** seen an alert page a person, a failover under
real load, or an off-site backup copy. Device heartbeats were retired for now on 2026-11-22. The satellite application is not running. It is a home-built platform
with {{ c.nodes }} bare-metal nodes from retired laptops and small desktops, run with production habits and with no production duties.

The cutover gate (the checklist that must pass before this cluster is treated as the platform) has **not** been passed.
The status register is the current maturity claim, not V1.0's self-grades: on 2026-11-26 it counts 12 steps and 110 rules
(3 built, 20 partly built, 87 not built); [Progress](progress.html) has today's count.

## A testing ground, not yet load-bearing

On V1.0 this was both a testing ground and load-bearing. Today only the first is true: nobody depends on
the new cluster. These pages describe *a* way through, written down with the
alternatives passed over, and each rejection names the condition that would change the
answer, because a rejection without a reopen-trigger is just an opinion. The damage would
be getting stuck: settling into caution before there is a reason to, so that nothing more is learned. The reason, when it comes, is a killer app; on that day production becomes the main line on purpose.

## The whole thing, on one screen

Status as of 2026-11-26, with the CI builders of 2026-12-10 and the signature check of 2026-12-13. Every box exists and runs.

```mermaid
flowchart TB
  subgraph DEV["Development, off-cluster"]
    WS["workstation<br/>+ cloud model as reviewed peer"]
    GH["GitHub<br/>pull request, checks"]
    CI["CI<br/>a fresh VM per job on four home builders<br/>hosted only where a key is needed"]
    REG["image registry<br/>+ CI-built artifact"]
  end

  subgraph K3S["Six nodes: 3 servers with etcd (also run workloads) + 3 laptop agents"]
    FLUX["Flux<br/>pulls the signed artifact<br/>checks its signature"]
    ADM["admission engine<br/>refuses unsigned or unlisted images"]
    TEN["tenant namespaces<br/>default-deny"]
    APP["Warn + the pipe view<br/>+ 3-instance PostgreSQL"]
  end

  subgraph OFF["Outside the cluster"]
    S3["S3-compatible store<br/>on a small always-on Mac"]
    NAS["second copy<br/>on the house NAS<br/>no off-site copy"]
  end

  WS --> GH --> CI --> REG
  REG --> FLUX
  FLUX --> ADM --> TEN
  TEN --> APP
  APP -->|"nightly backup + WAL"| S3
  S3 -->|"pulled by the NAS"| NAS

  style OFF fill:#f5f5f5
```

Left out to keep the picture to the delivery and data chains: the monitoring stack (merged 2026-11-11, read since), the
public edge (configured from git since 2026-11-25, and it publishes nothing), the outside referees (a dead-man's switch on
the alert heartbeat since 2026-11-16, and a probe board that runs the public attack cases from outside since 2026-11-25) and
the operations agent (back since 2026-11-25, read-only). The embedded devices update themselves and no longer report to the
cluster (heartbeats retired for now on 2026-11-22). No vulnerability tracker (by choice) and no scheduled fault injector exist. V1.0's
picture is described in words on [History](history.html#v10-on-the-home-page-what-it-ran-measured-and-corrected).

## What it costs

| | |
|---|---|
| **Hardware** | The {{ c.nodes }} cluster machines, the four CI builders and the small computers around them, all retired or second-hand: laptops, small desktops, two 2013 all-in-ones and single-board computers. Old on purpose: the handicap is the point, because if it runs here it runs on anything better. It also cost next to nothing. |
| **Software licences** | **Zero.** Every tool is open source, a community edition, or a free tier. That is a standing constraint, and a filter: a tool that cannot be self-hosted for nothing does not get evaluated on features. |
| **Power** | One measurement exists. V1.0 (retired 2026-11-10), 2026-10: fixing the frequency governor on the two busiest nodes cut about 13.1 W continuously (about 115 kWh/year). It was measured with the CPUs' own energy counters, **not re-measured** on the new cluster, so no power figure is claimed for it. |
| **Time** | Evenings and weekends, over months. The up-front cost is real: {{ rp.adrs }} decision records so far in the new repository, refusing shortcuts that would have worked in the short run. |
| **Cloud spend** | Not zero any more. The included hosted CI minutes ran out on 2026-11-09 and a $20 budget began to be spent, at about $0.15 per hosted gate. Since 2026-11-12 every job runs at home on a fresh virtual machine per job, and a hosted runner is used only where a secret forces it, such as publishing and signing. The Mac runners were retired on 2026-11-10. Status: built; the saving is not measured. |

**One thing is not free.** The frontier AI used as a development peer is a paid
subscription. It reaches the running cluster only through plays, upgrades and drills run on the owner's go, each with a run
record. The largest cost of all
was **re-deriving context**, which is why the working agreement, the decision records and the
rolling state note exist.

## The apps

The load the platform is meant to prove itself against: **Loc8** shares location inside invite-only groups, **Warn** maps
road hazards people report, **Talk** is a messenger with live events, and the **pipe view** shows the platform's own CI
line. **Live at home (2026-12-27), used by their owner only:** Warn, with a new phone app since 2026-12-26; the pipe view since
2026-12-01; Loc8 since 2026-12-15; and Talk since 2026-12-22, not end-to-end encrypted yet. **Decided, not built:** a web
page for Warn beside its phone app. None is a product: none is
in an app store, and the clients talk to a private home cluster. [The apps page](apps.html) has what runs and how they sign in; V1.0's
screenshots and the bug that signed people out for the wrong reason are on
[History](history.html#v10-apps-what-loc8-warn-and-talk-did).

## Repositories

Nine repositories show active work. **The platform is now a new private repository** ({{ rp.commits }} commits since it
was started on 2026-11-05, as of {{ gen_date }}); the old one ({% include thousands.html n=hv.commits %} commits from {{ hv.first_commit }} to {{ hv.last_commit }}, see [History](history.html)) is kept as a record and receives no platform changes. The embedded Linux layer, a
satellite application and the mechanical repository also get attention on this site; the rest are
a mowing robot, a drone swarm, a rover platform, a video rover and an i.MX8 layer. Commit
counts, as of {{ gen_date }}: embedded Linux {{ hw.yocto_commits }},
mechanical {{ hw.printing_commits }}, mower {{ hw.mower_commits }}, rover platform
{{ hw.rover_platform_commits }}, video rover {{ hw.video_rover_commits }}, i.MX8 {{ hw.imx8_commits }}.
They shared a registry, signing keys and a vulnerability tracker on V1.0; on the new
one the registry and signing exist; there is no vulnerability tracker, by choice (a trial was dropped), and an SBOM store
is planned.

The satellite was the proof, on V1.0, that **an application does not have to live in the
platform's repository to run on it.** It brought two files, a Dockerfile and a conformant
manifest. **It is not running on the new cluster** (as of 2026-11-26: not redeployed, and not in the new platform's inventory), so "deploys from outside" is a statement about
the past until it is. *History:* V1.0's repository name was a fossil: it began on Docker Swarm and ran on k3s
from some point on, and renaming would have broken every inbound link.

---

## What is actually running

All of this was read from the cluster or its records on 2026-11-11 and checked against the platform's records on 2026-11-26, unless it says otherwise.

- **{{ c.nodes }} nodes**: three control-plane servers with embedded etcd, and three laptop agents. The servers carry **no
  taint**, so they also run workloads. The hardware spans old laptops to newer small desktops; the
  heterogeneity is deliberate. Placement labels (CPU class, disk class, disk health) existed on the previous
  platform; I have *not re-read* them on this one and claim nothing about them. (proven 2026-11-11: nodes, roles)
- **Storage: node-local volumes are the only storage class.** Replicated block storage is planned again (kept on 2026-11-22, a decision record first). That is
  a reviewed trade: replication is left to the database layer, which keeps three copies of its own data. The cost is that a
  volume dies with its machine. (proven 2026-11-11: one default class, read back)
- **Databases: {{ db.clusters }} PostgreSQL clusters (the reference app's and the login service's), {{ db.instances }} instances, three per cluster on three nodes, PostgreSQL {{ db.postgres_major }}**, each with a
  connection pooler in front (the login service, though, connects to its database directly). Quorum-synchronous commit (the spec asks for one synchronous standby with required durability) was seen working once, for the reference app's database, in the power-off drill of 2026-11-19: with one standby's machine off, the primary kept committing through the other (the login database's not yet seen). V1.0 read its own back on 2026-10-09. Backups go through the barman-cloud plugin to an S3-compatible store
  on a small always-on Mac outside the cluster, and since 2026-11-24 the house NAS pulls a second copy from it; there is no off-site copy (open). Restore drills passed on 2026-11-10 (the app's database) and 2026-11-15 (the login service's), with limits (proven, with limits; see [how we work](how-we-work.html)). A third, by hand on 2026-11-24, was partial: the newest backup restored from the store and from the NAS copy, and an older one stopped silently at a log segment the store listed and could not serve. The database operator was upgraded live on 2026-11-25: every database and pooler pod rolled in under two minutes with one switchover per database, and no probed request failed. Killing a primary under a write probe lost no acknowledged write (2026-11-16 and 17); the first such kill missed its 30-second target at 48.6 s and found the pooler flaw, and after the fix it came back in 27.9 s (proven 2026-11-17, a thin margin).
- **Identity: the login service runs two replicas in production mode on its own three-instance database** since 2026-11-15 (a pod kill passed on 2026-11-16). Account deletion is live since 2026-11-16. The Warn app signed in through it once, on 2026-11-16, on the owner's word; a sign-in started on one replica and finished on the other has not been shown.
- **Tracing: a collector and a Tempo instance with its own disk**, both scraped, with alerts on dropped spans. On a throwaway cluster in CI the gate finds the trace of its own request; on the home cluster no trace has been looked up yet (built).
- **A supply chain with teeth, and the qualification.** The admission engine, in refuse mode and with three replicas since 2026-11-25, rejects unsigned CI-built images and
  vendor images that are not on a list or not pinned by digest; since 2026-11-21 it also refuses pods that break the baseline pod rules. Unsigned CI-built images were refused on a local test cluster on 2026-11-07, and one
  off-list refusal on the real cluster is recorded in the history of 2026-11-10 (proven 2026-11-10, one case). On 2026-11-11 two policies read as Ready on the cluster: that is a state read, not a new refusal. **Vendor images are not
  signature-checked** (open): the list and the digest pin are the control; a keyless check of the four vendors that sign
  runs in report-only mode. **The delivery artifact is signed** since 2026-12-08, and Flux checks the signature before it
  applies anything since 2026-12-13. CI scans each image of ours and attaches a bill of materials (SBOM) and a provenance
  record before signing. Our pinned images are rescanned daily, every running image weekly since 2026-11-28 and daily since 2026-12-15, and a failed
  scan of those alerts a chat channel. There is no vulnerability tracker, by choice. Renovate merges patches and digests on
  green; every other update waits for the owner ([the whole chain](devsecops.html#the-supply-chain-end-to-end-read-2026-12-13)). The regulatory picture (CRA, GDPR,
  app-store labels) is on [the compliance page](compliance.html).
- **Not live on 2026-12-14:** any alert that pages a person (alerts reach a chat channel), any public name or HTTPS (the edge
  publishes nothing), replicated storage, an off-site backup copy, scheduled host patching, a second Linux distribution in the
  host rehearsal, the host pull timer, any action by the operations agent (it reads only), scheduled fault injection, a
  vulnerability tracker (by choice), and the no-login rule on the nodes (decided, not
  built). *Update 2026-12-27:* the pipe view, Loc8 and Talk run at home, for their owner only, and the three phone apps use HTTPS, on the owner's own devices only. Nothing is open to the public.
**Maturity:** use the status register: on 2026-11-26 it counts 12 steps and 110 rules (3 built, 20 partly built, 87 not
built). V1.0's figures are on [History](history.html#v10-in-detail).

**Security is structural, not a layer at the end,** and on the new repository some of it is now enforced. As of 2026-11-11 `main` is
protected: a pull request and the checks run are required, history stays linear, force pushes are blocked, and the rules bind
administrators (proven 2026-11-11, setting read back; read again on 2026-11-26, unchanged). Required checks on `main` were two on 2026-11-26: the main check and the objectives line. The aggregate gate was deliberately not required: a red result from a cancelled run beat a green re-run in a test. *Update 2026-12-14:* it is the third required check since 2026-12-10, and four risk tiers with the owner's go on the higher two are decided, not built ([How we work](how-we-work.html#the-four-risk-tiers-decided-2026-12-08-not-built)). **Review is not enforced.** Required approvals are 0. A scheme of an owner's approval on
important changes and a reviewer agent's on the rest was accepted on 2026-11-23, and the reviewer account it needs was never
created, so it is not in use. A single person authors and merges. 76 of the first 77 commits, over the first six days, came through a pull request.
Details are in [DevSecOps](devsecops.html) and [how we work](how-we-work.html).

Concrete addresses, machines and topology stay in the private repository. What is here is
the shape and the reasoning.

---

## AI, and where it stands

AI on every side was the plan, held to the same bar as everything else: **assert the property, do not trust the report.** As of 2026-11-26,
two of the three roles exist, the second only as a reader.

**Development time: a cloud model, in the loop (present).** Every repository,
including the words on this page, is built with a cloud LLM as an engineering peer, working
from a written agreement and persistent memory of decisions made. Its changes go through the same pull requests and checks as any other;
all 320 commits to the new repository by 2026-11-26 carry its co-author line. That is enforced for the pull request and the
checks, not for approval (see above), and I have not audited that every change was reviewed. It also runs plays, upgrades and
drills against the live cluster, only on the owner's go and each with a run record. [The fuller account is on its own page](ai-dev.html), including the time it confidently told a
reviewer two things about this platform that were not true.

**Run time: a reader, since 2026-11-25.** The operations agent runs again on the small always-on Mac, deployed from a merged
commit, and reads the cluster with a read-only token. Its remote shell was switched off at deploy time and refused one call,
and it answered one question about the cluster correctly. That it cannot act is shown for that one path only. Since then
(as of 2026-12-07) three alerts watch it and each has fired once, it reads logs only as summaries written by
code, the first vote on its posts is recorded while the monthly graded sample is not built, and the owner can ask a small
hosted model for a second answer, after a filter in code and under hard caps ([the agent's page](aiops.html#the-second-answer-live-7-december-2026)).
*Update 2026-12-14:* on 2026-12-12 an update of the agent's language runtime silently took away its network permission on
the Mac, and for 14 hours every read of the cluster failed while the agent still looked healthy. Since 2026-12-14 an alert
fires when its last good read of the cluster is more than two hours old. Its V1.0 form, with a local model, a narrow write
path and a cloud reader that graded its posts, is described, dated, on
[History](history.html#v10-operations-agent-a-narrow-audited-write-path).

---

## The stack

Standard, open-source tooling, so each choice maps onto what you would reach for in a
datacentre. Deliberately a table, not a badge wall: badges overclaim, and several that used
to be here did. Status as of 2026-11-26; the CI, entrance, change, secrets, supply-chain and applications rows read
2026-12-13.

| Layer | What runs | Qualification |
|---|---|---|
| Platform | K3s, the current minor (containerd, embedded etcd, flannel with the WireGuard backend, CoreDNS on every node, Traefik, kube-vip), Ansible for the hosts, local VMs for rehearsal | The "retired laptops" part is literal. Upgraded live by a play on 2026-11-18 (partial: a network policy gap showed after). Rehearsal covers one distribution; a second is not live |
| CI | A home runner controller that starts one throwaway VM per job on four old home machines, with an allow-list proxy and DNS as the only way out, an image mirror and a package cache; hosted runners for the jobs that hold a key | Every pull request job at home since 2026-11-12; four builders since 2026-12-10; the caches applied 2026-12-11, records owed |
| Public entrance | The VPN service's public tunnel (Funnel) to a proxy on a small edge computer, then the ingress | Configured from git since 2026-11-25; publishes nothing. Private names first, then public (decided, not built) |
| Data and identity | Node-local storage (no Ceph), CloudNativePG with the barman-cloud plugin and PgBouncer, an S3-compatible store (Garage) on a small Mac outside the cluster with a second copy on the house NAS, Keycloak (two replicas, own database, since 2026-11-15) | No off-site copy; failovers drilled 2026-11-16 and 17; two power-offs of a machine holding a database standby on 2026-11-25 lost no row (both partial, for other reasons) |
| Change and secrets | Flux from a CI-built artifact, SOPS with age | The artifact is signed since 2026-12-08, and Flux checks the signature since 2026-12-13. The recovery key went into a password manager on 2026-11-26; a decrypt with the workstation off has not been tried (open) |
| Supply chain | cosign, Kyverno admission (Deny, three replicas), Syft and Grype in CI, gitleaks, Renovate, pre-commit | Renovate: patches and digests merge themselves on green after a 3-day cooldown (first on 2026-12-08), the rest wait for the owner. Six images signed with SBOM and provenance attestations. Vendor signatures checked in report-only mode. Our pinned images and, since 2026-12-15, every running image rescanned daily. No tracker, by choice (read 2026-12-13) |
| Observability | Prometheus (two replicas since 2026-11-19), Alertmanager, Grafana, Loki with a log agent, Tempo, an off-site dead-man's switch | Built: merged 2026-11-11, first live run failed on a manifest defect, fixed the same day; alerts reach a chat channel, nothing pages a person |
| Applications | Java 25 and Spring Boot 4 for the app services, Flutter for the phone clients, the pipe view as a page in the browser; a web page for Warn decided | Warn, the pipe view, Loc8 and Talk live at home (2026-12-26), used by their owner only; no load |
| Embedded | Yocto, RAUC signed A/B OTA, Raspberry Pi | Unchanged; the heartbeat to the cluster was retired for now on 2026-11-22 |

Workflow-status badges are deliberately absent: the project repositories are private, so
their badges return 404 to anyone but me, and a badge nobody else can verify is decoration.

---

## V1.0 (retired 2026-11-10)

*Moved on 2026-12-14.* V1.0's figures, its corrections of 2026-10-09 and 2026-10-27, what it ran, its AI and what became
of it are kept whole and dated on
[History](history.html#v10-on-the-home-page-what-it-ran-measured-and-corrected). V1.0 was torn down in stages after a
base backup of every database, and the machines now run the new cluster. None of its 257 alerts, 74 mechanisms or 16
power-off proofs was carried over, and the cutover gate is not passed. The current maturity claim is the status
register: 3 of 109 rules built on 2026-11-10, 3 of 110 built and 20 partly built on 2026-11-26 ([Progress](progress.html)
has today's count).

---

## Open owner items

The current list, kept up to date on every change of state, is on [Now](now.html) under *Waiting for the owner*. On
2026-12-14: whether the build-speed focus is over and which order of work holds after it; the go for the location app
on the home site, after the owner's walks with the phone; the second power-off drill again, once both new apps run at
home; and a decrypt of the secrets with the workstation switched off, the last step of key custody.

---


## Never done, by design

Nothing here describes a finished artifact. The loop is the same on every page:

> **ship → observe → learn → harden → prove → repeat.**

It has no last iteration, and this site does not claim one.

> *The age of agents has brought us endless execution. Every idea, every hunch, every
> experiment is now within immediate reach. Working with agents truly is magic — in the best
> possible sense of the word. What a time to be alive. Nay, what a blessing.*
> — DHH, [Endless execution](https://world.hey.com/dhh/endless-execution-4157e065) (August 2026)

<sub>Written for this public site rather than copied from the private repository, and checked
on every commit by a guard that fails the build on hostnames, addresses and credential
paths. Starting clean is cheaper than scrubbing.</sub>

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
