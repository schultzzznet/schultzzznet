---
title: "Santa's grotto: season's greetings"
tldr_what: "A Christmas card from the workshop. On 2026-12-22 our little bench rig drew a two-metre Santa on the floor with a marker, and this page plays that drive back in your browser, from the rig's own log."
tldr_why: "It is silly, and it is also the largest thing the rig has drawn: 24 strokes in one run of about seven minutes, steered by wheel counters and a gyro alone, with no camera and no marks on the floor."
tldr_use: "Watch him appear, wake the elves if you are in a hurry, and see what a robot's pauses, turns and one small sulk look like. The serious version is on the robot's own page."
reread: 2026-12-22
body_read: 2026-12-22
summary:
  - "**Season's greetings** from a workshop where the elves are motors and the sleigh is made of toy bricks."
  - "**Real:** the drive below is the rig's log of 2026-12-22: 24 strokes, 26 m driven, 15 m of it ink, 7 minutes and 10 seconds."
  - "**Not real:** the snow, the colours and the rig's hat. It owns one black marker."
  - "**One sulk:** the pen lost its place once, near the end. The rig stopped, found it again and went on."
---

# Season's greetings from Santa's grotto

{% include tldr.html %}

{% include in-short.html %}

**Ho ho ho!** Somebody asked, two days before Christmas Eve, whether the robot could draw a Santa on the floor. It could.
Here he comes again, exactly as he was driven, only about ten times faster:

<div class="grotto">
<canvas id="grotto" role="img" aria-label="An animation: a small robot seen from above draws a two-metre Santa on a parquet floor, stroke by stroke, while it snows. At the end he gets his colours."></canvas>
<p id="grotto-say" class="grotto-say"></p>
<p class="grotto-buttons"><button type="button" id="grotto-again">Draw him again</button> <button type="button" id="grotto-fast">Wake the elves (4x)</button> <button type="button" id="grotto-snow">Stop the snow</button></p>
</div>
<noscript><p>The animation needs JavaScript. The photos below do not.</p></noscript>
<script src="assets/grotto/grotto.js" defer></script>

## The real one

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/mower/santa-on-the-floor.jpg"><img src="assets/mower/santa-on-the-floor.jpg" alt="Santa on the floor, about 1.8 by 2 metres, with the rig back at his beard" width="300" height="328" loading="lazy"></a><figcaption>Santa on the floor, about 1.8 by 2 metres, with the rig back at his beard</figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center;vertical-align:top;max-width:300px"><a href="assets/grotto/santa-by-the-tree.jpg"><img src="assets/grotto/santa-by-the-tree.jpg" alt="Delivered to the right address: beside the tree" width="300" height="400" loading="lazy"></a><figcaption>Delivered to the right address: beside the tree</figcaption></figure>

## The nice list, and the other one

| Who | List | Why |
|---|---|---|
| The gyro | **Nice** | Knew which way was up from the first beard hair to the last. |
| The wheels | **Nice** | 26 metres without a complaint. By the rig's own count it came home within 2 mm. It cannot feel its wheels slip, so take that with a pinch of snow. |
| The pen lifter | **Naughty, forgiven** | Sulked once, almost six minutes in. It was sent to find its stops, said sorry, and finished the line. |
| The marker | **Nice** | 15 metres of ink. It is a whiteboard marker, so Santa wipes off the parquet again when the season is over. |
| The swivel wheel | **Coal** | It still kicks sideways after every turn on the spot. It knows what it did. |

## How to order your own Santa

1. Describe a face as a handful of lines. This one is 16 strokes of a few points each, written by the AI assistant that
   works on this project.
2. Let the planner turn them into 63 moves the rig can drive, with the pen up in between. It picks the quickest round, the way a
   3D-printer slicer does, and splits a line where it needs a sharp turn: 24 strokes in the end.
3. Drive it in the simulator first. Santa does not like surprises.
4. Clear the floor, put the rig below the beard, and say "go".

How the rig steers, what it measured on the way here and what it still cannot do is on [the robot's own page](mower.html#the-bench-rig-what-is-proven).

## A wish for the new year

That the mower learns where it is, that the wheels stay honest, and that whoever you are, reading a Christmas card
written by a workshop: **a merry Christmas, or a good and quiet end of the year, and a happy 2027.**

*The elves, the rig, and the human and the AI who keep them fed.*
