---
title: "One robot: it draws, it mows"
tldr_what: "A small LEGO model that follows a plan across the floor. With a pen it draws; with a toy propeller on the same motor it is a mower in miniature. Everything so far was indoors. A real mower body, opened on 2026-12-18, comes next."
tldr_why: "On the model, mistakes are cheap: the wheel counters flattered every curve until ink on the floor and a gyro told the truth. The page shows what is proven, with numbers, and what is only planned or an idea."
tldr_use: "A worked split between a safety microcontroller and a planning computer, one motor with two tools, a teardown of a common robot mower, a staged parts list with prices, and a twelve-step plan from bench to first mowing."
reread: 2026-12-22
body_read: 2026-12-22
summary:
  - "**What it is:** a learning project, not the killer app. One indoor model built for two jobs that are the same skill, driving a plan across a surface. The tool decides the job."
  - "**It draws:** a heart and a 1 m portrait (2026-12-16), and a Santa of about 1.8 by 2 m in one run of 7 minutes (2026-12-22), steered by wheels and gyro only."
  - "**It mows, in miniature:** it drives parallel lanes (2026-11-06), and its propeller starts and stops on command and stops the machine when it seems blocked (2026-10-11). Those were separate tests; no run with both at once is on record, and nothing has cut grass."
  - "**Next, outdoors:** a second build on a real mower's body, 679 euro of parts in four stages and twelve steps to first mowing, none done yet. Marking the lines of a tennis court or on a golf course is an idea, with nothing built for it."
  - "**Not shown:** anything outdoors, satellite positioning good to a centimetre (RTK), a real mower driven by our software, a painted line, the rig falling back to its old software after a bad update, anything cut."
---

# One robot: it draws, it mows

{% include tldr.html %}

{% include in-short.html %}

It is an indoor LEGO model with some printed parts, a small computer and three motors: two for the wheels and one for the
tool. It has drawn on nothing but the floor of one room, and mowed nothing but the air in that same room. But everyone
has to start somewhere, and it is built for both. Elsewhere on this site it is called the bench rig, or just the rig.

This page is the robot in depth. The short version, with how it uses the platform, is on
[Applications](applications.html#the-mower). The embedded image it runs is on
[Embedded (Yocto)](yocto.html), how its two programs are built, tested and kept in step is on
[The robot's software](robot-software.html), and the printed frame is on [3D printing](printing.html).

## One robot, two tools

Drawing and mowing are the same skill: know where you are, follow a plan across a surface, and work only where the plan
says so. The computer, the wheels, the gyro and the stop are shared. Even the motor is: with a propeller on it, it plays
the blade; with a lever on it, it lifts a pen. The tool is changed by hand, and each tool has its own build of the
microcontroller's program.

| Job | Tool | What it has done | What it has not |
|---|---|---|---|
| **Draw**, on the floor | Pen | A heart, a 1 m portrait and a 2 m Santa | Anything outdoors |
| **Mow**, in miniature | Toy propeller | Parallel lanes; the propeller on and off by command; a stop when it seems blocked | Lanes and propeller in one recorded run; any grass |
| **Mow**, for real | Blade, on a real mower's body | Nothing yet: opened, measured, parts listed | All [twelve steps](#twelve-steps-to-first-mowing) |
| **Mark** a tennis court or a golf course | Paint | Nothing: [an idea](#an-idea-marking-lines) | Everything |

## It draws

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/heart-on-the-floor.png"><img src="assets/mower/heart-on-the-floor.png" alt="The heart as drawn (2026-12-16): planned in grey, the ink traced from a photo in black" width="300" height="309" loading="lazy"></a><figcaption>The heart as drawn (2026-12-16): planned in grey, the ink traced from a photo in black</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/portrait-on-the-floor.jpg"><img src="assets/mower/portrait-on-the-floor.jpg" alt="The 1 m portrait as the rig drew it on the floor (2026-12-16), steered by wheels and gyro only" width="300" height="406" loading="lazy"></a><figcaption>The 1 m portrait as the rig drew it on the floor (2026-12-16), steered by wheels and gyro only</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/santa-on-the-floor.jpg"><img src="assets/mower/santa-on-the-floor.jpg" alt="A 2 m Santa on the floor (2026-12-22), drawn in one run" width="300" height="328" loading="lazy"></a><figcaption>A 2 m Santa on the floor (2026-12-22), drawn in one run</figcaption></figure>

The portrait is 172 short straight drives: 15.5 m driven, 8.8 m of it in ink. Its outline is within a few mm of the plan;
single features are 20 to 30 mm off. Santa is 24 strokes in one run: 26 m driven, 15 m of it in ink, not yet measured
against the plan. There was no camera, no satellite positioning and no marks on the floor to
steer by.

Try it: [Draw for the robot](draw.html) shows how the rig would draw your own picture, and
[Santa's grotto](grotto.html) plays Santa's drive back from the rig's own log.

## It mows, in miniature

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-propeller.jpg"><img src="assets/mower/bench-rig-propeller.jpg" alt="The model from below, before the electronics (September 2026): the toy propeller sits where a blade would" width="300" height="400" loading="lazy"></a><figcaption>The model from below, before the electronics (September 2026): the toy propeller sits where a blade would</figcaption></figure>

A mower does two things at once: it drives tidy lanes, and it keeps a blade turning on the lanes and still everywhere
else. The model has done both parts, one at a time.

- **The lanes:** three of 800 mm, 200 mm apart, within about 1 degree of the tape and about 7 mm off at the end
  (2026-11-06). With the gyro steering the turns, three runs of three lanes ended within 5 mm of the planned point by the
  rig's own count; in the ink each lane repeated within about 12 mm (2026-12-15).
- **The blade:** the propeller runs and stops on command. If it is told to turn and its counter stands still, the
  microcontroller calls it blocked and stops the whole machine, wheels included (2026-10-11). That check is in the
  propeller's program only: with the pen, a jammed lifter switches off its own motor and the wheels keep going.
- **Both together:** only in the simulator, where the lane planner meant for the real mower mows a whole garden, blade on
  along the lanes and off elsewhere. The lanes on the floor came from the bench tool, not from that planner. No run on the floor with the
  propeller turning on the lanes is on record.

Switching the tool is the easy part, and it is shown: for Santa the rig lowered and lifted the pen for 24 strokes, each at its
place in the drive, with the same motor that turns the propeller. A blade that runs on the lanes and stops between them is
that same job.

It has cut nothing. A propeller is not a blade, and a floor is not a lawn.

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

The model is the bench rig: the computer on the A/B image, the microcontroller, two small motor drivers, wheel counters,
a gyro, a camera and a hobby satellite receiver, on a frame of LEGO and printed parts. Its rule since 2026-12-19: it stays
as it is, as a known-good machine to compare a new build against.

The lesson it taught again and again: **the wheel counters flattered every curve**. They cannot
see a wheel slip. Ink on the floor, measured by hand, was the referee, and the gyro fixed what
the ink showed.

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-top.jpg"><img src="assets/mower/bench-rig-top.jpg" alt="The bench rig from above: computer, microcontroller, drivers, gyro, receiver, battery" width="300" height="225" loading="lazy"></a><figcaption>The bench rig from above: computer, microcontroller, drivers, gyro, receiver, battery</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-side.jpg"><img src="assets/mower/bench-rig-side.jpg" alt="From the side: the printed frame and the wheels" width="300" height="400" loading="lazy"></a><figcaption>From the side: the printed frame and the wheels</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/bench-rig-square.jpg"><img src="assets/mower/bench-rig-square.jpg" alt="In the taped 80 cm square on the floor, the referee" width="300" height="225" loading="lazy"></a><figcaption>In the taped 80 cm square on the floor, the referee</figcaption></figure>

| Date | What | Result |
|---|---|---|
| 2026-09-20 | Computer and microcontroller talk both ways | Proven. Heartbeat loss stops the motors in about 410 ms; the computer re-flashes the chip. |
| 2026-10-09 | A whole-image update over the network, slot A to slot B | Proven. The safety pins read 0 faults in 1429 and 953 samples. A plain fix from 12 satellites (HDOP 0.9), **no RTK**. Automatic rollback was not tested on this rig that day. |
| 2026-10-11 | The propeller as a stand-in for the blade | Proven, with the rig standing still. A 6-second run at 30 percent power. With its sensor lead lifted, the microcontroller took the blade for blocked and stopped the whole machine after about 3 seconds, twice. |
| 2026-10-13 | Motors on wheel counters, no blade | Proven. 712 ticks per wheel turn, 2777 per metre. An 80 cm square closed between 0.2 and about 22 cm over five runs; wheel slip about 2 degrees per corner. |
| 2026-10-26 | The same square after fitting the track width | Proven. Every corner inside 2 cm, at 200 mm/s. |
| 2026-11-06 | Three parallel 800 mm lanes, 200 mm apart | Proven. Within about 1 degree of the tape, ends about 7 mm off. |
| 2026-12-11 | Gyro fitted and calibrated | Proven. 200 readings a second, 0 read errors, noise 0.038 degrees a second. |
| 2026-12-15 | Turns steered by the gyro | Proven. Four full spins ended "dead north again" (gyro -360.9 degrees against the counters' -360.2). Three runs of three lanes ended at 796/398, 805/401 and 798/402 mm for a planned 800/400 by the rig's own count; the gap between lanes 2 and 3 was 197 to 218 mm for 200. The gyro caught 16.4, 6.0 and 15.7 degrees of turning the counters missed. |
| 2026-12-16 | Drawing with a pen | Proven. A pen on a printed lifter (20 up and down moves, 0.48 to 0.61 s each). A 380 mm heart in 23 s, ink on average 13 mm from the plan, 32 mm at worst. A 1 m portrait from 172 legs: 15.5 m driven, 8.8 m of it in ink, two runs, 11.5 minutes; the outline within a few mm, single features 20 to 30 mm off. Wheels and gyro only. |
| 2026-12-22 | A Santa, about 1.8 by 2 m, twice the portrait's height | Proven. 24 strokes in one run of 7 minutes and 10 seconds: 26 m driven, 15 m of it in ink. The pen lifter failed once and reset itself. By the rig's own count it ended 2 mm from its start; the real distance and the ink have not been measured. The drive plays back in [Santa's grotto](grotto.html). Try a drawing of your own on [Draw for the robot](draw.html). |
| nightly | Simulation gate | Proven as a test, runs in a few minutes on a hosted runner. A simulation result is not a field result. |

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/word-simulated.png"><img src="assets/mower/word-simulated.png" alt="Simulated before driving: planned, wheels and gyro only, and with place and heading checked before each lane" width="300" height="280" loading="lazy"></a><figcaption>Simulated before driving: planned, wheels and gyro only, and with place and heading checked before each lane</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/face-simulated.png"><img src="assets/mower/face-simulated.png" alt="The same three for a face, the shape of the 1 m portrait" width="300" height="147" loading="lazy"></a><figcaption>The same three for a face, the shape of the 1 m portrait</figcaption></figure>

Work in review, not merged: lanes drawn in loops or there-and-back so a steady error does not pile
up, a ten-turn spin to measure the gyro's scale, a short stop about once a minute to retake the
gyro's zero, stroke ordering the way a 3D-printer slicer plans moves, and the positioning side
ready for when a receiver arrives.

## Next: a real mower

Robot mowers are thrown away while their battery, motors, wheels and body still work; what fails
is usually the board, the app or the network it relies on. The next build keeps the mechanical parts
and gets a new brain of the same design as the model's, on its own new parts. Instead of bouncing at random inside a buried wire, the mower is to know
where it is from satellite positioning (RTK, which corrects a plain fix to about a centimetre) and
mow tidy back-and-forth lanes inside a boundary that was recorded once.

The north star is written down as "drop it into any garden and it figures the rest out; the only
human input is a WiFi code". That is an aspiration, not a result. The roadmap calls the current
state **Phase 0**, and it climbs an autonomy ladder from L0 (remote control) to L5. A small on-board
AI is planned for setup and reasoning only. It is never in the safety or control path.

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

None is ticked as of 2026-12-22. Done before the list: the teardown, the winding check, the decision,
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

Written for the real mower, with a real blade. The model already follows the first two.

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

## An idea: marking lines

A machine that can draw on a floor and find its way on a lawn could also mark one: a tennis court, the
out-of-bounds and walking lines on a golf course, or a picture for an event. It is drawing again, larger, outdoors and
with paint, on the same body as the mower. Robots that mark lines on grass exist already; this would not be a new invention. For us it is an idea, not a plan. Nothing is
built, bought or decided.

What stands in the way:

- **Position.** Small errors add up with distance. Santa took 26 m of driving; the lines of one tennis court
  add up to roughly 150 m, and those on a golf course to far more. Wheels and a gyro cannot hold that. It needs the positioning above, which is parked
  until spring.
- **Paint.** A tank, a pump and a nozzle, none of them in the parts list, and nobody has measured whether they fit on the
  mower's body.
- **One tool at a time.** The blade has to be locked off while it marks. That fits the rule that only the microcontroller
  permits the blade.

## What is not shown

- Anything outdoors: every run so far was on a floor.
- Lanes and the propeller together in one recorded run.
- A painted line.
- A real RTK fix.
- A mower driven by our software; the twelve steps above are all open.
- A rollback after a bad update on the rig. Power cuts once made it start from the other slot by itself (2026-10-13); the board on the
  [embedded page](yocto.html) has shown a real one.
- The interlocks with real sensors (lift, tilt, bump) on a real mower.
- Anything cut.
