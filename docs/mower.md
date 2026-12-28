---
title: "One robot: it draws, it mows"
tldr_what: "A small LEGO model that follows a plan across the floor. With a pen it draws; with a toy propeller on the same motor it is a mower in miniature. Everything so far was indoors. A real mower body, opened on 2026-12-18, comes next."
tldr_why: "On the model, mistakes are cheap: the wheel counters flattered every curve until ink on the floor and a gyro told the truth. The page shows what is proven, with numbers, and what is only planned."
tldr_use: "A worked split between a safety microcontroller and a planning computer, one motor with two tools, a teardown of a common robot mower, a staged parts list with prices, and a twelve-step plan from bench to first mowing."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** a learning project, not the killer app. One indoor model built for two jobs that are the same skill, driving a plan across a surface. The tool decides the job."
  - "**It draws:** a heart and a 1 m portrait (2026-12-16), and a Santa of about 1.8 by 2 m in one run of 7 minutes (2026-12-22), steered by wheels and gyro only."
  - "**It mows, in miniature:** it drives parallel lanes (2026-11-06), and its propeller starts and stops on command and stops the machine when it seems blocked (2026-10-11). Those were separate tests; no run with both at once is on record, and nothing has cut grass."
  - "**Next, outdoors:** a second build on a real mower's body, about 338 euro of parts left to buy and twelve steps to first mowing, none done yet. Since 2026-12-28 it has wiring drawings and a step-by-step build guide. Since 2026-12-25 it is to find its way by what it sees, with plain GPS as a guide. Nothing of that is built."
  - "**Not shown:** anything outdoors, finding its way with a camera, satellite positioning good to a centimetre (RTK), a real mower driven by our software, the rig falling back to its old software after a bad update, anything cut."
---

# One robot: it draws, it mows

{% include tldr.html %}

{% include in-short.html %}

**Built to draw and mow anything, inside and outside: thin air for testing, grass for real.** So far it has done the inside
and the thin air.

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
update or reboot, and the worst outcome is a mower that stands still. The small chip's own program can hang too.
The second build gets a watchdog for that (written, not tried on a board yet); the model has none.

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

Merged on 2026-12-28, after waiting since the middle of the month: the quickest way round all strokes of a drawing, a ten-turn spin that measures
the gyro's scale, lanes driven in loops so that a steady error does not pile up, and a pen that moves while the rig rolls. In the
simulator the loops cut the error between neighbouring lanes from about 4 mm to 1 mm. On the floor (2026-12-16) they did not hold: the strokes tilted by up to
about 10 degrees, because of the spins. Half circles between the lanes brought that under 1 degree in a short test, and are now the standard for wide pictures.
Still on side branches: the change that allows drawings up to 2 m high (the Santa), and a simulation of lanes corrected by RTK.

## Next: a real mower

Robot mowers are thrown away while their battery, motors, wheels and body still work; what fails
is usually the board, the app or the network it relies on. The next build keeps the mechanical parts
and gets a new brain of the same design as the model's, on its own new parts. Instead of bouncing at random inside a buried wire, the mower is to know
where it is and mow tidy back-and-forth lanes inside a boundary that was recorded once.

**Eyes first (decided 2026-12-25, not built, not proven).** The first plan was satellite positioning good to a centimetre
(RTK), and its receiver alone cost more than the wheels, the computer and the blade stages together. The new plan is simple and visual, with
standard parts:

- **A camera, mounted fixed,** corrects the position by what it sees. No pan and no tilt, so there is less to adjust.
- **Wheel counters and a gyro** carry it from one moment to the next, as on the model.
- **Plain GPS** says roughly where it is, to a few metres. It is a guide, not the answer.
- **RTK, distance sensors and an AI chip are options.** None is bought before a test shows that it is needed.

**The test is in spring 2027, on one lawn, without a blade,** once with the camera and once without it. What counts as good enough is
written down before the test, and it is measured from the outside, not by the robot itself. If it is not enough, the
result says what to change: a faster computer if it sees too slowly, RTK if it cannot tell where it is. What makes it
safe does not wait for the result and does not rest on the camera: the stops stay on the microcontroller.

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
  three-wire lead. It may be added later, wired so that a missing or broken signal reads as **stop**.
  The second build starts with a new latching button that cuts the wheels' power directly.
- **Outside:** a sealed USB-C port, a power switch, the charging contacts.

## The second build

Decided on 2026-12-19: a second build on the stripped mower body, with its own microcontroller,
a newer computer (8 GB, an NVMe disk), cheap hall-sensor drivers for the wheels, and a blade
driver that reads its current, chosen last. No part moves from the bench rig to this one.

**It has drawings and a build guide since 2026-12-28:** the wiring of the brushless motors, and every step from the first sensor
test to the first drive. The model has a guide of its own, and one page compares the two. Nobody has built from either yet, so
they are checked against the sources and not against a soldering iron.

The parts list, bought one stage at a time. It counts what is left to buy; nothing is ordered. The prices are from December 2026, many of them
estimates. The total was 679 euro at first, and 369 when the camera took the place of RTK on 2026-12-26. Then the parts already in the
drawer were taken off, and the parts that the drawings showed to be missing were added.

| Stage | What it gives | Euro | Running total |
|---|---|---:|---:|
| A | Wheels turning: drivers, fuses, a limited supply for the first power-up, stop button, sensor, wiring | 183 | 183 |
| B | The computer on board: power converter, leads, box | 45 | 228 |
| C | Blade and safety: blade driver, blade power switch, sensors | 110 | **338** |
| D | Knowing where it is: a camera, plain GPS and a motion sensor. For spring; all three are in the drawer, not tested yet | 0 | 338 |

Options, not counted, only if a test shows the need: an RTK receiver (346) and a base station of our own (346), distance
sensors (24), stronger wheel drivers (178), an AI chip for seeing (not priced).
Not priced yet: charging in the dock, rain-proofing. A charger that fits the battery is here, so the battery is taken out to charge. The mower's own dock still works, but charging in it needs a design first: the charging electronics went with the old board.

**Slow on purpose.** The first version gets a 3 A fuse for its wheels and a small relay that must be held on for the wheels to have power
at all. Less power means a slower mower, and a mistake that costs less.

**What the program does since 2026-12-28,** in tests on a desk computer and not on a real machine:

- **Not sure where it is, no blade.** When the position may be off by half a metre or more, the blade goes off at once. It may turn again only
  after a full second of a sure position. With plain GPS alone that means never, so the blade waits for the camera work.
  This rule runs on the planning computer. It is not one of the safety stops; those stay on the small chip.
- **The wheels are less strict.** Well inside the boundary the mower creeps on slowly. Outside the boundary, in a no-go zone, or unsure near an edge, it stops.

Written, and not tried on a board yet: if the small chip's program hangs for about a second, the chip restarts, and then starts with the motors off and nothing armed.
The first model does not have this; it stays as it is.

## Twelve steps to first mowing

None is ticked as of 2026-12-28. Done before the list: the teardown, the winding check, the decision,
the parts list, the wiring drawings and the build guide. Steps 1 to 8 are for indoors over the winter; 9 and 10 wait for spring.

1. Hall test: turn each motor by hand and read its sensors.
2. One wheel on one driver.
3. The emergency stop, latching, before anything else is powered on the ground.
4. The microcontroller drives the wheel.
5. Both wheels.
6. The computer joins.
7. Lift, tilt and bump sensors.
8. The blade motor, with no blade fitted.
9. Position, from the camera, the wheels, the gyro and plain GPS.
10. Lanes inside a boundary, with no blade. If it cannot tell where it is, it stands still.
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

Since 2026-12-25 the design is [eyes first](#next-a-real-mower): the camera, the wheels and the gyro say where the mower is, and plain
GPS is the guide. The boundary is still recorded once, and the check that the mower stays inside it does not change. **None of the seeing is
built,** and it is not known whether these parts alone can hold a mower inside a boundary. Step 10 decides that, without a blade.

RTK is an option, parked until the test in spring 2027. So far the project has had plain satellite fixes only, **never an
RTK fix**, and no RTK part is bought for the mower. The code for it exists, and a simulation compares lanes from wheels and gyro
alone with lanes corrected by RTK.

## What is not shown

- Anything outdoors: every run so far was on a floor.
- Lanes and the propeller together in one recorded run.
- Finding its way with a camera: decided, not built.
- A real RTK fix.
- A mower driven by our software; the twelve steps above are all open.
- A rollback after a bad update on the rig. Power cuts once made it start from the other slot by itself (2026-10-13); the board on the
  [embedded page](yocto.html) has shown a real one.
- The interlocks with real sensors (lift, tilt, bump) on a real mower.
- Anything cut.
