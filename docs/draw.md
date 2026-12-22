---
title: "Draw for the robot"
tldr_what: "Draw something, or pick a picture of a drawing, and see how our little bench rig would draw it on the floor: which lines, how big, and about how long. Then hand it in, and a person here decides what gets drawn."
tldr_why: "A reader asked for a page where you hand in a drawing and the robot takes it from there. This is the first piece of that. The robot already draws; what was missing is the way in."
tldr_use: "A pattern for turning a picture into robot strokes in the browser, handing it in without a server of our own, and an honest list of what still has to be built."
reread: 2026-12-22
body_read: 2026-12-22
summary:
  - "**Works now:** draw with a finger or pick a picture, choose a size up to 2 m, watch a sketch of the drive, and hand it in with one button."
  - "**Private until you send it:** the drawing stays in your browser until you press *Send it to the robot*. That opens a form at GitHub, and what you hand in there is public. It needs a free account."
  - "**Not built:** a queue that runs by itself, and the message that says the robot can be put in place."
  - "**On purpose:** a person looks at each drawing and says go. The robot never starts by itself."
---

# Draw for the robot

{% include tldr.html %}

{% include in-short.html %}

<div class="draw">
<canvas id="draw" role="img" aria-label="A square sheet to draw on. The buttons below load an example or a picture instead."></canvas>
<p id="draw-say" class="draw-say" aria-live="polite"></p>
<p class="draw-size"><label for="draw-size">Longest side on the floor</label> <input type="range" id="draw-size" min="50" max="200" step="10" value="150"> <output id="draw-size-say" for="draw-size">1.5 m</output></p>
<p class="draw-buttons"><button type="button" id="draw-go">Watch it drive</button> <button type="button" id="draw-send">Send it to the robot</button></p>
<p class="draw-buttons draw-more"><button type="button" id="draw-example">Show me a boat</button> <label class="draw-file">Use a picture <input type="file" id="draw-file" accept="image/*"></label> <button type="button" id="draw-undo" disabled>Undo</button> <button type="button" id="draw-clear" disabled>Clear</button> <button type="button" id="draw-save" disabled>Save the file</button></p>
</div>
<noscript><p>Drawing needs JavaScript.</p></noscript>
<script src="assets/draw/draw.js?v={{ site.time | date: '%s' }}" defer></script>

**What works best:** a few long, dark lines on white paper. The robot has one marker, so there are no colours and no
shading, and a photo of a face turns into a tangle.

**What the numbers are:** the time is a rough estimate, set by the robot's two big drawings so far, and the drive shown is a sketch.
The robot's own planner picks a better route and rounds off what it cannot steer.

**What happens when you send it:** a form opens at GitHub with your drawing already in it, as a link. Tick the box and press
*Create*. That makes a public issue, where you also get the answer. It needs a free GitHub account. GitHub gets the drawing when
the form opens; nobody else sees it before you press *Create*. A very detailed drawing is made a little simpler to fit, at most 1 cm off on the floor, and the page says so.

## From your drawing to the floor

| Step | Who | State |
|---|---|---|
| 1. Draw, and send it to the robot | You | **Works**, on this page |
| 2. Plan the drive and run it in the simulator | We, by hand | **Works**. It is how [Santa](grotto.html) and [the portrait](mower.html#the-bench-rig-what-is-proven) were made |
| 3. Wait in a queue | You | By hand: the open issues are the queue, and a person picks |
| 4. Hear that it is your turn: clear the floor and put the robot on its mark | The person with the robot | By hand: a comment on your issue |
| 5. Look at the drawing, and say go | The person with the robot | **Stays a person's job** |
| 6. Draw | The robot | **Works** |

No drawing made on this page has been drawn on a floor yet.

**Why not all by itself?** Two reasons. A robot that moves needs someone beside it who has seen that the floor is clear. And a page
where anyone can hand in a picture will sooner or later get one that nobody wants on their floor.

## Where the idea came from

A reader [asked for it](https://github.com/schultzzznet/schultzzznet/issues/81) on 2026-12-22, the day the robot drew its Santa.
The use we like best is an event: the robot has already drawn something, and then it takes requests.
How it steers, and what it still cannot do, is on [the robot's own page](mower.html).
