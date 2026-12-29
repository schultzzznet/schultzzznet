---
title: Embedded — a custom Linux image with a real supply chain
tldr_what: "The embedded side: a custom Yocto Linux image for a Raspberry Pi, updated over the air in signed A/B slots with RAUC, with a rollback proven on hardware, a reproducible remote build and a bill of materials."
tldr_why: "The best story is making a vulnerability scanner tell the truth: the obvious setup reports zero findings on an image with known vulnerabilities. The page also retracts two false claims and records a real automatic fall-back to the other slot after power cuts."
tldr_use: "A worked signed-OTA setup for a small board, the steps that turn a scanner's zero into a short list a person can act on, and the limits that remain without secure boot."
reread: 2026-12-21
body_read: 2026-11-26
summary:
  - "**What it is:** a custom Yocto Linux image for a Raspberry Pi, updated over the air in signed A/B slots (RAUC), with a rollback proven on hardware, built remotely and reproducibly, and producing a bill of materials. The tracker it fed was inside V1.0 and is gone since 2026-11-10; a new one is not built (2026-11-26)."
  - "**The best story:** making a scanner tell the truth. The obvious implementation reports zero findings on an image that demonstrably has known vulnerabilities; getting from zero, to about a hundred raw matches, to a short list a person can act on is the engineering."
  - "**Two claims were false on 27 October** (nightly upload refused since at least 24 September; no device reporting since 1 September). The fix was never shown to have run, and the tracker is now gone (2026-11-10), which supersedes the device-reporting claim as well: see [below](#two-claims-on-this-page-were-false-on-27-october)."
  - "**Since 2026-11-26:** the build host is partly managed by a playbook from the platform repository (its disk filled twice, a free-space alert is owed); the five released update bundles have a second, checksum-verified copy in the platform's object store (2026-12-02); a board split, a Pi 4 profile and a secure-boot specification sit on an unmerged branch. [Below](#update-2026-12-13)."
  - "**New on 2026-12-21:** [Yocto explained for a newcomer](#yocto-in-ten-minutes-for-a-newcomer), an update [step by step](#an-update-step-by-step), the [secure-boot chain](#secure-boot-designed-not-built) (designed, not built), the [i.MX 8M Nano work](#the-second-board-an-imx-8m-nano), the build [in numbers](#the-build-in-numbers) and the [robot platform](#the-robot-platform-on-top) on top."
  - "**Still true, and used lately:** the A/B path carries an image for a small wheeled test rig, where power cuts during boot caused an unplanned, automatic fall-back to the other slot. Limits as before: no secure boot, and the bootloader and kernel are shared between slots. The board does not report to the new cluster: the owner retired the fleet heartbeats for now on 2026-11-22."
---

# The embedded side: Yocto, OTA, and making a scanner tell the truth

{% include tldr.html %}

{% include in-short.html %}

![Yocto](https://img.shields.io/badge/Yocto-an%20LTS%20line%2C%20as%20built%202026--10-0A64A4?logo=yoctoproject&logoColor=white)
![RAUC](https://img.shields.io/badge/RAUC-signed%20A%2FB%20update-4B8BBE)
![rollback](https://img.shields.io/badge/live%20rollback-demonstrated%20on%20hardware-2EA44F)
![sbom](https://img.shields.io/badge/SBOM-CycloneDX%2C%20as%20built%202026--10-blueviolet)
![findings](https://img.shields.io/badge/CPE%20matching-0%20%E2%86%92%20100%20%E2%86%92%2046%20(first%20build%2C%20Jul%202026)-critical)
![Raspberry Pi](https://img.shields.io/badge/target-Raspberry%20Pi-A22846?logo=raspberrypi&logoColor=white)

A custom Yocto layer that boots on a Raspberry Pi 3 B+, takes **signed A/B updates over the
air** with a live rollback proven on hardware, and produces a bill of materials for
vulnerability tracking. The tracker it was fed to ran inside V1.0 and was removed
with it on 2026-11-10. On 2026-11-22 the owner retired the bill-of-materials upload and the device heartbeats for now, so no
tracker is built on the new platform (2026-11-26). The board launched at $35, about a takeaway
dinner; the supply-chain discipline around it does not know that. Getting the last part to
work is where the interesting engineering is, because the obvious implementation produces a
beautiful dashboard that reports nothing.

**State of the rig, as of 2026-10-09 (see the box above for what has happened since):** our September 2026 release, on a Yocto LTS line, running
slot A with both slots good, last over-the-air update 2026-09-01. The layer has
{{ site.data.stats.hardware.yocto_commits }} commits (from [the status page](status.md)); the
repository is private, so there is nothing to link. Most of the numbers below are from the
**first build, July 2026, on the LTS line before it**, and each says so. I have not
re-measured them on the current line, and where a figure could not be re-measured I have left
it as a dated figure rather than refreshing it by guesswork.

---

## Two claims on this page were false on 27 October

*Moved on 2026-12-14.* Both claims (a nightly upload refused since at least 2026-09-24, and no device reporting
since 2026-09-01) were about V1.0's tracker and fleet service, which are gone. The account is kept whole and dated on
[History](history.html#v10-embedded-delivery-the-tracker-the-nightly-upload-and-the-heartbeat).

---

## Open items after V1.0 was removed (2026-11-11)

*Added 2026-11-11. The image, signing, A/B and rollback content below does not depend on any
cluster and stands as written. The delivery side did, and it is gone.*

- **The vulnerability tracker is gone.** It ran inside V1.0, which was torn down on
  2026-11-10. The nightly upload targeted it, so the upload cannot succeed now. A tracker on the new
  platform is planned, not built.
- **The 2026-10-27 fix was never shown to have run.** Nothing recorded the 03:30 run on 2026-10-28,
  and I did not look for one afterwards. So "fixed" on this page means "an upload by hand was
  accepted", not "the scheduled path works". Not proven.
- **The preflight would now fail every night.** It stops the build up front if the tracker rejects the
  key, which was the point; with no tracker, that is every night. Whether the nightly build is still
  being stopped is **not measured yet**.
- **The fleet service and the dependency mirror are gone too**, with the same cluster. Both are
  planned on the new platform, neither is built.
- **What is unaffected:** the bill of materials and the VEX document are still produced by the build
  itself (not re-checked on 2026-11-11), and the A/B and rollback evidence is hardware evidence
  from 2026-08-30 to 2026-10.
- **Update, 2026-11-26.** On 2026-11-22 the owner decided, per piece, what the new platform takes over.
  The store for the signed update bundles is kept, as a versioned bucket in the platform's object store:
  planned, not built. The old store was inside V1.0, and whether a copy of its releases exists had not
  been checked yet, which was a data-loss question (answered below, 2026-12-02). The bill-of-materials upload and the
  device heartbeats are retired for now, so the tracker and the fleet service above are no longer
  planned; they come back when the fleet grows. The scheduled 03:30 run and the nightly preflight
  were not looked at again for this revision.

### Update, 2026-12-13

*Read from the platform repository's registers and records, and from the embedded repositories' branches, on
2026-12-13.*

- **The build host is partly managed from the platform repository since 2026-11-26.** A playbook sets its DNS, the
  shared-state cache server, a reboot gate, the nightly scan as a timer, removes V1.0 leftovers and turns off its remote
  shell through the VPN. Still by hand: the build folders, the build hash server and the layer checkouts.
- **Its disk filled twice:** on 2026-11-26 (76 MB free) and again by 2026-11-29 (0 bytes free). A free-space alert is
  owed, and nothing on the platform scrapes the host. **Open.**
- **The signing keys** that shipped devices trust have a second copy in the house. A restore of them has never been
  tried. **Open.**
- **The released update bundles have a second copy.** On 2026-12-02 the five released bundles (25 files, about 550 MB)
  were copied into a bucket in the platform's object store and checked by SHA-256 with a read-only key. That makes two
  copies, both in the house. **Not shown:** that their signatures still verify, an install on a device from either
  copy, an off-site copy, versioning on the bucket. Five newer bundles on the build host were never released and are in
  no backup.
- **The device row still points at V1.0.** The rigs and the Pi 3 B+ are declared by the embedded repository and were
  watched only by V1.0's fleet heartbeat, which is gone. The plan is to leave the fleet service retired and remove the
  heartbeat target from the image (decided, not built). The embedded repository's own status notes, last updated
  2026-08-30, still describe V1.0's services as live.
- **Work on an unmerged branch** (no pull request, nothing on the main branch): the layer split into a core part and a
  board part, board profiles, a secure-boot chain specification with an opt-in image check, and a Pi 4 default that was
  set back to the Pi 3 on 2026-11-25. A draft pull request would use the image as a VPN subnet router at a second site;
  nothing of it is built.
- **The second board** (an i.MX 8M Nano dev unit) has survey and backup scripts, a board brief and a written secure-boot
  chain, merged on 2026-12-15 ([below](#the-second-board-an-imx-8m-nano)). Nothing has been built, flashed or booted.
- **"The embedded build in the cluster" is parked** until the apps are done.

---

## Yocto in ten minutes, for a newcomer

Most of this page assumes you know what Yocto is. This section is for those who do not.

**Yocto is not a Linux distribution. It is a kit for building your own.** You describe what the
device should contain, and the kit builds every piece from source: the compiler, the kernel, the
libraries, the programs and the final disk image. The result is an image with exactly what you
asked for and nothing else, built the same way every time. For a device that must run for years
and be patched, that is the point: you know every package on it and where it came from.

The parts:

| Part | What it is | In one line |
|---|---|---|
| BitBake | The build engine | Reads recipes and runs their tasks in the right order, in parallel |
| Recipe (`.bb`) | How to build one piece | Where the source is, how to configure, compile and package it |
| Layer | A folder of recipes and settings | You stack layers: the base, a board's layer, your own on top |
| Machine | The board | Which CPU, which bootloader, which kernel settings |
| Distro | The policy | Which features are on, which init system, which hardening flags |
| Image recipe | What goes on the device | A list of packages plus feature bundles; that is all an image is |
| sstate | The shared build cache | Each task's output is kept under a hash of all its inputs |

**Why the cache is not cheating.** Every task's output is stored under a fingerprint of everything
that went into it: the source, the settings, the outputs of the tasks before it. If the fingerprint
matches, the stored output is what a rebuild would make, so it is reused. Change one setting and only
the tasks it reaches are built again. That is what makes a build of more than 5,000 tasks practical
on a small machine.

**Making your own distribution, in five steps:** pick the layers you need, write your own layer, pick
a machine, write an image recipe, then build and change one thing at a time.

**How ours is split.** A core layer holds what is the same on every board: the images, the update
bundles, the update configuration, the place for data that must survive an update. A board layer
holds what is not: the bootloader and kernel tweaks, the boot script, the kernel command line. A
third layer, for the i.MX 8M Nano, is a skeleton. The robot platform stacks one more layer on top
(a minimal image, then a robot base image, then a product image such as the
[mower](mower.html)'s). Five board profiles exist (three Pi generations, a generic 64-bit Arm board
and the i.MX 8M Nano), each saying whether it can do A/B boot, how far secure boot can go on it, and
whether it is proven on hardware. Only one is proven: the Pi 3 B+, with a rollback on hardware on
2026-08-30. (The split and the profiles are on an unmerged branch; see the update above.)

**What the move to a newer Yocto line taught us.** The old all-in-one download was retired; the new line comes
as three separate parts. The vulnerability check was replaced by a new one, and our own bill of
materials scripts needed no change. Two old habits became errors. The base image was a clean build
of 5,080 tasks. Earlier, on 2026-08-29, two releases sharing the same folders broke the nightly build
twice in one day: release paths were written out in about 13 places across 8 scripts. Now one setting
picks the release, and going back is a one-line change.

---

## The device lifecycle

```mermaid
flowchart LR
  R["recipes · git-pinned layers"] --> BLD["image build"]
  BLD --> IMG["rootfs + .manifest"]
  BLD --> CC["cve-check verdicts"]
  IMG --> BUNDLE["signed update bundle"]
  BUNDLE --> OTA["A/B update over the air"]
  OTA --> DEV["device"]
  DEV -.-> HB["heartbeat to a fleet service<br/>removed with V1.0, 2026-11-10"]
  IMG --> SBOM["CycloneDX SBOM"]
  CC --> SBOM
  CC --> VEX["VEX"]
  SBOM -.-> DT[("vulnerability tracker<br/>removed with V1.0, 2026-11-10")]
  VEX -.-> DT
```

Dotted arrows are paths that existed on V1.0 and have no target today (2026-11-26); both are retired for now.

Two partitions, one active. An update is written to the inactive slot, the bootloader
switches, and a failed boot falls back. That was demonstrated with a real update *and* a
real rollback on hardware — not asserted from configuration.

The rollback is not a script; it is arithmetic in the bootloader. The boot environment holds
a slot order and an attempts-remaining counter per slot. Each boot decrements the counter for
the slot it picked; a successful start-up resets it. A kernel panic reboots the machine
automatically after a fixed delay rather than hanging, so a broken image spends its attempts
quickly and the bootloader falls back on its own. **Nothing in userspace has to survive for
the recovery to work**, which is the only design that helps when what you broke is userspace.

### An update, step by step

1. **The card has five parts:** a shared boot partition, root filesystem A, root filesystem B, a
   data partition (which also holds the updater's state) and a home partition.
2. **The update is one signed bundle.** It carries a "compatible" name tied to the board, so a bundle
   built for one board refuses to install on another.
3. **The slot is written as a raw block.** No filesystem is made on the device. The first attempt
   copied files instead and failed at 99 percent, because the minimal image has no tool to make a
   filesystem.
4. **The bundle streams over the network** into the idle slot, read in ranges, so the device does
   not need room for a second copy.
5. **The updater flips the boot order.**
6. **The bootloader's script picks the first slot with tries left** (three), takes one off and tells
   the kernel which slot it is and to reboot ten seconds after a panic.
7. **A healthy start marks the slot good**, which resets its tries. Three failed starts and the
   bootloader falls back on its own.

Releases are named by date (year, month, patch), tagged in git with a provenance file, and the
device reports its release. Six were cut between July and September 2026, one of them withdrawn.
A compressed read-only slot is 35 MB against 164 MB for a plain one.

One trap worth knowing (2026-08-19): after marking a slot bad, marking the *other* slot good
leaves the bad one out of the boot order, and the device runs on one slot with no fallback.
Marking the other slot *active* is the command that keeps both.

Not built: updating the kernel over the air (it sits on the shared boot partition today) and
checking the running root filesystem block by block.

### Small things that kept the image honest

- **The bootloader stops only for a typed word** (2026-09-18). Before, any byte on the serial line
  stopped it, and the satellite receiver on that line chatted all the time, so boots hung at the
  bootloader prompt. The same change closes an easy way into the device for anyone at the serial
  port.
- **The root filesystem is read-only, and we checked who wrote to it** (2026-09-19). A board was
  compared with its image and four programs were found writing to the root. Their data moved to the
  data partition.
- **The build fails if the SSH configuration it carries drifts** (2026-10-07), after a board locked
  itself out. The image carries the public keys it trusts.
- **Each image names itself**, after two boards claimed the same name on the network. Its file names
  carry the board, the git revision and a mark if the tree had local changes. The stamp is kept out of
  the build cache's fingerprints: the first try caused 164 cache errors.
- **The release script refuses an image with a network password baked in.**
- **A software kit for app developers works** and an example app ran on the board (2026-09-16). The
  larger, extensible kit does not build yet.


---

## The build is reproducible, remote, and never copies files

An embedded image is only trustworthy if the thing that produced it is. Two rules shape the
pipeline.

**No source or build input is ever copied to the build host.** Source reaches it by pulling
from version control, fast-forward only. Artefacts leave it by being published to an artefact repository
over HTTP. No source file arrives by someone dragging it there, so "what produced this image" is
answerable from commits alone. (Two things are still placed by hand: a setup script copies
one service unit over, and the signing keys are put in place manually. Neither is a build
input, but neither is in version control either.)

**Every layer is pinned** to a branch or commit, and each release archives a provenance file
recording the exact layer commits and artefact hashes alongside the image, the bundle, the
SBOM and the VEX document. Cutting a release is one script: pull, read the version from a
single source of truth, build, **verify the produced bundle's signature and version before
going further**, publish the SBOM snapshot as an immutable project version, archive, upload,
tag. Producing a signature and checking one are different acts, and only the second is a
control. (The traps section has what happens when the check looks at the wrong thing.)

### Shared build cache

*V1.0: the artefact repository and dependency mirror described here ran in V1.0 and were removed on 2026-11-10; what serves the build host now is not measured (2026-11-26).* The downloaded **sources** were mirrored to the same artefact repository the cluster used;
they genuinely disappear upstream, so that copy is a reproducibility guarantee. The
intermediate **task outputs** are not copied anywhere: the build host serves its own cache
read-only, in place. They used to be mirrored too, until the copy filled the repository, and a
second copy of derived data buys only disk pressure.

It is proven, not assumed. On 2026-09-25 a build started from an **empty** local cache
restored **490 of 490** tasks from the served cache and compiled nothing, and the same build
pointed at a dead mirror got zero and failed, which is what makes the first number mean
anything. I have not re-run it since.

The non-obvious prerequisite is **a shared hash-equivalence server**. Without one, a mirrored
entry produced on one machine resolves to a different identity on another and the cache
silently never hits: present, populated, correct, and bypassed on every build. The same
*configured, plausible, inert* pattern as [the reliability audit](reliability.md), in a place
nobody thinks to look.

### A daily job kept the bill of materials alive (V1.0)

*Moved on 2026-12-14.* The nightly rebuild that uploaded the bill of materials to V1.0's tracker, and why both a
build-time checker and a tracker were kept, are on
[History](history.html#v10-embedded-delivery-the-tracker-the-nightly-upload-and-the-heartbeat). The upload was retired
on 2026-11-22.

---

## The part that does not work by default

An image build already knows exactly what it installed. The natural move is to feed that to a
vulnerability tracker and read the findings. Doing that yields **zero findings**, on an image
that demonstrably contains known vulnerabilities.

Nothing errors. The upload succeeds, the component count is right, the dashboard is green.
This is the most instructive failure in the whole estate, because *every* signal says
success:

> A vulnerability tracker matches components by **ecosystem package identifiers or CPEs**.
> An operating-system image's packages have neither by default. Their identifiers are
> `generic`-typed, which match **nothing**.
>
> **Zero findings and "nothing was evaluated" are indistinguishable on a dashboard.**

### Why not just use the build system's own SBOM output?

Yocto can emit SPDX, which looks like the answer. Two independent reasons say no. **It is a
graph, not a document**: my notes from the first build record 166+ linked files, one per
recipe, joined by external references (I have not recounted on the current line), and
converting the top-level document captures only the image itself as a single package. And
**the ingest endpoint takes CycloneDX only**; a well-formed SPDX document is rejected outright.
So the SBOM is generated from the image manifest, which already *is* the exact installed
package list, flat and reliable.

---

## Making the components matchable

The build system already knows the right CPE product for every recipe; it is what its own
build-time CVE checker matches on. That data is reused rather than guessed:

```text
cpe:2.3:a:*:<product>:<version>:*:*:*:*:*:*:*
```

Three deliberate decisions, each of which changes the results.

**Version comes from the checker's summary, not the package revision.** The clean upstream
version is what the CVE database matches; the packaging suffix is not.

**The vendor field is left as ANY (`*`), on purpose.** Vendor strings in the CVE database are
inconsistent: the C library and the shell are both published under a vendor that matches
neither of their names, and pinning vendor to the product name silently drops exactly those
packages. The trade-off is honest: an ANY-vendor CPE could match a different vendor's
similarly-named product, so the failure mode is a **false positive**, an extra item to
triage, never a false negative. That is the safe direction.

**Virtual package groups get no CPE at all**, because they are not software.

### The hard part: mapping a package back to its recipe

This step decides whether the exercise is worth anything. Runtime package names follow
Debian-style conventions; recipe names do not, and they frequently share **no text at all**:

| Installed package | Actual recipe |
|---|---|
| `libssl3` | `openssl` |
| `libc6` | `glibc` |
| `libcurl4` | `curl` |

No name heuristic bridges that. A longest-prefix fallback handles the easy cases (a
`busybox-`prefixed utility maps to `busybox`) and then misses **every `lib*` package**, which
are precisely the ones you most want covered. The build system keeps an authoritative reverse
map on disk, a per-package record naming its recipe. Reading that is the difference between
covering the base utilities and covering the cryptography, C library and HTTP stack.

### The result

On the first build (2026-07-05, 83 components), adding CPEs took the finding count
from **zero** to about **100**. Same image, same scanner, same day. The only thing that
changed was whether the components could be identified. (An earlier version of this page also
gave a critical/high split for those 100. I can find no record of where it came from, so it
is gone.) Later snapshots, same method: the hardened July image was 118 components and 56
findings; the September 2026 SBOM has 123 components. I did not read current finding counts for
this revision.

---

## Turning a flood of matches into a short list without discarding anything real

Raw matches are unusable: a build-time checker's verdicts and a CVE database's matches
disagree constantly, and most of the disagreement is legitimate. So the build's own verdicts
are exported as a **VEX** document alongside the SBOM:

| Verdict | Meaning | Becomes |
|---|---|---|
| **Patched** | a backported or upstream fix is present | suppressed, with the evidence |
| **Ignored, not applicable** (wrong CPE, disputed) | a human wrote a justification *in the recipe* | suppressed, carrying that justification |
| **Ignored, upstream will not fix** | a human recorded it, but the vulnerability is real | **kept in triage on purpose** |
| **Unpatched** | genuinely open | left to triage |

One guard sits on top: a CVE that is unpatched in *any* in-scope recipe is never suppressed,
whatever another recipe says about it.

The auditable property this buys: **any suppressed finding traces back to a git-pinned recipe
annotation written by a person, with their reason attached.** That is the question a reviewer
actually asks, *why is this one fine?*, and the answer is not "someone clicked a button".

Measured effect on the first build (2026-07-05): **100 raw matches became 46 left to
triage**, and 54 were dismissed by the build system's own evidence rather than by a human's
patience. The 46 split as 38 genuinely unpatched, 6 the upstream will not fix, and 2 too new
for the build-time database. That split is the better number than the bare 46: none of the
leftovers is noise. On V1.0 the cluster side applied the same discipline, and
[the DevSecOps page](devsecops.md) covers the supply chain it belongs to. The misuse to watch
for: a "not reachable" justification is true for a Java service whose TLS comes from the
runtime and false for a web server or a database, and copying it from one to the other
manufactures confidence rather than evidence.

---

## Hardening: a four-layer framework, one layer shipped

The image ships in two variants from the same pipeline. The design has four ways of making a
capability go away, in descending strength:

| Layer | Mechanism | Strength |
|---|---|---|
| **Build features** | a capability is never compiled into anything | strongest, the code does not exist |
| **Kernel configuration** | no driver, so the hardware is inert | strong, needs a kernel replacement to undo |
| **Device tree / firmware config** | the bus or peripheral is switched off below the OS | strong, and independent of the kernel |
| **Runtime policy** | module blacklists, device rules, allow-lists | weakest, policing rather than removing |

Only the first genuinely eliminates attack surface; the last is what most "hardening guides"
consist of, and it is a rule that something with enough privilege can simply not follow.

**What the hardened image does today is narrower than that table, and an earlier version of
this page blurred the difference** (retracted 2026-10-09). The compile-out knobs (no
Bluetooth or Wi-Fi, no USB mass storage, radios switched off in the device tree) exist in the
sample configuration as opt-in settings, and all of them are still commented out. What the
hardened variant actually does is drop the three debug-tweaks features the default keeps
(the empty root password is among them), mount a **read-only squashfs** root, build the
squashfs driver into the kernel, and reboot automatically after a panic. The read-only part
is real: not read-only by mount option, which is one remount away from being untrue, but a
filesystem format with no write path, so a reboot returns the root filesystem to pristine
by construction. State that must survive (the SSH host keys and the clock, for instance)
lives on a separate data partition.

It is also small. On the July 2026 build the hardened image was **35 MB against
164 MB** for the default; I have not recorded sizes for the current line. That is a security
property before it is a bandwidth one, since everything absent cannot be vulnerable, and it
matters because each A/B slot has a hard size ceiling. On the default image, fitting a
Python runtime required installing its components granularly rather than as one package: the
full runtime (224 MB) overflowed the 213 MB slot, and a curated subset (192 MB) fit.
Constraints like that are why the image contents get audited.

> The default variant is deliberately *not* hardened. It is a bench sandbox with a console and
> open access, and calling it anything else would be the dishonest option. The hardened
> variant was booted, updated and panic-rebooted on real hardware in July 2026 (first build).
> The current line has since been proven on the default image; the hardened build of it is
> wired and is the next proof, not a finished one.

---

## Secure boot: designed, not built

Today nothing checks the bootloader or the kernel. The update bundles are signed, and that is the
only link proven. The chain we designed, on paper:

| Stage | What checks it | State (2026-12-21) |
|---|---|---|
| 0. Boot ROM in the chip | Nothing; it is the root | given |
| 1 and 2. First loader and bootloader | Depends on the board (below) | designed |
| 3. Kernel, in a signed package | A 2048-bit RSA key built into the bootloader, marked required | an opt-in setting, never built |
| 4. Root filesystem, checked block by block | Its hash carried inside the signed kernel package | not started |
| 5. Update bundles | Signature checked before install | **proven on the Pi 3 B+**, and on the Pi 5 since 2026-12-29 |

### What each board can do

A chip can be told once, for good, whose software it may start. The fingerprint of our key is burned into **fuses**: bits that go
from 0 to 1 and never back. From then on the chip refuses everything else. A wrong fingerprint gives a dead
board, and a lost key means no new system on that board, ever.

| | Pi 3 | Pi 5 | i.MX 8M Nano |
|---|---|---|---|
| The chip can refuse unsigned software | no | yes, once burned | yes, once burned |
| Full rehearsal before burning | - | no, only the system part | **yes**: an open chip reports what it would refuse, and starts anyway |
| Our keys | - | one, no spare | up to four |
| Also needs the maker's signature | - | yes | no |
| Stops an old boot loader coming back | - | yes, a counter in fuses | not checked |
| A secret inside the chip | - | yes, but software with enough rights can read it | yes, made at the factory; only the chip's crypto unit can use it |

**So a standard board is limited by degree.** A Pi 5 can be locked for real. What it lacks is a safe for keys, a spare key and a full
rehearsal. On a board of one's own around an i.MX 8 those come with the chip, and one also decides which debug
contacts and start-up pins can be reached from outside. The price: memory timing, power, start-up code and every fault of the board
are one's own too.

**Decided on 2026-12-29: not now, but ready.** The facts and the steps are written down, nothing is switched on, and no fuse is
burned. The i.MX would go first, because there the whole rehearsal is free. It becomes worth it when a robot stands where strangers can
reach it. The facts are read from the makers' and the open-source projects' own documents
([Raspberry Pi](https://github.com/raspberrypi/usbboot/blob/master/secure-boot-recovery5/README.md),
[U-Boot for the i.MX 8M](https://github.com/u-boot/u-boot/blob/master/doc/imx/habv4/guides/mx8m_spl_secure_boot.txt),
[Linux](https://github.com/torvalds/linux/blob/master/Documentation/security/keys/trusted-encrypted.rst)), not tried on a board.

The rules written for it: every step needs a negative test (change one byte, expect the boot to
refuse; "a check that has never failed is not proven"); one key per trust decision; and no fuse is
burned without a written decision covering where the key's fingerprint is recorded, the backup, the
recovery path, and the answer to "what if the keys are lost". **No fuse is burned; nothing of this is
booted on any board.**

## The second board: an i.MX 8M Nano

A small industrial-class board as the second target, to prove the pipeline is not tied to one maker
of boards. The work so far, with four rules: back up first, prove without writing, nothing that cannot
be undone without a written decision, and no device data in git.

| Date | What |
|---|---|
| 2026-09-24 | Read-only survey scripts and a backup of the board's built-in storage, checked with a checksum on both ends |
| 2026-10-05 | A brief for extracting the board support, with a checker |
| 2026-11-07 | The secure-boot chain for this chip and a layer skeleton |
| 2026-12-15 | Merged to the board repository's main branch |

The plan has seven steps and writes nothing to the board's storage before step 5: first our kernel
through the existing bootloader, then our boot image loaded into memory over USB. What this chip adds for security is [in the table above](#what-each-board-can-do). **The survey has not
been run on the unit yet, so nothing is built, flashed or booted.** No board definition exists yet.

## The build, in numbers

| What | Number |
|---|---|
| Tasks in a build | about 3,524 for the first image (the older line); 5,080 for the base on the newer line; 5,411 for the A/B image; 5,282 for the bundle |
| Source mirror | 18 to 22 GB; pushing 19 GB again takes about 3.5 minutes |
| Build cache | 24.6 GB |
| Git sources | 38 clones, 6.1 GB, the kernel alone 5.6 GB; they could not be mirrored until a setting told the build to pack them |
| Saved by sharing caches | about 36 GB of duplicates (2026-08-30) |
| Restore drill | 25 release files restored into an empty store, every checksum matching (2026-09-25) |
| A full build | "a few hours" on a small Arm machine with 16 GB; the wall-clock time is not measured, so no figure is given |

Lessons in the numbers: the mirror was never actually written to from 2026-07-03 to 2026-08-12 and
nobody noticed; caches and mirrors together (42.6 GB) overflowed a 40.2 GB store; and the account that
writes to the cache is a supply-chain key, so it is scoped (checked: allowed in its folder, refused
outside it, refused for admin).

## The robot platform on top

How a change travels all the way to the wheels is on [The robot's software](robot-software.html).

The image carries the robots: the [mower](mower.html) and a small wheeled rover share one platform,
which a machine joins only if it follows three rules. The computer is not in the hard real-time loop,
the safe state is "stop", and its telemetry fits a shared shape.

- **One wire protocol, three languages.** Frames are packed so a zero never appears inside one, carry
  a checksum and a version byte, and use whole numbers only. The C, Python and Go versions are tested
  against the same recorded frames.
- **The microcontroller acts only when armed, fault-free and hearing a heartbeat** (500 ms timeout).
  A hard fault stops it on the same tick; a softer fault must last three ticks (about 60 ms) before it
  disarms.
- **One update patches both chips.** The image carries the microcontroller's firmware and writes it at
  every boot, so the two always match (proven 2026-10-07).
- **Power cuts are expected.** The boot partition is written straight through, the log survives a
  power cut, and the bootloader's settings are snapshotted (2026-10-26).
- **A trap:** a stock kernel builds about 1,860 module packages, and the minimal image installs 3.

A video rover (dispatch, drive, dock, charge) exists in simulation only; no hardware is built.

---

## Traps that only real hardware finds

All of which passed every check that was not a physical device.

**A newer bootloader silently disabled the entire A/B mechanism.** Following the upstream
layer's recommended branch pulled in a bootloader release that does not pass its boot
arguments through on this hardware. The device booted perfectly and the update tooling
reported both slots healthy. But the kernel command line no longer carried the active-slot
marker or the panic-reboot setting, so userspace could not tell which slot it was on and
**the automatic rollback was gone**: signed updates, verified bundles, working boots, and no
safety net. Only a serial console showed the truth. On the older Yocto line the bootloader is
therefore pinned, with the reason recorded. On the newer line the stock, newer bootloader works,
proven on hardware by the same rollback test on 2026-08-30. So the fault was one specific
release of the bootloader, and the mechanism is still unknown.

**The read-only variant panicked on first boot after an update**, twice, for two different
reasons. The boot partition is *shared* between both slots and is not part of an over-the-air
update, only the root filesystem is. So the kernel that mounts the new root is always the
*old* kernel, and it needed the new filesystem type built in rather than loadable. Then the
vendor layer was found to hard-code the root filesystem type into the boot command line,
overriding auto-detection; the fix is to let the bootloader supply the arguments. The lesson
is structural: **A/B updates couple the kernel and the root filesystem more tightly than the
diagram suggests, and a change that needs a new kernel needs a re-flash, not an update.**

**A power cut mid-build produced 238 zero-byte object files** carrying fresh timestamps.
Make-based builds decide what is stale by *timestamp*, not content, so every truncated file
looked newer than its source and was treated as already built. The build system's logs
recorded the interrupted tasks as having *succeeded*, because they had, right up until the
page cache never reached the disk. The shared cache was corrupted the same way. There is no
safe surgical repair: wipe and rebuild. (Sources restore from the mirror; the task-output
cache is served in place, so it shares the build host's fate.)

**A rollback proof is not an update proof (2026-08-30 to 2026-09-01).** After the move to the
newer line, the A/B rollback test passed while every real install failed. The bundles were
signed and the update tooling reported healthy, but its status command never reads the signing
keyring, so a keyring path that did not resolve (a relative-path fix landed 2026-09-01) broke
installation without showing up anywhere the test looked. That release was withdrawn;
the next one, streamed from the artefact repository onto the inactive slot, is the first one
where an update was actually proven. Related, found in the same stretch: the bundle had been
signed with the upstream layer's public demo key, because a default in the layer
configuration beats a recipe's weak assignment. Same shape as the cache and the empty
scanner: configured, plausible, inert.

---

## The device reported back (V1.0)

*Moved on 2026-12-14.* The heartbeat agent and the fleet dashboard were V1.0's; the owner retired the device
heartbeats on 2026-11-22. The account is on
[History](history.html#v10-embedded-delivery-the-tracker-the-nightly-upload-and-the-heartbeat).

---

## The same path, on a different machine (October 2026)

The build host, the layers and the signed A/B path now also carry an image for a small wheeled
test rig. That makes this page's claims checkable on a second device, and three things showed up
that the first device had not:

- **An unplanned rollback.** Power cuts during several boots used up one slot's three boot
  attempts; the bootloader marked it bad and the device came up, by itself, on the other slot.
  That is the automatic fall-back working, triggered by something nobody had planned to test. The
  cause was the power path, not the image, which is the lesson: check the power before suspecting
  the update.
- **The first build after a source change always fails, once.** It aborts near the end with a
  hash-mismatch message, and the script's own retry fails too; running the whole script a second
  time passes. It is documented in the script. The root cause is unknown, and nobody should spend an
  afternoon rediscovering that.
- **Each freshly installed slot has its own identity.** Every slot generates new SSH host keys on
  its first boot, so an update looks exactly like a changed host key; and the device has no
  battery-backed clock, so an install attempted right after boot fails with "certificate is not yet
  valid" until time sync. A bundle also replaces only the root filesystem, so a boot-configuration
  change (enabling a bus, a console setting) needs a hand edit that no update carries.

---

## Honest limits

- **A scanner match is a hypothesis, not a vulnerability.** Everything above turns a flood of
  hypotheses into a list a human can act on. None of it proves reachability.
- **ANY-vendor CPEs over-match by design.** Extra triage is the accepted cost of not missing
  packages whose published vendor differs from their name.
- **There is no secure boot and no hardware root of trust.** The target board cannot do it;
  it needs a later generation with fused keys. The update *bundles* are signed and verified
  before installation, but nothing verifies the bootloader itself, so an attacker with
  physical access to the storage card wins. Signed updates protect the delivery path, not the
  device. The chain for a later board is [designed, not built](#secure-boot-designed-not-built).
- **The bootloader and kernel are shared between slots**, so anything that needs a new kernel
  needs a physical re-flash. The A/B guarantee covers the root filesystem only.
- **The CVE database's own completeness is assumed.** Nothing here validates it.
- **A bill of materials does not cover configuration.** Network exposure, SSH posture, binary
  hardening flags and kernel self-protection settings are checked by separate scanners and
  aggregated with the CVE findings. The baseline-audit and TLS scanners are **skipped on this
  minimal image** (it has no shell for the first to run in), and that is logged rather than
  hidden, so host configuration against a recognised baseline is *not* covered. The last
  aggregate, the live device on 2026-07-11 (with the binary checks run against the build tree), was 385
  findings across tools. The scheduled
  run of that stage is opt-in and not yet proven in the nightly.

---

## Read next

- **[The robot: it draws, it mows](mower.html)**: the product image on top of this one, with the bench rig's results and the mower's teardown.
- **[Applications of the platform](applications.html)**: where this image sits among the workloads the platform is meant to carry, with what the platform still lacks for it.
- **[DevSecOps, end to end](devsecops.md)**: the same supply chain pointed at a cluster.
- **[How the platform builds and ships things](platform.md)**: the delivery chain this page shares (V1.0, retired 2026-11-10; read it with that label).
- **[High availability, audited](reliability.md)**: the *configured, plausible, inert* class.
- **[Legal, licensing, and the regulatory posture](compliance.md)**: where connected devices sit against a real regulation.

---

<sub>Written for publication. No hostnames, addresses or credential locations appear here,
and a guard fails the build if they ever do.</sub>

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
