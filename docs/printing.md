---
title: Printing — parts as code, previewed on the workstation
tldr_what: "The mechanical side of the platform: every printed part is source code (OpenSCAD or a Python generator) with its bolt patterns and clearances as named parameters, and the mesh, G-code and previews are build output."
tldr_why: "Buy the interfaces and print everything between them: motors, boards and batteries come off a shelf, and brackets, decks and docks are a parameter change and a few hours away. Each part is published here by one command through the same leak guard as every page."
tldr_use: "Parametric parts and a parts-as-code workflow you can adapt for your own robots and mounts, from a parameter to a spinning preview."
reread: 2026-12-13
body_read: 2026-11-26
summary:
  - "**What it is:** the mechanical layer of the estate. Every part is source (OpenSCAD or a Python generator) with its bolt patterns and clearances as named parameters; the mesh, G-code and previews are build output, rebuilt from it."
  - "**The idea:** buy the interfaces and print everything between them. Motors, boards and batteries come off a shelf; the brackets, decks and docks are a parameter change and a few hours away."
  - "**The chain:** a part is rendered to a mesh, previewed as a spinning GIF on the workstation, and published to this page by one command that runs the same leak guard as every other page. The gallery pod that also rendered previews ran on V1.0 and is gone (2026-11-10)."
  - "**The parts list is dated:** regenerated 2026-10-27, 29 parts in 14 models. Nine newer models (Technic-style frame and plate, a marker holder, a lamp mount and shield, a knife holder, a laptop rack, a wheel yoke, a gyro holder) sit on a side branch with no pull request to main, so they are not listed yet (read 2026-12-13)."
---

# Parts as code: from a parameter to a spinning preview

{% include tldr.html %}

{% include in-short.html %}

Where printing sits among the applications of the platform (a source of parts for the rig and the rover, not a workload on the cluster) is on [Applications of the platform](applications.html#3d-printing).

![OpenSCAD](https://img.shields.io/badge/OpenSCAD-code%20CAD-F9D72C)
![Prusa](https://img.shields.io/badge/printer-CORE%20One%2B-FA6831)
![k3s](https://img.shields.io/badge/gallery%20pod-previous%20platform-lightgrey)

The mechanical layer of the estate. Every part is **source**: an OpenSCAD file or a
standard-library Python generator, with its bolt patterns and clearances as named
parameters. The mesh, the G-code and the previews are **build output**, rebuilt from the
source. The G-code is never committed. The rover's meshes and previews are, since
2026-10-07, so they are available offline, and the previews on this page are copies
committed to this public site repository. The source repository, {{ site.data.stats.hardware.printing_commits }} commits as of
{{ site.data.stats.generated_at | slice: 0, 10 }}, is private. This page is published from it by one command that
renders the previews on the workstation, not on a cluster. Until 2026-11-10 an internal gallery
also rendered them in a pod on V1.0; **no gallery pod runs on the new cluster**
(checked 2026-11-11), and none is planned in the platform repository (checked 2026-11-11).
On 2026-11-22 the owner decided that the gallery stays with the printing repository and is
not hosted on the cluster (read 2026-11-26). Rendering on the workstation is the path now.

The design idea is the one in the first decision record: **buy the interfaces, print
everything between them**. Motors, boards and batteries come off a shelf; the brackets,
decks and docks that join them are a parameter change and a few hours away. That moves
mechanics into the same fast-iteration loop as the software.

## The chain

*V1.0 (retired 2026-11-10), as last read 2026-10-27: the gallery pod, the print-job
CronJob and the ingress in the diagram below and the first two bullets after it. The workstation
path in the diagram is the one in use now (2026-11-11, still so on 2026-11-26). Everything about the pod is kept as dated
history; the lessons below are why.*

```mermaid
flowchart LR
  SRC[".scad / .py<br/>private repo"] -->|"clone · read-only key"| POD["gallery pod<br/>V1.0, gone 2026-11-10"]
  POD --> STL[".stl"]
  STL --> GIF["turntable .gif<br/>36 frames"]
  GIF --> WEB["internal gallery<br/>V1.0"]
  STL -->|PrusaSlicer| GC[".gcode"]
  GC -->|PrusaLink| PR["printer"]
  SRC -->|"make publish · renders locally"| WS["workstation render"]
  WS --> PAGES["this page"]
```

- **One toolchain image** (V1.0): OpenSCAD, PrusaSlicer, ffmpeg and a virtual X server. Its tag
  is the content hash of its own Containerfile, so the tag changes exactly when the
  toolchain does. The parts were *not* baked in; the pod cloned the repository at run time,
  so a push changes what gets rendered without a rebuild.
- **The gallery (V1.0)** was a Deployment that re-cloned the repository every fifteen minutes,
  re-rendered every part only when the commit had changed, and served the result behind the
  cluster's ingress. That was the design; lesson 7 says what it did in practice. The **print job**
  was a CronJob running the same chain through slicing and upload. It was suspended when I
  checked on 2026-10-09, and it is gone with the cluster.
- Both ran as non-root on a **read-only root filesystem**, with every capability dropped.
- **Everything is a make target.** `make deploy` (V1.0) gates on the unit tests, the real renderer
  in the real image under the pod's limits, the access test and strict server-side
  validation, then applies. `make smoke` fetches the gallery through the ingress and
  compares its part count with the parts on disk, because "the API server accepted the
  objects" and "the page is served" are different claims. As of 2026-10-09 that comparison
  cannot pass; see lesson 8.
- **`make fit`** checks that the rover's printed parts do not occupy the same space. As of
  2026-10-09 it **fails with 3 problems**: the Pi tray, the battery tray and the camera mast
  overlap each other. The rover does not go together yet, and that list is the design's
  to-do list. A failing fit puts DRAFT on the booklet's cover rather than stopping it.

## What was wrong first

Most of the work here was finding out that the first answer was wrong. In order:

**1. The renderer's animation mode could not animate.** The Debian OpenSCAD (2021.01, the version the pod ran when I checked on 2026-10-09)
fails under a virtual display once asked for eight or more animation frames, and its
viewport variables are ignored outside animation mode. Every one of the 19 parts failed in
the container while all of them worked on the workstation, which runs a newer build. The fix
is dull: render **one process per frame** with an explicit camera, in parallel.

**2. You cannot judge a GIF by looking at its frames.** The first guard against a broken
render counted distinct frames in the GIF. Palette dithering makes that meaningless:
**one** input image became **four** distinct GIF frames, and a camera that never moved
scored *more* frame-to-frame difference (3.9) than a part that was spinning (2.5). A
threshold on top of that then failed genuine parts for being symmetric. A round pencil pot
turning on its axis looks exactly like a still picture of one. The guard that survived
works on the **raw PNG frames by exact hash**:

- a render is **blank** if frame 0 is byte-identical to a render of an empty scene from the
  same camera;
- a render is **still** if it has fewer than two distinct frames.

It has a unit test that feeds it a still sequence and a blank one and **requires it to
refuse both**. A guard that has only ever passed tells you nothing.

**3. "It clones fine", on a machine that was logged in.** The repository is private.
The workstation cloned it without complaint because the workstation had credentials. From a
clean container, the same clone failed. The fix is a **deploy key scoped to this one
repository**: generated by a make target, registered through the API, and then **asserted
read-only by reading it back**, rather than assumed from the flag that was passed. The
pod checks the host key against a **pinned** copy of GitHub's published keys, and the access
test proves two things: the key can read the repository, **and** a connection to a host
with an unknown key is refused. A pinning configuration that has never refused anything
looks exactly like no pinning at all.

**4. `No user exists for uid 1000`.** The image ran as a numeric non-root user with no
entry in `/etc/passwd`. HTTPS never cared. SSH refuses to start. The access test found it
before the pod did, which is the only reason that test exists.

**5. Two gates that could not fail.** The lint step and the manifest validation both ended
in `|| true`. They printed their findings and let the build continue, which is worse than
having no gate, because it looks like one. Both are real now, and the lint gate has since
caught a sourced script that declared no shell.

**6. A push that logged an error and worked.** The image push reported a timeout against
the registry, retried, and succeeded. Neither the error line nor the exit code settles
which of the two happened; the registry's own tag list and a manifest fetch did. This one
is from memory: I cannot point to a record of it, so it is the only lesson here you cannot
check.

**7. A poll loop that worked exactly once.** The gallery built its first render at
2026-10-09 04:59 UTC and has not managed a clone since: every fifteen-minute poll logs
`clone FAILED; still serving cab74a3`, with `getcwd() failed` among the errors. It is
serving a correct but frozen gallery. My reading of the script, not yet a fix, is that
the loop deletes its working directory while standing in it. The container test runs a
single pass, so it could not see a second one. The fix needs a test that runs two
iterations first.

*Re-read 2026-10-27: unchanged, and demonstrated twice. The pod is gone since 2026-11-10, so the bug is no longer running anywhere, but it was never fixed.* The pod was redeployed on about 20
October, rendered once at start (it now serves a newer revision), and has failed every poll since
with the same error. The bug is a property of the loop, not of that pod, and it is still unfixed.

**8. A gate broken by the file it protects.** Tracking the rover's meshes made the smoke
test's expected count wrong: it counts every `.stl` under `models`, which is 28 files here
(7 of them build output, plus one untracked third-party model), while the gallery serves
20 parts. A check that cannot pass is as useless as one that cannot fail. I have not run
`make smoke` to watch it say so; that is from reading the script and counting the files.

## The parts

Every part in the repository, rendered from the committed source. The list below was generated on
2026-10-27 from `aa1c78e`: 29 parts in 14 models. **Parts list regenerated 2026-10-27; newer work in the printing repository is not yet listed.** *Read 2026-12-13:* the
printing repository's main branch is still at 2026-10-27. Nine newer models sit on a side branch with no pull request to
main: a Technic-style frame and plate, a marker holder, a lamp mount for a bike and a lamp shield, a knife holder, a
laptop rack, a wheel yoke, and a holder that keeps the rover rig's gyro flat. The frame fits an open LEGO frame hole for
hole (2026-11-03; a fit gauge gave 5.1 mm axle bearings and 4.9 mm pin holes). The gyro holder is designed, not printed,
from drawings rather than calipers. Because the publish command runs from main, those models appear here only once the
branch is merged. A model that exists only on the workstation, such as a
third-party download, is never published; the generator now skips anything git does not track. The camera
tilt mount is modelled but not yet printed, and its horn and shaft dimensions are assumed. The drone frame and its
floats are **finished work, not roadmap**: a later decision narrowed the scope to ground
machines, because an aircraft is a different platform rather than another profile of the
same one.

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

### rover_deck — printable payload deck for theVideoRover

<figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/battery_tray.gif?v=8733ef3cdbd9" alt="battery_tray" width="300" height="225" loading="lazy"><figcaption><code>battery_tray</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/bumper.gif?v=7a1fd7a41017" alt="bumper" width="300" height="225" loading="lazy"><figcaption><code>bumper</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/camera_mast.gif?v=5d3ec58f6d0a" alt="camera_mast" width="300" height="225" loading="lazy"><figcaption><code>camera_mast</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/deck.gif?v=7d5ea27e5423" alt="deck" width="300" height="225" loading="lazy"><figcaption><code>deck</code></figcaption></figure><figure style="display:inline-block;margin:0 .6em 1em 0;text-align:center"><img src="assets/printing/rover_deck/pi_tray.gif?v=b2eafd097bc1" alt="pi_tray" width="300" height="225" loading="lazy"><figcaption><code>pi_tray</code></figcaption></figure>

### rover_dock — charge + alignment dock for theVideoRover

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
