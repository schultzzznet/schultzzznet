---
title: "The robot's software: from source to wheels"
tldr_what: "How a change to the robot travels from a source file to a turning wheel: firmware for a small safety chip, packed into a Linux image we build ourselves, sent as one signed update, and written to the chip at every boot."
tldr_why: "Two computers that must always agree are a classic way to break a machine in the field. Here one update carries both, and the big one resets the small one each time it starts. The page also says which steps still depend on a person remembering them."
tldr_use: "A pattern for a Linux board with a microcontroller beside it: who owns what, how to keep the two in step, what to test without any hardware, and what a small check on each change can catch."
reread: 2026-12-22
body_read: 2026-12-22
summary:
  - "**Two computers, one update.** A Raspberry Pi runs a Linux image built with Yocto; an ESP32 holds the safety. The image carries the ESP32's firmware and writes it at every boot, to keep the two in step (proven 2026-10-07). The pen's program is the one exception."
  - "**A/B on the big one:** the update goes to the idle slot and the robot starts from it; the old slot stays. Shown on the robot on 2026-10-09."
  - "**Shared, not copied:** the safety core and the wire protocol live in one repository that any slow ground machine can use. A machine adds its pin map and its job."
  - "**Checks:** the simulator runs every night (all 21 runs from 1 to 22 December passed). A check that builds and tests the firmware on each change to it has run since 2026-12-22."
  - "**Still by hand:** building the full image and installing it on the robot. A rollback after a bad update has not been shown on the robot."
---

# The robot's software: from source to wheels

{% include tldr.html %}

{% include in-short.html %}

[The robot's own page](mower.html) is about what it does: it draws, it mows. This page is about what runs on it and how it gets
there. How the Linux image is built, signed and rolled back is told in full on [Embedded (Yocto)](yocto.html).

## Two computers, two kinds of software

| | The Linux computer (Raspberry Pi) | The safety chip (ESP32) |
|---|---|---|
| **Job** | Plans the route, keeps the log, talks to the network | Turns the motors, reads the stop and the sensors |
| **Software** | A whole Linux system, made with Yocto | One program of about 290 kB, with no Linux and no network use |
| **When it goes wrong** | It may crash or restart; the wheels stop | It must not go wrong, so it is kept small and tested apart |
| **How it is updated** | A signed bundle into the idle one of two slots | By the Linux computer, at every boot |
| **What it remembers** | A data partition that survives updates | Nothing of its own |

The rule between them: **the Linux computer asks, the chip decides.** If the chip hears nothing for half a second, it
stops everything.

## Three layers, so nothing is copied

| Layer | What is in it | Who else can use it |
|---|---|---|
| The image base | The Linux system, the two slots, signed updates, the build | Any small board |
| The ground machine platform | The safety core, the wire protocol, the tool that updates the chip, the robot's base image | Any slow machine on wheels |
| The robot | Which pin does what, the pen, the propeller, the routes | Only this robot |

A new machine starts with a pin map, not with a copy. The robot's firmware project already has places for two real mowers,
and those builds fail on purpose until the pins are known and filled in. One of the two has been opened; neither is filled in yet.

The wire protocol is written in three languages (C, Python and Go), and all three are tested against the same recorded
frames. If one of them drifts, a test fails, not a machine. Only the C tests run by themselves so far.

## One change, from source to wheels

<img src="assets/robot/source-to-wheels.svg" alt="Seven steps. On our computers: test, build, pack, image. On the robot: send, restart, flash the chip. Then the wheels turn." width="730" style="max-width:100%;height:auto">

1. **Test without hardware.** The safety core knows nothing about the chip it runs on, so its tests run on any computer. A
   test can pretend that a blade is jammed, and check that the machine stops and stays stopped until somebody says so.
2. **Build.** The same source gives two programs: one for the propeller, one for the pen.
3. **Pack it with a fingerprint.** The finished firmware is stored with its version and a fingerprint of every source file it
   came from. If the source changes and the packed firmware does not, a check says so.
4. **Build the image.** The firmware is one more package in it. With a warm cache, the image and its bundle took about 17 minutes on
   2026-10-09.
5. **Send one bundle.** The robot checks the signature, then writes the idle slot while the old one keeps running.
6. **Restart.** The robot starts from the new slot. The old one is still there.
7. **The Pi resets the chip.** It overwrites the firmware, then asks for the version. The update counts as done only when the
   chip answers with the right one. The writing is tried up to three times, and the log says how it ended. If it fails, the
   robot still starts, and the chip's own safety rules still apply.

**Why at every boot, and not only when the version is new?** Because then nothing has to be trusted about what is on the
chip. An old program, a strange one or a half-written one is replaced the same way as an empty one. It costs about half a minute at start.

**The exception we live with:** the pen's program is not in the image. The robot has it in a folder beside the image, with a setting that
points there. An update or a change of slot loses that setting, and the chip would get the propeller's program back.

## The update that never ran

The service that updates the chip was first written with a mistake in its start line, and failed at every boot. Behind it hid two
more: it asked for the version in a way the chip ignores, and the tool that writes the chip was not in the image. Nothing looked wrong:
the robot started, the chip kept its old program, and both worked. It was found and fixed on 2026-10-07, and that is why the
chip is now asked for its version afterwards.

It is the same lesson as on [Embedded](yocto.html#the-part-that-does-not-work-by-default) and
[High availability](reliability.html): something can be set up, look right, and do nothing.

## What is checked, and when

| Check | When | State on 2026-12-22 |
|---|---|---|
| Simulator: the real protocol and planner mow whole gardens, with unexpected obstacles and a battery that runs low | Every night | **Running.** All 21 runs from 1 to 22 December passed |
| Safety core, protocol (the C version) and firmware tests | Each change to the robot's own firmware; the shared core and protocol every Monday | **Running since 2026-12-22.** By hand before that, and still by hand for the Python and Go versions of the protocol |
| Both firmware builds, pen and propeller | The same check | **Running since 2026-12-22**; the whole check took 4 minutes and 20 seconds |
| Is the packed firmware made from today's source? | The same check | **Running since 2026-12-22**; tried by hand first, it refused both faults we planted |
| The full Linux image | By hand, on the build machine | By hand |
| On the robot: the stop, the update, the drive | By hand, with a person beside it | By hand, on purpose for anything that moves |

The first four run on GitHub's machines. The [build machines at home](academy-ci.html) belong to the platform and are not
shared with the robot yet.

## What is not shown

- **A rollback after a bad update, on the robot.** Power cuts once made it start from the other slot by itself, which is the same
  mechanism (2026-10-13). A deliberately broken update has not been tried on it.
- **An image built by a machine for each change.** It is heavy, and a person starts it.
- **A robot that updates by itself.** Somebody starts each update.
- **A chain of trust from the first instruction.** The bundles are signed, but the board cannot check its own start; see
  [Embedded](yocto.html#secure-boot-designed-not-built).

## Read next

- **[One robot: it draws, it mows](mower.html)**: what all this is for.
- **[Embedded (Yocto)](yocto.html)**: the image, the two slots and the bill of materials in depth.
- **[Draw for the robot](draw.html)**: hand in a drawing.
