# Christian Schultz

**Software product developer and development manager, backed by real hands-on work: product, development, production,
security and hosting, with AI at both ends, scaled for teamwork and happy customers.**

> A software platform so solid that we can spend our time on products customers love.
>
> Agile from idea to running app and back again: small steps, AI agents in every one, and a person who decides. Open
> source, running at home on retired laptops.

It began with one app that needed somewhere to run. Today the platform carries three phone apps, and one person uses them: me.

- **[Loc8](https://schultzzznet.github.io/schultzzznet/apps.html)** shares your location inside small groups you choose.
- **[Talk](https://schultzzznet.github.io/schultzzznet/talk.html)** has groups, chat and events with a live map. It is not end-to-end encrypted yet; that comes
  before anyone else gets in.
- **[Warn](https://schultzzznet.github.io/schultzzznet/apps.html)** says road hazards out loud, also with the phone locked.
- **[The robot](https://schultzzznet.github.io/schultzzznet/mower.html)** is an indoor LEGO model that draws on the floor. A real robot mower is being rebuilt next;
  it has not cut any grass. You can [draw something for the robot](https://schultzzznet.github.io/schultzzznet/draw.html).

**Product work comes first now.** On 2026-12-23 I judged that there was too much platform and too little product. The aim is
a killer app: one app worth running as a product for years. It is not found yet, and there are no paying customers.

Everything is written up at **<https://schultzzznet.github.io/schultzzznet/>**. Start with [the apps](https://schultzzznet.github.io/schultzzznet/apps.html),
[how we work](https://schultzzznet.github.io/schultzzznet/how-we-work.html), [what I'd do differently](https://schultzzznet.github.io/schultzzznet/lessons.html)
or [what changed recently](https://schultzzznet.github.io/schultzzznet/#recently).

## Now

What is moving this week, from the same data file as [the Now page](https://schultzzznet.github.io/schultzzznet/now.html).

<!-- now:start -->
<!-- Written by scripts/build-now.py from docs/_data/now.yml; edit the data file and run it with --write. -->

*As of 2026-12-29 09:00 UTC. Updated on every change of state; the full board, with what was done recently, is on [Now](https://schultzzznet.github.io/schultzzznet/now.html).*

**2 of 12** build-order steps done; **4 of 133** objective rules built (33 partly); **21 of 28** drills on the home site passed; **1 of 30** single points of failure fixed (14 open).

**Running now:**

- Every page here is being read against what really runs, and made shorter. The first pages are done; apps and privacy come next.
- The chat app's database joined the weekly restore test on 2026-12-28 and passed its first run, started by hand.
- The chat app is in daily use on the owner's own accounts. Events planned ahead are on the phones and are tried next.
- The location app and the road-hazard app are in daily use by their owner, on two phones, to find what breaks in real life.
- The admin page for the three phone apps cannot be opened yet. It will never show messages or places ([its limits](https://schultzzznet.github.io/schultzzznet/apps.html#one-admin-page-and-what-it-cannot-see)).
- A real robot mower has been opened and measured, and a second test rover is planned around its motors. The first one stays as the reference ([The robot mower](https://schultzzznet.github.io/schultzzznet/mower.html)).

**Waiting on the owner:**

- Two tests of the road-hazard app: the same hazard said again after driving far away and back, and the notice that the app has stopped, on a real phone.
- A sensor test on the robot mower's motors, before their controllers are bought.
- An outside reader for this site, before the quarter ends.

**Next, in order:**

1. Decisions about known flaws move to an open format in git that the build and the daily scan both obey ([DevSecOps](https://schultzzznet.github.io/schultzzznet/devsecops.html#a-decision-about-a-flaw-written-once)).
2. The quarter's goals are scored honestly at its end; the delivery-speed figures go on this site first.
3. The waiting software updates are taken one at a time, the low-risk ones first.
4. The battery is measured again over a night, now with the GPS modes on.
5. The chat app gets friends: pick them into a new group, and they join with one tap.
6. Later the road-hazard app gets a web page next to its phone app.

<!-- now:end -->

## What went wrong, and what we did

Every miss is published with a date, the fix, and whether the fix is proven.

- **Two copies were not enough.** Two cluster DNS replicas passed a pod kill; then a power-off stalled lookups for 51 seconds.
  DNS now runs on every node, proven by a power-off on 2026-11-25.
  [Lesson 15](https://schultzzznet.github.io/schultzzznet/lessons.html#15-highly-available-on-paper-is-not-highly-available)
- **An upgrade kept the uptime and lost the guarantee.** A PostgreSQL upgrade silently dropped synchronous commit. For 23
  days this site promised no lost writes, and it was not true. An audit found it, not an alert. Restored, and guarded.
  [The account](https://schultzzznet.github.io/schultzzznet/history.html#the-upgrade-that-kept-the-uptime-and-lost-the-guarantee)
- **Seven controls were green and did nothing.** Each is fixed. The lasting rule, that every control reports when it last
  acted, is not built yet. [Measurement traps](https://schultzzznet.github.io/schultzzznet/devsecops.html#6-measurement-traps-found-by-checking)
- **A database failover took 48.6 s against a 30 s target.** After a fix, 27.9 s. With the machine switched off, writes still
  stopped for about 74 s (2026-12-03); that is open. [Drills](https://schultzzznet.github.io/schultzzznet/progress.html#drills)
- **The AI review that never ran.** This site called it required; it had run on none of 41 pull requests. The claim is
  gone; an independent reviewer is still owed. [Who reviews](https://schultzzznet.github.io/schultzzznet/ai-dev.html#who-reviews-honestly)

Earlier claims that were false are listed on [History](https://schultzzznet.github.io/schultzzznet/history.html#corrections-2026-10-09).

## What is not there yet

- **Zero loss is not promised.** No drill on the current cluster lost an acknowledged write, but that is a result, not a
  guarantee. There is a third backup copy outside the house since 2026-11-17, from which no restore has been
  tried. Point-in-time recovery and a
  total-loss restore are untested.
- **Not highly available throughout.** The register of single points holds 30 rows: 15 accepted, 1 fixed and 14 open. A row is
  fixed only when a machine is switched off and the app goes on. [Reliability](https://schultzzznet.github.io/schultzzznet/reliability.html)
- **A new pod is open for one to three seconds** before its network rules apply (probe failed 2026-11-10).
- **Alerts reach a chat channel; nothing wakes a person.**
- **Not built or not tried:** scaling on request rate, and a run on a cloud provider's managed Kubernetes. We do not claim that
  it would move there unchanged.
- **Not long-lived.** The current cluster dates from 2026-11-10. The platform dates from 2025-12-21;
  [V1.0](https://schultzzznet.github.io/schultzzznet/history.html) ran until 2026-11-10, with 2,051 commits and 226 merged pull requests.

## The numbers

Written by `scripts/gather-stats.py` in the site repository, from commands run against the
cluster. What each figure counts, and the command behind it, is on the
[status page](https://schultzzznet.github.io/schultzzznet/status.html).

<!-- stats:begin -->
| Figure | Value |
| --- | ---: |
| Nodes (Ready) | 6 (6) |
| CPU cores | 48 |
| Memory | 99 GB |
| Pods running | 91 |
| Kustomizations ready | 37 of 37 |
| Helm releases ready | 4 of 4 |
| Admission policies ready | 6 of 6 |
| Tenants with default-deny (structural count) | 17 of 18 |
| Database instances ready | 12 of 12 |
| Backup objects completed in the last 24 hours | 6 |
| Latest restore drill on the home site | 2026-12-16, pass |
| Single points accepted, fixed, open | 15, 1, 14 |
| Alert rules | 128 |
| Decision records | 26 |
| Run records (pass of total) | 137 of 197 |
| Test definitions (counted, not run) | 354 |
| CI workflows | 30 |

*Measured 2026-12-26T07:56:35Z by `make stats`. What each figure counts, and the command behind it: [the status page](https://schultzzznet.github.io/schultzzznet/status.html).*
<!-- stats:end -->

## Objectives and key results, Q4 2026

*Set 2026-10-31, before the platform change of 2026-11-10; figures in them were measured on V1.0. Scored 0.0 to 1.0 as written
in early January 2027, misses included. Around 0.7 is a good quarter.*

**1. Learn as much as possible, hands-on, on the running system.**

- Three of the next tools learned to their own test: tracing (OpenTelemetry and Tempo), an AI evaluation framework, and a
  GitOps controller.
- The choice between a pull controller and push-on-merge made by 1 December, from what was measured.
- Each one written up here with its measured result.

**2. Push it to the edge on the weakest hardware, to prove it holds.**

- The cause of the 5, 10 and 15 second request stalls named by measurement, and DNS lookup loss below 0.5 % on every
  machine (about 7 % on the two oldest today).
- Fault injection firing on its schedule again, for at least four consecutive weeks (its own safety gate has kept it
  paused since 13 October).
- One drill that powers a machine off, run end to end.

**3. AI all over, measured, not trusted.**

- The first person-graded sample of the operations agent's posts by 26 November, then one a month.
- The cloud reviewer's verdicts compared with the person's grades on the same posts, and the agreement published.
- Every kind of AI post recorded and checked (the morning digest too, since 30 October), with the flagged share published
  each month.

**4. Be ready for the killer-app day.**

- Two more of this quarter's seven launch gates (what must be true before a stranger signs up) closed or explicitly accepted: no default passwords anywhere, and real-time
  connections authenticated.
- Every secret that was ever in git in plaintext rotated.
- A rebuild from empty machines to running apps, from git, timed and published.

## How it is built

- **Platform.** K3s on six retired laptops, everything pulled from git by Flux. Each phone app and the login
  service has its own PostgreSQL with three instances. [The delivery chain](https://schultzzznet.github.io/schultzzznet/platform.html)
- **Supply chain.** Images are scanned, signed and attested in CI, and the cluster refuses an unsigned image of ours.
  Small updates merge themselves once every check is green; rebuilt images first did on 2026-12-28.
  [The supply chain, link by link](https://schultzzznet.github.io/schultzzznet/devsecops.html#the-supply-chain-end-to-end-read-2026-12-13)
- **AI.** A frontier model writes most of the code, through the same checks as a person. A small local model answers questions
  about the running cluster, read-only. [In development](https://schultzzznet.github.io/schultzzznet/ai-dev.html),
  [in operation](https://schultzzznet.github.io/schultzzznet/aiops.html)
- **Embedded.** A Yocto image for a Raspberry Pi with signed A/B updates; an update and a rollback are proven on the board. The
  boot chain is not verified. [The embedded image](https://schultzzznet.github.io/schultzzznet/yocto.html)

To try yourself: the [Academy](https://schultzzznet.github.io/schultzzznet/academy.html), and [`examples/`](examples/), four scrubbed
files from the running systems. Each exists because something looked correct and was not.

| | |
|---|---|
| [`trivy-kernel-ab-split.sh`](examples/trivy-kernel-ab-split.sh) | Host CVE counts that can never reach zero, and the regex that files a superseded kernel as live. Has a `--self-test` that demonstrates the bug. |
| [`duty-cycle-alert.yaml`](examples/duty-cycle-alert.yaml) | Why a `for:` alert cannot see a signal that sawtooths across its threshold, and the two-line fix. |
| [`kured-args.yaml`](examples/kured-args.yaml) | A reboot daemon that logged "nothing to do" hourly for weeks while 16,002 patched-but-not-running findings piled up (V1.0, retired 2026-11-10). |
| [`systemd-oneshot-timer.md`](examples/systemd-oneshot-timer.md) | The `RemainAfterExit` trap that makes a timer fire once per boot. |

## Licence and security

- **Code** (`scripts/`, `examples/`, the `Makefile` and the workflow): [MIT](LICENSE).
- **Writing and images** (`docs/`, this README): [CC BY 4.0](LICENSE-docs). Reuse it, with credit.
- Quotations and linked material stay with their authors. The other repositories are separate
  projects with their own terms.
- Found something here that should not be public, or a flaw in the scripts?
  See [SECURITY.md](SECURITY.md).

## The repositories

Only this one is public. The rest are private, so there is nothing to link.

| Repository | What it is |
| --- | --- |
| [schultzzznet](https://github.com/schultzzznet/schultzzznet) | This site and its stats generator. |
| Platform | The cluster and the apps: Ansible, manifests, pipelines, decision records. |
| Yocto layer | The Raspberry Pi image and its OTA pipeline. |
| Mower retrofit | A new brain for one old robot mower: eyes first, plain GPS as a guide. Not built yet. |
| Rover, video rover, i.MX8 Yocto, 3D printing | Smaller hardware projects. |

> *The best engineers are not there just to code. They are there to solve problems.*
> Marty Cagan, [Empowered](https://www.svpg.com/books/empowered-ordinary-people-extraordinary-products/)

[github@schultzzz.net](mailto:github@schultzzz.net) · [schultzzz.net](https://www.schultzzz.net) · Denmark
