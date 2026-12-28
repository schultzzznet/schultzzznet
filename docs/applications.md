---
title: Applications of the platform
tldr_what: "The products the platform is meant to carry, one section each: embedded Linux on two boards, a robot mower, a rover, 3D-printed parts, three reference apps and the killer app still to come. Each row is dated and marked proven, built, planned or open."
tldr_why: "It is honest about the gap between a production platform and products in production: four apps run on the new platform so far (Warn, the pipe view, Loc8 and Talk), used by their owner only, and the killer app does not exist yet. What does exist is what is held ready for it: an app standard, a template and launch gates."
tldr_use: "A view of what one product production platform can carry, from a cloud app to firmware on a board to a printed bracket, and a checklist of what must be true before an app is trusted to it."
description: Which real workloads the platform serves or is meant to serve - embedded Linux, a mower, a rover, 3D printing, the reference apps and the killer app - each with a dated status word and what the platform still lacks for it.
reread: 2026-12-14
body_read: 2026-12-14
summary:
  - "**What it is:** the workloads the platform is meant to carry, one section each: embedded Linux (two boards), the mower, the rover, 3D printing, the reference apps and the killer app. Each has dated rows marked proven, built, planned or open, and a list of what the platform still lacks for it."
  - "**On the new platform, 2026-12-26: four apps live, used by their owner only.** Warn (with its login service, failure drills and restores), the pipe view since 2026-12-01, the location app since 2026-12-15, and the chat app since 2026-12-22. A web page for Warn is decided, not built. The hardware work runs on a bench or a workstation."
  - "**Hardware, 2026-12-22:** the bench rig steers its turns by a gyro (2026-12-15) and draws on the floor with a pen (2026-12-16); a real mower has been opened (2026-12-18), and nothing has cut grass. The simulation gate runs nightly on hosted runners. The newest rig work and part of the printing work are still on side branches, and this page says where."
  - "**The killer app does not exist.** There is no name, user, market or date. What exists is what the platform holds ready for the day: a written app standard (3 of 110 rules built on 2026-11-26), a template, launch gates (none done) and a [product practice](product.html) for deciding what to build."
  - "**The aim is to prove real, live applications of the platform.** Today this page is mostly the list of what still stands between the aim and the proof; it will get shorter in the right way when rows move to proven."
---

# Applications of the platform

{% include tldr.html %}

{% include in-short.html %}

The aim of this estate is to be a platform that real applications run on, and to show it. This page is the account of how far that has got, **and the honest answer is still: not far.** On 2026-11-12 exactly one application, the Warn backend, ran on the new platform, on a cluster days old. On 2026-12-27 four run on the home site, for their owner only: Warn, the pipe view, the location app and the chat app. The other applications are real work (a hardened Linux image, a small robot that draws on the floor and drives mowing lanes, printed parts), but they were served by V1.0 until it was torn down on 2026-11-10, run on a bench or a workstation, or are only planned. The killer app does not exist at all. Every row below carries a date and one of four words: **proven** (a dated record shows it working), **built** (it exists, its working on the platform is not shown), **planned**, **open** (a question with no answer yet). Nothing here is an uptime or a user claim, and "production" appears only as a goal.

The word *application* is used loosely on purpose. A mobile app, a Linux image and a robot rig put different demands on the platform: public reads, signed delivery, a vulnerability record, a place to keep telemetry. That spread is the reason for choosing them.

| Application | What it is | Platform status, 2026-12-14 | Section |
|---|---|---|---|
| Embedded Linux (Pi) | Signed A/B Linux image with a bill of materials | Hardware-proven image; the release store kept (a second copy since 2026-12-02), the tracker upload and heartbeats retired for now (2026-11-22) | [below](#embedded-linux-two-boards) |
| Embedded Linux (i.MX 8M Nano) | An image for a second board | Planned; survey scripts only | [below](#embedded-linux-two-boards) |
| Robot: draws and mows | One small robot that follows a plan: a pen to draw, a propeller in place of a blade to mow; a real mower next | Drawing proven on a floor (2026-12-16); lanes and propeller proven apart; a mower opened 2026-12-18; eyes first since 2026-12-25, not built; no grass cut | [below](#the-mower) |
| Rover | Shared robot code, plus a camera rover scaffold | Built; run nightly inside the mower's simulation gate (green 2026-12-09 to 2026-12-13); no rover of its own | [below](#the-rover) |
| 3D printing | Parts as source code | Built; not hosted on the cluster, by decision (2026-11-22) | [below](#3d-printing) |
| Reference apps | Warn, the pipe view, Loc8, Talk, a Warn web page | Warn, the pipe view, Loc8 and Talk live (2026-12-26), used by the owner only; the web page decided | [below](#the-reference-apps) |
| The killer app | An application that does not exist yet | Open | [below](#the-killer-app) |

---

## Embedded Linux, two boards

**What it is.** A custom, minimal, hardened Linux image for a Raspberry Pi, updated over the air in signed A/B slots, with a bill of materials; and a second, much earlier project for a different board. The full account is on [the embedded page](yocto.html); this section only says how it relates to the platform.

**How it uses the platform (or will).**

- A store for the signed update bundles: kept, by the owner's decision of 2026-11-22, as a versioned bucket in the
  platform's object store. The five released bundles were copied there on 2026-12-02 and checked by checksum (two
  copies, both in the house; see [the embedded page](yocto.html#open-items-after-v10-was-removed-2026-11-11)).
- A vulnerability tracker for the nightly bill of materials, and a fleet service that devices report to: V1.0's are
  gone, and on 2026-11-22 both were **retired for now**; they come back when the fleet grows.
- A dependency mirror for the build: V1.0's is gone; not rebuilt.
- The build itself, the cache and the nightly job run on a separate small build host, not on the cluster. Since
  2026-11-26 part of that host is managed by a playbook from the platform repository. "The embedded build in the
  cluster" is parked until the apps are done.

| Claim | Status | Date | Note |
|---|---|---|---|
| The image boots on a real board | proven | 2026-07-05 | First boot on a Pi 3 B+ |
| Signed A/B update, rollback and signing on hardware | proven | 2026-07-06, re-proven 2026-08-30 | The second date is the move to the current Yocto LTS |
| A release delivered over the air into the other slot | proven | 2026-09-01 | A bundle that broke later updates was withdrawn, not patched |
| A build from an empty cache restored 490 of 490 tasks; with a dead mirror, 0 | proven | 2026-09-25 | Not re-run since |
| Scanner truth: 0 findings, then about 100 raw matches, then 46 after triage | proven | 2026-07 | Old figure: first build on the previous LTS; not re-measured |
| Nightly upload of the bill of materials | retired for now | 2026-11-22 | Refused for 28 of 28 retained nightly logs to 2026-10-27; fixed by hand once; the scheduled run was never shown to work. The tracker went with V1.0, and the upload is retired for now |
| Release store on the new platform | built | 2026-12-02 | Five released bundles (25 files) copied into the object store and checked by checksum with a read-only key. Not shown: their signatures, an install from the copy, an off-site copy, bucket versioning. Five newer, unreleased bundles on the build host are in no backup |
| The same image carries the small bench rig used for the [mower and rover](#the-mower) work | proven | 2026-10-26 | An image, not a platform service; power cuts caused an automatic fall-back to the other slot |
| Secure boot | planned | 2026-11-07 | Written down only, as a chain specification with an opt-in image check on an unmerged branch; the image has none |
| A second board (i.MX 8M Nano) | planned | 2026-11-07 | Three commits (counted 2026-11-12): survey and backup scripts, a source brief, a written secure-boot chain. Nothing has been built, flashed or booted, and the survey was not checked as run |
| Pi 4 as a target | planned | 2026-11-25 | On an unmerged branch the layer was split into a core and a board part, with board profiles; the default board went to Pi 4 and back to Pi 3 on 2026-11-25. Nothing of it is on the main branch; no Pi 4 boot is shown |
| The image as a VPN subnet router at a second site | planned | 2026-11-28 | A draft pull request; nothing built |

**What the platform still lacks for it.** An off-site copy of the release store, a check that the copies' signatures still verify, a free-space alert and monitoring for the build host (its disk filled on 2026-11-26 and again by 2026-11-29), a tried restore of the signing keys, and an alert that reads the nightly job's exit code (nothing did, which is how 28 failures went unseen). The tracker, the fleet service and the mirror are retired or not rebuilt. The image pipeline is a candidate for the platform's signing and CI; it does not use them today. The second board is not an example of the platform at all yet.

---

## The mower

**What it is.** A small indoor robot that follows a plan across the floor: with a pen it draws, and with a toy propeller in place of a blade it is a mower in miniature. The aim behind it is to give old robotic lawn mowers a new brain that mows in patterns, keeping the drive motors, blade and battery. Since 2026-12-25 the direction is eyes first: a fixed camera, wheel counters, a gyro and plain GPS, with standard parts. RTK, satellite positioning good to a centimetre, is now an option. Nothing of the seeing is built. It is a learning application, **not the killer app**. The north star ("drop it into any garden") is an aspiration, not a result. Everything is at the bench stage: a real mower was opened on 2026-12-18 but has not been driven by our software, no RTK fix has ever been obtained, and nothing has cut grass. **The robot in depth, with pictures, its drawings, the mower's teardown, the parts list and the twelve steps to first mowing, is on [its own page](mower.html).** The repository has 268 commits, counted from the repository on 2026-11-12.

The hardware that exists is a small wheeled bench rig: a Pi on the A/B image, a microcontroller, motor drivers, wheel tachometers (712 ticks per turn), a camera, a gyro and a hobby GNSS receiver, on a printed LEGO Technic frame from the [printing](#3d-printing) work. The microcontroller is the safety authority: it stops the motors when the Pi's heartbeat is missing for 500 ms, and, with the propeller's program, on a stalled payload motor (the pen's program leaves that check out). The rig on the floor is the *bench-v8* profile (weight moved back, 2026-11-07); *bench-v9*, for a new fisheye camera, is a draft whose camera numbers are not measured.

**Where the work lives.** The lane runs, the gyro steering and the pen lifter were merged to the mower repository's main branch on 2026-12-15 and 2026-12-16, and the notes from the teardown by 2026-12-19. *Update 2026-12-28:* a better order for the strokes, lanes joined by loops or half circles and the ten-turn spin test are merged too; still on side branches: the change that allows drawings up to 2 m high (the Santa), and an RTK simulation.

**How it uses the platform (or will).**

- The embedded image and its A/B updates (above): used on the rig.
- A simulation-first test gate that runs the real protocol and planner nightly: used, on GitHub-hosted runners, not on the home CI.
- A cloud app with a phone client: written on V1.0, never deployed; frozen in the old repository until the mower needs a backend.
- The bill of materials, vulnerability matching and tracker for the mower image: a plan to reuse the embedded pipeline, nothing wired.

| Claim | Status | Date | Note |
|---|---|---|---|
| The square, five runs | proven | 2026-10-13 | Before the track width was fitted: an 80 cm square on wheel ticks closed between 0.2 cm and about 22 cm over five runs (a camera as referee, checked by hand). The limit is wheel slip: about 2 degrees per corner, about 20 cm over 3.2 m at worst. The 2026-10-26 run below came after the fit |
| The rig drives an 80 x 80 cm square at 200 mm/s, every corner inside 2 cm | proven | 2026-10-26 | Wheel ticks alone; the owner's floor measurement |
| Three straight parallel 800 mm lanes, 200 mm apart, on wheel ticks alone | proven | 2026-11-06 | Lanes within about 1 degree of the tape, end about 7 mm off target; the referee was ink from a printed pen holder on the floor, not the rig's own estimate |
| Repeat runs overlap | proven | 2026-11-07 | Lines within about 1 cm run to run; turn pairs read 181 to 182.5 degrees for a 180 target |
| A rolling-diameter correction | proven | 2026-11-07 | At the first value every lane drew 5 to 8 percent short; the second value was measured. A ratio guess of 1.015 made one lane lean 13 degrees while the ticks said straight |
| A real GNSS receiver read by the tool | proven | 2026-10-13 | 10 seconds: any 3D fix 100 percent, **RTK fixed 0 percent**, verdict poor. Proof the tool works, and proof RTK is not shown. Date is that of the mower roadmap entry recording it |
| A/B install of the image on the rig | proven | 2026-10-26 | Both slots on the same bundle |
| Nightly simulation gate | proven | 2026-12-13 | A digital twin running the real wire protocol and planner, nightly on a hosted runner. The last five runs, 2026-12-09 to 2026-12-13, passed in about 4.5 to 6 minutes each. A simulation result is not a field result |
| Gyro fitted and calibrated | proven | 2026-12-11 | A gyro board on the Pi's I2C bus: 200 samples a second with 0 read errors, a rest bias of -1.449 degrees a second, noise 0.038 degrees a second, a heading drift of 3.4 degrees over 5 minutes, and a scale of -1.019 because it is mounted upside down; left and right agree within 0.1 percent |
| Turns steered by the gyro | proven | 2026-12-15 | Four full spins ended back at north; three runs of three lanes ended within 5 mm of the planned point by the rig's own count. The gyro caught 6 to 16 degrees of turning the wheel ticks missed |
| Drawing with a pen | proven | 2026-12-16 | A 380 mm heart, its ink on average 13 mm from the plan; a 1 m portrait, the outline within a few mm and single features 20 to 30 mm off; a 2 m Santa in one run on 2026-12-22, its ink not measured. [Its own page](mower.html#it-draws) |
| The propeller as a stand-in for the blade | proven | 2026-10-11 | Standing still: on and off by command, and a stop of the whole machine when it seems blocked. Not recorded together with a lane run |
| A fisheye camera for the rig | planned | 2026-12-13 | Its daylight test is not done, and the rig profile for it is a draft |
| Lane runs without the earlier turn scatter of about 5 degrees | proven | 2026-12-15 | The ticks cannot see wheel slip. Steering the turns by the gyro answers it: in three runs of three lanes each lane repeated within about 12 mm in the ink, and the gap between lanes 2 and 3 was 197 to 218 mm for a planned 200 |
| Mower teardown | proven | 2026-12-18 | Opened: an 18 V tool battery, three brushless motors with hall sensors, a 2G-only modem, a magnetic stop button. A second build on its body is decided (2026-12-19) and has wiring drawings and a build guide (2026-12-28); none of its twelve steps is done. [The mower page](mower.html#the-real-mower-opened-2026-12-18) |
| Finding its way by what it sees, with plain GPS as a guide | planned | 2026-12-26 | Decided on 2026-12-25, not built. A test on one lawn in spring 2027, without a blade, decides whether it is enough. [How](mower.html#next-a-real-mower) |
| Cutting safety, docking | planned | 2026-12-26 | The roadmap says Phase 0 |
| RTK base and fix | option | 2026-12-26 | Only if the spring test shows a need. No RTK part is bought for the mower |
| Cloud app and phone client on the new cluster | frozen | 2026-12-13 | Never deployed; kept in the old repository until the mower needs a backend |

**What the platform still lacks for it.** A place for telemetry to arrive and be alerted on, the rig work merged to its main branch, and a signing path for the image that is not the embedded project's own. The most useful thing the rig has produced is not a platform feature: ticks flattered curves, and ink and tape told the truth. An independent referee is the same habit the rest of this site argues for.

---

## The rover

**What it is.** Two things. First, a shared platform for slow ground machines: a safety-gated serial wire contract with the microcontroller as the safety authority, firmware core, an image base, a microcontroller update tool, navigation geometry and RTK tools. The bench rig above runs on it (33 commits, counted from the repository on 2026-11-12). It defines two contracts: a north one for missions and telemetry as JSON messages, and the south serial one to the microcontroller. Second, a video rover: a software scaffold for a self-driving camera carrier that is meant to look like one more camera to the existing camera recorder (3 commits, same count date; last commit 2026-09-19). No video rover exists; its printed parts are on the [printing](#3d-printing) side and do not yet go together.

**How it uses the platform (or will).**

- One contract implemented three times (C, Python, Go) and pinned to the same reference frames, so drift fails a test instead of a machine. That is platform thinking applied to firmware.
- The image base and the boot-safety pieces (journal that survives power cuts, a console kept off the receiver's line): used on the rig.
- Its own CI: none. Tests are run by hand, and the mower's nightly gate checks it out.

| Claim | Status | Date | Note |
|---|---|---|---|
| The safety gate and the wire contract have host tests | built | 2026-09-13 | Date of the platform commit. Test counts are on the [status page](status.html); they count definitions, not a pass rate, and no dated run record is cited here. It is not certified and has not driven a real blade |
| The three implementations are pinned to the same reference frames | built | 2026-10-04 | Date of the latest golden-vector commit; no dated run record is cited here, and equality in tests is not interoperability on hardware |
| Boot safety and the persistent journal installed on the rig | proven | 2026-10-26 | The first install found a shell-compatibility fault, fixed the same day |
| The shared code runs in the mower's nightly simulation gate | proven | 2026-12-13 | The gate checks the shared repository out and runs the real wire protocol and planner against a digital twin; the last five nightly runs passed. A simulation, not hardware |
| A second consumer of the shared code | built | 2026-09-19 | The video rover scaffold runs against an in-process simulator only |
| A rover that drives, docks or charges | planned | 2026-11-12 | Nothing physical exists |
| Remaining shared parts moved in from the product repositories | planned | 2026-11-12 | The repository's own table marks them "to move" |

**What the platform still lacks for it.** CI for the shared repository itself, and the signing path as above. The tracker and the fleet service are retired for now (2026-11-22). With two consumers (one a scaffold) it is not a general robotics platform, and this page does not call it one.

---

## 3D printing

**What it is.** Parts as source code (OpenSCAD and Python), rendered to previews on a workstation; the mechanical layer behind the rig, the rover and a drone frame. The full account, with the parts, is on [the printing page](printing.html).

**How it uses the platform.** On V1.0 a gallery pod and a print-job schedule ran on the cluster. Both went with V1.0 on 2026-11-10; **no printing workload runs on the new cluster and none is planned** (checked 2026-11-11). Printing is therefore a source of parts for the applications above, not an application of the platform.

| Claim | Status | Date | Note |
|---|---|---|---|
| A printed copy of an open LEGO frame fits, hole for hole | built | 2026-11-03 | The commit "the printed pair is perfect" and a recorded fit gauge; no photograph or measurement is published here, so it is not marked proven |
| Frame, plate and pen-holder parts for the rig | built | 2026-11-06 | Not yet in the printing page's parts list (regenerated 2026-10-27) |
| A plate that holds the gyro flat on the rig | planned | 2026-12-11 | Designed in source, not printed; sizes from drawings, not calipers. Like the frame and plate, it is on a side branch of the printing repository with no pull request to main |
| Publish only parts that git tracks, behind the leak guard | built | 2026-10-27 | |
| Gallery and print pipeline on the new cluster | decided | 2026-11-22 | The gallery stays with the printing repository and is not hosted; the print pipeline, never built, is dropped |

**What the platform still lacks for it.** Nothing it has asked for. It is the application that least needs a cluster, which is itself a finding: not every workload is a reason to run one.

---

## The reference apps

**What they are.** Three apps chosen to cover three shapes: **Warn** (public read, signed-in write), **Loc8** (private streaming inside groups) and **Talk** (user content between people). Each is a Flutter client and a Spring Boot service. What they do is on [the apps page](apps.html); V1.0's screenshots and bugs are on [History](history.html#v10-apps-what-loc8-warn-and-talk-did). They are not a product.

**How they use the platform.** A tenant entry in the platform repository, a database cluster with a connection pooler and backups, a signed image whose digest is committed, a contract fuzzed in CI, dashboards, and sign-in through the platform's identity provider. **Warn uses all six**; sign-in is built, shown once on 2026-11-16 on the owner's word only (no backend call was read). A fourth app, the **pipe view**, a read-only view of the CI line, has run on the home site since 2026-12-01.

| Claim | Status | Date | Note |
|---|---|---|---|
| Warn backend up and Ready on the home site: 2 replicas, a 3-instance database | proven | 2026-11-10/11 | Since 2026-12-26 over HTTPS on the owner's own devices; the old plain HTTP way in is closed since 2026-12-28; no users beyond the owner |
| One real backup of Warn's database reached the object store and was restored into a scratch cluster | proven | 2026-11-10 | An on-demand backup, so no size or time claim |
| A fuzz run against Warn's contract found a bug (a repeated scalar query parameter), fixed | proven | 2026-11-11 | An example of the platform catching a fault |
| Signed image path, contract fuzz in CI, dashboards | built | 2026-11-11 | |
| A tenant identity with no cluster rights had 10 planted cluster-scope actions refused | built | 2026-11-09 | On a local test cluster; not seen green in CI |
| Warn's client moved into the platform repository | built | 2026-11-12 | Merged; no CI, release path or store material for it yet |
| A sign-in by an app through the new identity provider | built | 2026-11-16 | The owner's first sign-in from the Warn app, on the owner's word only (no backend call was read). The provider is durable since 2026-11-15: two replicas on its own three-instance database |
| The pipe view live on the home site | proven | 2026-12-01 | The first timed *app in a day*: 6 h 24 min to live. The record is partial: the owner's first use is in words only |
| Loc8 on the new platform | proven | 2026-12-19 | Live at home since 2026-12-15, for its owner only. The stream decision was taken (server-sent events, 2026-11-17). The core is merged and green on its own kind gate, which holds its merges; since 2026-12-13 the app opens on a map with your own dot, drawn from the phone's GPS; positions are sent only to a group you share with. One of its two copies was stopped while messages were flowing, and none was lost (2026-12-15). The owner's outdoor walks on record are owed |
| Talk on the new platform | proven | 2026-12-28 | Live at home since 2026-12-22, for its owner only: join by invite, chat, since 2026-12-26 events with a live map, and one's own route at an earlier event, kept on the phone unless you share it (tried by the owner on two phones; an event with more people is owed). Since 2026-12-28 an event can be planned ahead (not tried on the phones yet). Not end-to-end encrypted yet. Repeating events, encryption on the open MLS standard (recommended), mail, push and a store release are open |
| A web page for Warn, beside its Flutter apps | planned | 2026-12-06 | Decided, not built: a compiled web app in Warn's own image, a server session, an open view with rough positions. Its code waits for Loc8's first slice ([the apps page](apps.html#the-web-page-next-to-the-flutter-apps-decided-not-built)) |
| Any of them meeting the full app standard | open | 2026-11-12 | No score yet |

The other workloads on V1.0 (a fleet dashboard, the mower's cloud engine, a CI dashboard and a status page) are not applications of the new platform: they are gone or never ran there.

**What the platform still lacks for them.** An HTTPS name (private first, then public; [the plan](platform.html#the-public-entrance-private-first-public-later)), a release path to testers for the clients, mail and push for Talk, and a load test. *Update 2026-12-13:* the durable identity provider (2026-11-15) and the stream decision for Loc8 are no longer missing. *Update 2026-12-27:* nor is HTTPS: the three phone apps use it at home and away, on the owner's own devices only. A public entrance is still missing.

---

## The killer app

**It does not exist.** There is no name, no user, no market, no revenue and no date, and none is implied here. The rule is to wait for the app and not to hunt it; until it appears everything on this site is learning. The platform's job is to be ready, and the test applied to every decision is whether it would haunt us on killer-app day.

When one is chosen it gets its own repository and arrives by the same written contract as every other app: one tenant entry in the platform repository and no route only it may use. If it fits none of the three shapes above, the standard changes by pull request.

**What the platform holds ready.**

| Item | Status | Date | Honest count |
|---|---|---|---|
| App standard: about 90 rows in groups from delivery to launch | built | 2026-11-11 | Written, not enforced. Part of the register's 110 rules (2026-11-26), of which 3 are built, 20 partly, 87 not. No app has a score |
| App template and a scaffolding script | built | 2026-11-11 | Only partly: passes its manifest check; one-file tenant entry, secrets layout, attack cases and drift report are not built |
| The Land test: a never-seen open-source app from an empty repository to public, signed, traced and backed up | built | 2026-11-09 | A rehearsal: one green run on a local test cluster with Warn as the stand-in, 635 seconds, after one red run; later commits have no green run. Not the real test: no random draw, no public address. The target times are proposals |
| Launch gates: 16 items such as terms, privacy, breach runbook, legal entity and store accounts | built | 2026-11-11 | A register only: 0 of 16 done; only the owner can do them. No stranger may sign up until they pass |
| Client release path to testers | planned | 2026-11-11 | Not built; no client has one |
| A register of "cheap now, expensive later" items | built | 2026-11-11 | About 30 items, mostly never run |
| Restore from backup | proven | 2026-11-10 | Once: one drill, on-demand, scratch cluster |
| Rebuild the whole platform from git, timed | planned | 2026-11-12 | Never run |
| Load test and a way to raise the ceiling per app | planned | 2026-11-12 | Not built |

**Day one, all planned.** The owner's decision records say the direction changes on that day and not before: production becomes the main line, learning moves to a branch, the launch gates become the first work, and uptime starts to count. That decision is a proposal until the day. "Production ready" here means the platform can carry a paying app and move to a site that can promise an SLA, which is not the same as taking customers on the home machines.

**What the platform still lacks for it.** Most of the above. The honest summary is [the status page](status.html) and [the diff list against V1.0](versions.html), not this paragraph.

---

## Hoped and expected

These are aims, kept apart from the tables above on purpose. None is a result, and none has a record. Each says what it rests on. When one comes true it moves into the table above with its dated record, and when it does not, the entry stays here with the reason.

| Application | Hoped or expected | What it rests on |
|---|---|---|
| Embedded Linux (Pi) | **Expected:** the signing, bill-of-materials and A/B update chain that ran on V1.0 runs again on the new platform, and a field update is applied with rollback. | The planned rows in the table above; the same tools are already picked for the cluster's own images. |
| Embedded Linux (i.MX 8M Nano) | **Hoped:** it reaches the same image pipeline as the Pi without a second set of rules. | The Pi pipeline being reusable; only survey scripts exist today. |
| The mower | **Hoped:** it holds its lanes on one lawn in spring 2027 by a camera, its wheels, a gyro and plain GPS, without a blade; then one real mowing pass. | The bench rig above, indoors. The seeing is not built, and nobody knows yet whether it is enough. |
| The rover | **Hoped:** telemetry, alerts and the tracker make the rig easier to run and debug than running it alone. | A planned test, not a result; the rig works without a cluster. |
| 3D printing | **Expected:** parts built from source in CI, with each printed result recorded against its change. | The parts-as-code flow already works by hand; CI for it is not built. |
| The reference apps | **Expected:** Loc8, then Talk, land on the platform by the written contract without touching platform code; **hoped:** that this takes days, not weeks. | Warn did it once, by its author. The Land test is a one-run rehearsal. |
| The killer app | **Hoped:** that when it appears, the platform is the part nobody has to think about, so the first work is the app and its launch gates. **Expected:** a first week of surprises anyway. | The app standard, the template and the gates exist as written; none has met a real app. |

## What this page does not prove

- **That any hope above is likely.** They are aims with the reasons given, not forecasts.
- **That the platform is reliable.** The cluster was rebuilt on 2026-11-10. The aim is reliability; there is no uptime to quote.
- **That a second application would land.** Warn is one app, moved by its author with full knowledge of the platform. The Land test exists to answer that, and has been rehearsed once.
- **That any of the hardware applications needs the platform.** The rig runs without a cluster. Whether telemetry, alerts and a tracker make it better is a planned test, not a result.
- **Anything about users.** There are none.

Dates on this page are the dates of the records behind them; a row that says "proven" says what was shown, on what, and when. Related pages: [the apps](apps.html), [the embedded side](yocto.html), [printing](printing.html), [status](status.html), [V1.0 and V2.0](versions.html).
