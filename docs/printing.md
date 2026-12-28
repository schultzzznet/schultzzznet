---
title: "Printing: parts as code, previewed on the workstation"
tldr_what: "The mechanical side of the platform: every printed part is source code (OpenSCAD or a Python generator) with its bolt patterns and clearances as named parameters, and the mesh, G-code and previews are build output."
tldr_why: "Buy the interfaces and print everything between them: motors, boards and batteries come off a shelf, and brackets, decks and docks are a parameter change and a few hours away. Each part is published here by one command through the same leak guard as every page."
tldr_use: "Parametric parts and a parts-as-code workflow you can adapt for your own robots and mounts, from a parameter to a spinning preview."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** the mechanical layer. Every part is source (OpenSCAD or a Python generator) with its bolt patterns and clearances as named parameters; the mesh, G-code and previews are rebuilt from it."
  - "**The idea:** buy the interfaces and print everything between them. Motors, boards and batteries come off a shelf; the brackets, decks and docks are a parameter change and a few hours away."
  - "**The chain:** a part is rendered to a mesh, previewed as a spinning GIF on the workstation, and published to this page by one command that runs the same leak guard as every other page."
  - "**The gallery is behind:** it shows 29 parts in 14 models, made on 2026-10-27. Ten newer models are merged since December and appear with the next publish, a sensor box among them."
  - "**Not there yet (2026-12-28):** the camera rover's parts do not fit together. Three of them claim the same space."
---

# Parts as code: from a parameter to a spinning preview

{% include tldr.html %}

{% include in-short.html %}

![OpenSCAD](https://img.shields.io/badge/OpenSCAD-code%20CAD-F9D72C)

Every part is **source**: an OpenSCAD file or a Python generator, with its bolt patterns and clearances as named parameters.
The mesh, the G-code and the previews are **build output**.

The first decision still holds: **buy the interfaces, print everything between them**. Motors, boards and batteries come off a
shelf. The brackets, decks and docks that join them are a parameter change and a few hours away. So the mechanics move as
fast as the software. Where the parts end up is on [Applications of the platform](applications.html#3d-printing).

## The chain

```mermaid
flowchart LR
  SRC[".scad / .py<br/>private repo"] --> WS["workstation<br/>renders the mesh"]
  WS --> GIF["turntable .gif<br/>36 frames"]
  GIF -->|"leak guard"| PAGES["this page"]
  WS -->|slicer| GC[".gcode"]
  GC -->|network| PR["printer"]
```

- **One command publishes.** It renders the previews on the workstation, runs this site's leak guard and copies them here. It
  takes only what git tracks, so a downloaded third-party model is never published.
- **Nothing runs on the cluster.** An internal gallery did, on V1.0, until 2026-11-10. On 2026-11-22 the owner decided that
  it does not come back.
- **One check asks whether the parts go together.** Run again on 2026-12-28, it **still fails with 3 problems**: in the camera rover
  the computer tray, the battery tray and the camera mast claim the same space. That list is the design's to-do list.

The source repository is private and had {{ site.data.stats.hardware.printing_commits }} commits on {{ site.data.stats.generated_at | slice: 0, 10 }}.

## What was wrong first

Most of the work was finding out that the first answer was wrong. All eight are from V1.0's gallery, read in October 2026. The
gallery is gone; the lessons are not.

**1. The renderer could not animate.** The packaged OpenSCAD failed on a virtual display from eight frames up. All 19 parts
failed in the container and worked on the workstation, which has a newer build. The fix is dull: **one process per frame**, in
parallel, with an explicit camera.

**2. You cannot judge a GIF by its frames.** The first guard counted distinct frames in the GIF. Dithering turned **one** picture
into **four** frames, and a camera that never moved scored *more* change (3.9) than a part that was spinning (2.5). A stricter
limit then failed good parts for being round. The guard that survived compares the **raw frames by exact hash**: a render is
**blank** if it equals an empty scene, and **still** if it has fewer than two distinct frames. Its test feeds it both and
**requires it to refuse both**.

**3. "It clones fine", on a machine that was logged in.** From a clean container the same clone failed. The fix is a key for this one
repository, **read back to prove that it is read-only**, and a test that a server with an unknown key is refused.

**4. `No user exists for uid 1000`.** The container ran as a numeric user with no name. HTTPS never cared; SSH refuses to start. The
access test found it before the gallery did, which is the only reason that test exists.

**5. Two gates that could not fail.** The lint step and the manifest check both ended in `|| true`. They printed their findings and
let the build go on. That is worse than no gate, because it looks like one. Both were made real.

**6. A push that logged an error and worked.** Neither the error line nor the exit code settled it; the registry's own list did. This
one is from memory, with no record, so it is the only lesson here you cannot check.

**7. A loop that worked exactly once.** The gallery made its first render on 2026-10-09 and then failed every fifteen minutes, serving a
correct but frozen page. It did the same after a restart later that month. Our reading: the loop deleted the folder it was standing in. The test ran one pass, so it could not see
the second. It was never fixed; it went with the gallery.

**8. A gate broken by the file it protects.** The smoke test expected 28 parts because it counted every mesh in the repository. The
gallery served 20. A check that cannot pass is as useless as one that cannot fail.

## The parts

The gallery below was made on 2026-10-27. **Ten newer models have been merged since and are not in it yet:**

- a printed copy of an open LEGO Technic frame, and a small plate for the same holes. The frame fits hole for hole (2026-11-03); a fit gauge
  gave 5.1 mm for axles and 4.9 mm for pins;
- a marker holder, for the robot that [draws on the floor](mower.html#it-draws);
- a flat holder for a gyro board, still marked as designed and not printed;
- a mount for a bike lamp, whose printed part fits, and a lamp shield;
- two knife holders and a laptop rack;
- a thin box for a sensor board (merged 2026-12-15). Only its footprint is measured so far.

They appear here at the next publish. The drone frame and its floats are finished work, not a plan: a later decision narrowed the
scope to ground machines. The camera's tilt mount was drawn with assumed servo sizes.

<!-- parts:begin - generated by thePrintingIn3D publish_pages.py -->

**29 parts in 14 models**, rendered from `aa1c78e`.

### bracket — gusseted L-bracket

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/bracket/bracket.gif?v=2dcefa0da38a" alt="bracket" width="300" height="225" loading="lazy"><figcaption><code>bracket</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/bracket/l_bracket.gif?v=0007932d54b9" alt="l_bracket" width="300" height="225" loading="lazy"><figcaption><code>l_bracket</code></figcaption></figure>

### cube — 20 mm calibration cube

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/cube/calibration_cube_20mm.gif?v=5a4a6ad47903" alt="calibration_cube_20mm" width="300" height="225" loading="lazy"><figcaption><code>calibration_cube_20mm</code></figcaption></figure>

### cupholder — boat / bulkhead cup holder

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/cupholder/cupholder.gif?v=ee4bd56938dc" alt="cupholder" width="300" height="225" loading="lazy"><figcaption><code>cupholder</code></figcaption></figure>

### drone_frame — printable 5" quad frame

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/drone_frame/arm.gif?v=a674455d31e3" alt="arm" width="300" height="225" loading="lazy"><figcaption><code>arm</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/drone_frame/frame_plate.gif?v=51fa88b314dd" alt="frame_plate" width="300" height="225" loading="lazy"><figcaption><code>frame_plate</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/drone_frame/motor_mount.gif?v=9735e5474676" alt="motor_mount" width="300" height="225" loading="lazy"><figcaption><code>motor_mount</code></figcaption></figure>

### keychain_tag — custom name tag

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/keychain_tag/keychain_tag.gif?v=021e02942775" alt="keychain_tag" width="300" height="225" loading="lazy"><figcaption><code>keychain_tag</code></figcaption></figure>

### pencil_pot — round cup / small plant pot

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/pencil_pot/pencil_pot.gif?v=000e91666234" alt="pencil_pot" width="300" height="225" loading="lazy"><figcaption><code>pencil_pot</code></figcaption></figure>

### phone_stand — angled phone / tablet stand

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/phone_stand/phone_stand.gif?v=55b0a69b5707" alt="phone_stand" width="300" height="225" loading="lazy"><figcaption><code>phone_stand</code></figcaption></figure>

### PRIVAT / INDKØRSEL FORBUDT: a no-entry sign with a PRIVAT bar

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/private_sign/private_sign.gif?v=36f8c167b637" alt="private_sign" width="300" height="225" loading="lazy"><figcaption><code>private_sign</code></figcaption></figure>

### quad_floats — bolt-on water landing gear

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/quad_floats/float_lid.gif?v=39f0fb7f982f" alt="float_lid" width="300" height="225" loading="lazy"><figcaption><code>float_lid</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/quad_floats/float_pod.gif?v=48ac421955e6" alt="float_pod" width="300" height="225" loading="lazy"><figcaption><code>float_pod</code></figcaption></figure>

### rover_deck — printable payload deck for the camera rover

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/battery_tray.gif?v=8733ef3cdbd9" alt="battery_tray" width="300" height="225" loading="lazy"><figcaption><code>battery_tray</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/bumper.gif?v=7a1fd7a41017" alt="bumper" width="300" height="225" loading="lazy"><figcaption><code>bumper</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/camera_mast.gif?v=5d3ec58f6d0a" alt="camera_mast" width="300" height="225" loading="lazy"><figcaption><code>camera_mast</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/deck.gif?v=7d5ea27e5423" alt="deck" width="300" height="225" loading="lazy"><figcaption><code>deck</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/pi_tray.gif?v=b2eafd097bc1" alt="pi_tray" width="300" height="225" loading="lazy"><figcaption><code>pi_tray</code></figcaption></figure>

### rover_dock — charge + alignment dock for the camera rover

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_dock/dock.gif?v=d8a8fa2fbded" alt="dock" width="300" height="225" loading="lazy"><figcaption><code>dock</code></figcaption></figure>

### sg90_pan_mount: the camera pan servo, screwed to the LEGO baseplate

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/cal_post.gif?v=a4d9e05a87c9" alt="cal_post" width="300" height="225" loading="lazy"><figcaption><code>cal_post</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/cal_post_left.gif?v=e84dd530c959" alt="cal_post_left" width="300" height="225" loading="lazy"><figcaption><code>cal_post_left</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/cal_rail.gif?v=78bcb6d99f81" alt="cal_rail" width="300" height="225" loading="lazy"><figcaption><code>cal_rail</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/cam_tilt_mount.gif?v=25bc9b2a53f9" alt="cam_tilt_mount" width="300" height="225" loading="lazy"><figcaption><code>cam_tilt_mount</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/cam_tilt_spacer.gif?v=7e727a757132" alt="cam_tilt_spacer" width="300" height="225" loading="lazy"><figcaption><code>cam_tilt_spacer</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/fit_gauge.gif?v=abbb109b34dd" alt="fit_gauge" width="300" height="225" loading="lazy"><figcaption><code>fit_gauge</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/pan_anchor.gif?v=32c945ae6d0e" alt="pan_anchor" width="300" height="225" loading="lazy"><figcaption><code>pan_anchor</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/sg90_pan_mount/pan_mount.gif?v=d17b0250b1e1" alt="pan_mount" width="300" height="225" loading="lazy"><figcaption><code>pan_mount</code></figcaption></figure>

### split_demo — when the part is bigger than the printer

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/split_demo/split_beam.gif?v=c132e9fabf91" alt="split_beam" width="300" height="225" loading="lazy"><figcaption><code>split_beam</code></figcaption></figure>

### technic_baseplate — a big LEGO-pin baseplate, in two halves

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/technic_baseplate/technic_baseplate.gif?v=8c291145d429" alt="technic_baseplate" width="300" height="225" loading="lazy"><figcaption><code>technic_baseplate</code></figcaption></figure>

<!-- parts:end -->

---

<sub>Written for publication. No hostnames, addresses or credential locations appear here,
and a guard fails the build if they ever do. The parts section is regenerated by the
source repository's `make publish`, which runs that same guard before it commits.</sub>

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
