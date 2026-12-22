---
title: "The robot mower: a new brain for an old mower"
tldr_what: "A learning project that gives an old robot lawn mower a new brain: a microcontroller that holds the safety, a small Linux computer that plans lanes, a simulation twin that runs nightly, and signed over-the-air updates. A bench rig drives and draws on the floor; a real mower was opened on 2026-12-18."
tldr_why: "It is honest hardware work: the wheel counters flattered every curve until ink on the floor and a gyro told the truth, and nothing has cut grass yet. The page shows what is proven, with numbers, and what is only planned."
tldr_use: "A worked split between a safety microcontroller and a planning computer, a teardown of a common robot mower, a staged parts list with prices, and a twelve-step plan from bench to first mowing."
reread: 2026-12-21
body_read: 2026-12-21
summary:
  - "**What it is:** a learning project, not the killer app. Keep an old mower's battery, motors, wheels and body; replace the random-bounce control with satellite positioning and tidy lanes, with no boundary wire."
  - "**Proven on a bench rig:** squares and parallel lanes on the floor, a gyro that caught up to 16 degrees of turning the wheel counters missed, and a 1 m portrait drawn in ink from 172 legs, outline within a few mm (2026-12-16)."
  - "**A real mower opened on 2026-12-18:** an 18 V tool battery, three brushless motors with hall sensors, a 2G-only modem and a magnetic stop button. Its motor drivers sit on the main board, so the new build brings its own."
  - "**The second build:** a staged parts list of 679 euro in four stages, and a twelve-step plan to first mowing. None of the twelve steps is done yet; positioning waits for spring."
  - "**Not shown:** a real RTK fix, a mower driven by our software, a rollback test on the rig, anything cut."
---

# The robot mower: a new brain for an old mower

{% include tldr.html %}

{% include in-short.html %}

This page is the mower in depth. The short version, with how it uses the platform, is on
[Applications](applications.html#the-mower). The embedded image it runs is on
[Embedded (Yocto)](yocto.html), and the printed frame of the bench rig is on [3D printing](printing.html).

## The idea

Robot mowers are thrown away while their battery, motors, wheels and body still work; what fails
is usually the board, the app or the network it relies on. The project keeps the mechanical parts
and replaces the brain. Instead of bouncing at random inside a buried wire, the mower is to know
where it is from satellite positioning (RTK, which corrects a plain fix to about a centimetre) and
mow tidy back-and-forth lanes inside a boundary that was recorded once.

The north star is written down as "drop it into any garden and it figures the rest out; the only
human input is a WiFi code". That is an aspiration, not a result. The roadmap calls the current
state **Phase 0**, and it climbs an autonomy ladder from L0 (remote control) to L5. A small on-board
AI is planned for setup and reasoning only. It is never in the safety or control path.

It is a learning project. It is **not the killer app**, and nothing on this page has cut grass.

## How it is built

Two computers with different jobs, one wire protocol between them, and a twin that runs the same
code in simulation.

| Part | Job | Key numbers |
|---|---|---|
| Microcontroller (ESP32) | **The safety authority.** Drives the motors, reads the stop and the sensors, and stops everything on its own if the computer goes quiet. The computer may *ask* for cutting; only the microcontroller *permits* it. | Control loop about 50 Hz. Heartbeat timeout 500 ms, measured at about 410 ms on 2026-09-20. After a reset: blade off, drive stopped. |
| Linux computer (Raspberry Pi) | Planning and position: the lane planner, the boundary check, the mission, the camera. Runs the signed A/B image from the [embedded page](yocto.html). | Sends a heartbeat 10 times a second. Re-flashes the microcontroller at every boot, so both always match. |
| Wire protocol | Six frame types: heartbeat, arm, drive, blade, odometry, status. | Written three times (Python, C, Go) and tested byte for byte, so all three are identical on the wire. |
| Boundary check | Every tick answers inside, margin or breach. | Fails closed: no position counts as a breach. |
| Mission order | Who wins when two things want the motors. | Stop, then hard fault, then boundary breach, then the operator, then battery, then the plan. |
| Lane planner | Back-and-forth lanes, clipped to the boundary minus no-go zones. | Known gap: the move from one lane to the next can still cross a no-go zone. |
| Simulation twin | The real protocol and the real planner, in a simulated garden, as a nightly test. | One garden per size, from about 500 m² to 1,000,000 m², plus runs with several mowers. The end-to-end test mows a garden to 100 percent. 144 brain tests and 14 simulation tests (2026-10-13). |

The rule behind the split: everything that can hurt someone (blade, wheels, stop) is decided on
the small chip, which has no network and no operating system to hang. The computer can crash,
update or reboot, and the worst outcome is a mower that stands still.

## The bench rig: what is proven

The hardware that exists and moves is a small wheeled bench rig: the computer on the A/B image,
the microcontroller, two small motor drivers, wheel counters, a gyro, a camera and a hobby
satellite receiver, on a printed frame. Its rule since 2026-12-19: it stays as it is, as a
known-good machine to compare a new build against.

The lesson it taught again and again: **the wheel counters flattered every curve**. They cannot
see a wheel slip. Ink on the floor, measured by hand, was the referee, and the gyro fixed what
the ink showed.

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-top.jpg"><img src="assets/mower/bench-rig-top.jpg" alt="The bench rig from above: computer, microcontroller, drivers, gyro, receiver, battery" width="300" height="225" loading="lazy"></a><figcaption>The bench rig from above: computer, microcontroller, drivers, gyro, receiver, battery</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-side.jpg"><img src="assets/mower/bench-rig-side.jpg" alt="From the side: the printed frame and the wheels" width="300" height="400" loading="lazy"></a><figcaption>From the side: the printed frame and the wheels</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-square.jpg"><img src="assets/mower/bench-rig-square.jpg" alt="In the taped 80 cm square on the floor, the referee" width="300" height="225" loading="lazy"></a><figcaption>In the taped 80 cm square on the floor, the referee</figcaption></figure>

| Date | What | Result |
|---|---|---|
| 2026-09-20 | Computer and microcontroller talk both ways | Proven. Heartbeat loss stops the motors in about 410 ms; the computer re-flashes the chip. |
| 2026-10-09 | A whole-image update over the network, slot A to slot B | Proven. The safety pins read 0 faults in 1429 and 953 samples. A plain fix from 12 satellites (HDOP 0.9), **no RTK**. Automatic rollback was not tested on this rig that day. |
| 2026-10-13 | Motors on wheel counters, no blade | Proven. 712 ticks per wheel turn, 2777 per metre. An 80 cm square closed between 0.2 and about 22 cm over five runs; wheel slip about 2 degrees per corner. |
| 2026-10-26 | The same square after fitting the track width | Proven. Every corner inside 2 cm, at 200 mm/s. |
| 2026-11-06 | Three parallel 800 mm lanes, 200 mm apart | Proven. Within about 1 degree of the tape, ends about 7 mm off. |
| 2026-12-11 | Gyro fitted and calibrated | Proven. 200 readings a second, 0 read errors, noise 0.038 degrees a second. |
| 2026-12-15 | Turns steered by the gyro | Proven. Four full spins ended "dead north again" (gyro -360.9 degrees against the counters' -360.2). Lane runs of 800 and 400 mm ended at 796/398, 805/401 and 798/402 mm; lane gaps 197 to 218 mm for 200. The gyro caught 16.4, 6.0 and 15.7 degrees of turning the counters missed. |
| 2026-12-16 | Drawing with a pen | Proven. A pen on a printed lifter (20 up and down moves, 0.48 to 0.61 s each). A 380 mm heart in 23 s, ink on average 13 mm from the plan, 32 mm at worst. A 1 m portrait from 172 legs: 15.5 m driven, 8.8 m of it in ink, two runs, 11.5 minutes; the outline within a few mm, single features 20 to 30 mm off. Wheels and gyro only. |
| 2026-12-22 | A Santa, about 1.8 by 2 m, twice the portrait's height | Proven. 24 strokes in one run of 7 minutes and 10 seconds: 26 m driven, 15 m of it in ink. The pen lifter failed once and reset itself. By the rig's own count it ended 2 mm from its start; the real distance and the ink have not been measured. The drive plays back in [Santa's grotto](grotto.html). Try a drawing of your own on [Draw for the robot](draw.html). |
| nightly | Simulation gate | Proven as a test, runs in a few minutes on a hosted runner. A simulation result is not a field result. |

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/heart-on-the-floor.png"><img src="assets/mower/heart-on-the-floor.png" alt="The heart as drawn (2026-12-16): planned in grey, the ink traced from a photo in black" width="300" height="309" loading="lazy"></a><figcaption>The heart as drawn (2026-12-16): planned in grey, the ink traced from a photo in black</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/portrait-on-the-floor.jpg"><img src="assets/mower/portrait-on-the-floor.jpg" alt="The 1 m portrait as the rig drew it on the floor (2026-12-16), steered by wheels and gyro only" width="300" height="406" loading="lazy"></a><figcaption>The 1 m portrait as the rig drew it on the floor (2026-12-16), steered by wheels and gyro only</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/santa-on-the-floor.jpg"><img src="assets/mower/santa-on-the-floor.jpg" alt="A 2 m Santa on the floor (2026-12-22), drawn in one run" width="300" height="328" loading="lazy"></a><figcaption>A 2 m Santa on the floor (2026-12-22), drawn in one run</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/word-simulated.png"><img src="assets/mower/word-simulated.png" alt="Simulated before driving: planned, wheels and gyro only, and with place and heading checked before each lane" width="300" height="280" loading="lazy"></a><figcaption>Simulated before driving: planned, wheels and gyro only, and with place and heading checked before each lane</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/face-simulated.png"><img src="assets/mower/face-simulated.png" alt="The same three for a face, the shape of the 1 m portrait" width="300" height="147" loading="lazy"></a><figcaption>The same three for a face, the shape of the 1 m portrait</figcaption></figure>

Work in review, not merged: lanes drawn in loops or there-and-back so a steady error does not pile
up, a ten-turn spin to measure the gyro's scale, a short stop about once a minute to retake the
gyro's zero, stroke ordering the way a 3D-printer slicer plans moves, and the positioning side
ready for when a receiver arrives.

## The real mower, opened (2026-12-18)

The donor is a second-hand robot mower of a common brand whose keypad failed in September 2026.
It was opened on 2026-12-18, one screw hidden under the cutting-height dial.

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/mower-opened.jpg"><img src="assets/mower/mower-opened.jpg" alt="The mower opened (2026-12-18): two wheel motors at the top, the blade motor in the middle; labels blurred" width="300" height="400" loading="lazy"></a><figcaption>The mower opened (2026-12-18): two wheel motors at the top, the blade motor in the middle; labels blurred</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/mower-blade-motor.jpg"><img src="assets/mower/mower-blade-motor.jpg" alt="The blade motor shaft and its eight wires" width="300" height="400" loading="lazy"></a><figcaption>The blade motor shaft and its eight wires</figcaption></figure>

What was inside:

- **Battery:** a standard 18 V lithium tool pack, 2.5 Ah (about 45 Wh), the kind that fits a drill.
  It sits under the main board.
- **Motors:** two wheel motors and one blade motor, all brushless with hall sensors: eight thin wires
  each (three phases and five for the sensors), about 1 ohm between phases.
- **Drivers:** the original motor drivers are on the main board and cannot be reused alone, so the
  new build brings its own drivers.
- **Modem:** 2G only. Many operators are switching 2G off, so a mower whose app control turns flaky
  may have lost its network, not its mind.
- **Stop button:** red, magnetic and rain-proof; a sensor reads it through sealed plastic over a
  three-wire lead. It is to be reused, wired so that a missing or broken signal reads as **stop**.
- **Outside:** a sealed USB-C port, a power switch, the charging contacts.

## The second build

Decided on 2026-12-19: a second build on the stripped mower body, with its own microcontroller,
a newer computer (8 GB, an NVMe disk), cheap hall-sensor drivers for the wheels, and a blade
driver that reads its current, chosen last. No part moves from the bench rig to this one.

The parts list, priced on 2026-12-18 and 19, bought one stage at a time:

| Stage | What it gives | Euro | Running total |
|---|---|---:|---:|
| A | Wheels turning: drivers, fuses, stop button, sensor, wiring | 129 | 129 |
| B | The computer on board: power converter, cooler, leads, box | 51 | 180 |
| C | Blade and safety: blade driver 80, blade power switch 12, sensors 12 | 104 | 284 |
| D | Knowing where it is: an RTK kit 346, a motion sensor 25, distance sensors 24. Parked until spring | 395 | **679** |

Optional, not counted: a base station of our own (346), a camera (35), stronger wheel drivers (178).
Not priced yet: charging in the dock, rain-proofing.

## Twelve steps to first mowing

None is ticked as of 2026-12-21. Done before the list: the teardown, the winding check, the decision,
the parts list. Steps 1 to 8 are for indoors over the winter; 9 and 10 wait for spring.

1. Hall test: turn each motor by hand and read its sensors.
2. One wheel on one driver.
3. The emergency stop, latching, before anything else is powered on the ground.
4. The microcontroller drives the wheel.
5. Both wheels.
6. The computer joins.
7. Lift, tilt and bump sensors.
8. The blade motor, with no blade fitted.
9. Position.
10. Lanes inside a boundary.
11. First mowing, with someone beside it, on the owner's go.
12. Charging in the dock (needs a design first).

## Safety rules

- The interlocks run only on the microcontroller, independent of the computer and the network.
- Heartbeat lost: blade off and a controlled stop. Coming back needs an explicit re-enable.
- A separate hardware cut for the blade, which the microcontroller must actively hold on.
- Wheels stay off the ground until the stop (step 3) works. No blade on the machine before step 11.
- The pack always goes through a fuse. Never reverse a wheel at speed.
- Any powered run on the ground needs the latching stop, and a broken stop wire must mean stop.

## Positioning

The design is one base station and the mowers, with a boundary recorded once by walking it. So far
the project has had plain satellite fixes only, **never an RTK fix**. Nothing is bought; it is parked
until spring. The code for it exists, and a simulation compares lanes from wheels and gyro alone with
lanes corrected by RTK.

## What is not shown

- A real RTK fix.
- A mower driven by our software; the twelve steps above are all open.
- Automatic rollback of the image on the rig (the board on the [embedded page](yocto.html) has it, after power cuts).
- The interlocks with real sensors (lift, tilt, bump) on a real mower.
- Anything cut.
