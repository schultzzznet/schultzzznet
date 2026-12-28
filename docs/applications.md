---
title: Applications of the platform
tldr_what: "Everything the platform is meant to carry, in one place: three phone apps and a view of the CI line, a small robot, an embedded Linux image, a rover, 3D-printed parts, and the killer app that does not exist yet. Each with its state on 2026-12-28 and a link to the page that tells more."
tldr_why: "It keeps the distance between a platform and products in plain sight: four apps run, for one user, and most of the hardware work runs without the cluster."
tldr_use: "A view of what one platform can be asked to carry, from a phone app to firmware on a board, and a list of what must be true before an app is trusted to it."
description: What the platform carries or is meant to carry - the phone apps, a small robot, embedded Linux, a rover, 3D printing and the killer app - each with its state and what is still missing.
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**Running on the platform:** four apps, for one user, the owner: Warn, Loc8, Talk and the pipe view. [The apps](apps.html) has the detail."
  - "**Real, but beside the cluster:** a small robot that draws on the floor, a signed Linux image with updates over the air, and printed parts. The platform keeps a copy of the image's released updates, and not much more."
  - "**Not there:** a rover that drives, an image for a second board, and the killer app. A real mower has been opened; it has cut nothing."
  - "**The killer app does not exist.** What is ready for it is mostly written and not proven: an app standard, a template, launch gates of which none is done."
  - "**What this page cannot show:** that anybody but the owner would use any of it, or that somebody else could land an app here."
---

# Applications of the platform

{% include tldr.html %}

{% include in-short.html %}

A platform is worth what it carries. This page lists what that is, and says how far each one has got. Each has a page of its own with the
measurements; here is only the state, and what is missing.

**Proven** means a dated record shows it working. **Built** means it exists. **Planned** means it does not.

| Application | State, 2026-12-28 | Does it need the platform? |
|---|---|---|
| [The phone apps and the pipe view](#the-reference-apps) | **Proven**, for one user | Yes, they run on it |
| [Embedded Linux](#embedded-linux-two-boards) | **Proven** on one board; a second is planned | It keeps its released updates there |
| [The small robot](#the-mower) | **Proven** on the floor of one room; a real mower is opened, nothing more | No |
| [The rover](#the-rover) | **Built** as software only | No |
| [3D printing](#3d-printing) | **Built** | No, by decision |
| [The killer app](#the-killer-app) | Does not exist | It is what the platform is for |

## The reference apps

Three phone apps, chosen because they ask for different things: **Warn** (a report that everyone may read), **Loc8** (a steady stream inside a
private group) and **Talk** (what people write to each other). With the **pipe view**, a page that shows the CI line, they are what
runs on the platform today. What they do, what is measured and what they store is on [the apps](apps.html).

**What they use:** a database of their own with backups, a signed image, sign-in through one login service, dashboards and alerts. The phones
reach them over HTTPS, at home and away, from the owner's own devices only.

**How the second and third app landed.** The hope was "days, not weeks". Loc8's own code came into the platform's repository on 2026-12-08 and was live
at home on 2026-12-15; Talk's on 2026-12-17, live on 2026-12-22. The hope came true, with two buts: the hardest part of Loc8, its live stream, had been tried out for
weeks before, and the same people built the apps and the platform.

**Restores.** A weekly test restores the databases of Warn, Loc8 and the login service. The last passes written down are from 2026-12-16. Talk's
joined on 2026-12-28 and passed its first run, started by hand. [All restores](reliability.html#restores).

**What is missing:** a way to get a phone app to testers, a load test against the home site, end-to-end encryption, and anybody but the owner
let in. No app has been scored against the whole app standard.

## Embedded Linux, two boards

A small, hardened Linux image for a Raspberry Pi. It is updated over the air into the idle one of two slots, with signed updates and a list
of everything inside. Boot, update and rollback are proven on the board (2026-07-05 to 2026-09-01), and the same image runs the small robot.
The whole story is on [Embedded (Yocto)](yocto.html).

**What it uses:** a store in the platform for its released updates, five of them, copied and checked on 2026-12-02. The build runs on a machine of its own.
The nightly upload of the parts list was retired with V1.0's tracker (2026-11-22). It had failed in every one of 28 nights that were
kept, and nobody saw it.

**What is missing:** an off-site copy, a restore of the signing keys that has been tried, a check that the copies' signatures still
hold, and secure boot. Five newer, unreleased updates are in no backup. For the second board there are scripts and a plan; nothing has been built or booted.

## The mower

A small indoor robot of LEGO and printed parts. With a pen it draws, and with a toy propeller it plays a mower. It has drawn a 1 m portrait and a
2 m Santa on the floor. A real mower was opened on 2026-12-18; a second build on its body has drawings and a build guide, and none of its
twelve steps is done. Nothing has cut grass. It is a learning project. Everything about it is on [One robot: it draws, it mows](mower.html), and its programs
are on [The robot's software](robot-software.html).

**What it uses:** the Linux image above, and a nightly simulation on hosted machines. Nothing of it runs on the cluster.

**What it taught that fits every page here:** its own count flattered it. On 2026-11-07 a guessed correction for the wheels made one lane lean 13 degrees,
while the wheel counters said straight, and at the first wheel value every lane was 5 to 8 percent short. Ink and tape on the floor told the truth.

**What is missing:** eyes. Since 2026-12-25 the plan is a camera first, with plain GPS as a guide, and none of the seeing is built. A test on one
lawn in spring 2027, without a blade, shows whether it is enough.

## The rover

The robot's safety core, its wire protocol and its base image are shared code, so that the next machine starts with a pin map and not with
a copy. How that is built and tested is on [The robot's software](robot-software.html).

A second user of that code is a camera rover: a machine that would drive a camera around. It is a sketch in software from
September 2026 and has only run against a simulator. No such rover exists, and its printed parts do not go together yet.

## 3D printing

Parts written as source code: brackets, the robot's frame, a pen holder. The parts, and what went wrong first, are on [3D printing](printing.html).

It is a source of parts for the others, not a user of the platform. V1.0 had a gallery and a print queue on the cluster. Both went with it, and on 2026-11-22 it was decided
not to bring them back. That is a finding too: not every piece of work is a reason to run a cluster.

## The killer app

**It does not exist.** There is no name, no user, no market and no date. The rule is to wait for it and not to hunt it. The platform's job is to be ready, so
that the first work on that day is the app and not the platform. On 2026-12-23 the owner judged that there was too much platform and too little
product, and [product work comes first](product.html) since then.

| What is held ready | State | The honest count |
|---|---|---|
| An app standard, and a template to start from | Built in part | Written, and enforced only in part. How many of the platform's rules are built is on [the Now board](now.html) |
| The Land test: an app nobody here has seen, from an empty repository to public, signed and backed up | Rehearsed only | Four runs on 2026-11-09 on a test cluster, with Warn as the stand-in: one green, in 635 seconds, and three red, two of them after the green one. Not repeated since |
| Launch gates: terms, privacy, support, a legal entity, store accounts and more | A list | None is done, and only the owner can do them. No stranger gets in before that |
| Restores | Proven, on small databases | The newest backup, every week. Not an older moment, and not a total loss |
| The whole platform rebuilt from git, on the clock | Planned | Never run |
| A load test | Tried once, 2026-11-11 | On a test cluster, with a partial result. Never against the home site |

## What we hope for

None of this is a result. When one comes true, it moves up the page with its date.

- **Expected:** a field update of the Linux image, with a rollback, on the new platform.
- **Hoped:** the second board uses the same build as the first, without a second set of rules.
- **Hoped:** the mower holds its lanes on one lawn in spring 2027, without a blade; then one real mowing pass.
- **Expected:** a printed part is built from source by CI. Today it is done by hand.
- **Hoped:** when the killer app comes, nobody has to think about the platform. **Expected:** a first week of surprises anyway.

## What this page does not prove

- **That somebody else could land an app here.** All four were landed by the people who built the platform.
- **That the robot or the image would be better with the platform.** Both work without it.
- **Anything about users.** There is one, the owner.
