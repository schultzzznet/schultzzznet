---
title: Embedded — a custom Linux image with a real supply chain
tldr_what: "The embedded side: a custom Yocto Linux image for a Raspberry Pi, updated over the air in signed A/B slots with RAUC, with a rollback proven on hardware, a reproducible remote build and a bill of materials."
tldr_why: "The best story is making a vulnerability scanner tell the truth: the obvious setup reports zero findings on an image with known vulnerabilities. The page also retracts two false claims and records a real automatic fall-back to the other slot after power cuts."
tldr_use: "A worked signed-OTA setup for a small board, the steps that turn a scanner's zero into a short list a person can act on, and the limits that remain without secure boot."
reread: 2026-12-13
body_read: 2026-11-26
summary:
  - "**What it is:** a custom Yocto Linux image for a Raspberry Pi, updated over the air in signed A/B slots (RAUC), with a rollback proven on hardware, built remotely and reproducibly, and producing a bill of materials. The tracker it fed was inside V1.0 and is gone since 2026-11-10; a new one is not built (2026-11-26)."
  - "**The best story:** making a scanner tell the truth. The obvious implementation reports zero findings on an image that demonstrably has known vulnerabilities; getting from zero, to about a hundred raw matches, to a short list a person can act on is the engineering."
  - "**Two claims were false on 27 October** (nightly upload refused since at least 24 September; no device reporting since 1 September). The fix was never shown to have run, and the tracker is now gone (2026-11-10), which supersedes the device-reporting claim as well: see [below](#two-claims-on-this-page-were-false-on-27-october)."
  - "**Since 2026-11-26:** the build host is partly managed by a playbook from the platform repository (its disk filled twice, a free-space alert is owed); the five released update bundles have a second, checksum-verified copy in the platform's object store (2026-12-02); a board split, a Pi 4 profile and a secure-boot specification sit on an unmerged branch. [Below](#update-2026-12-13)."
  - "**Still true, and used lately:** the A/B path carries an image for a small wheeled test rig, where power cuts during boot caused an unplanned, automatic fall-back to the other slot. Limits as before: no secure boot, and the bootloader and kernel are shared between slots. The board does not report to the new cluster: the owner retired the fleet heartbeats for now on 2026-11-22."
---

# The embedded side: Yocto, OTA, and making a scanner tell the truth

{% include tldr.html %}

{% include in-short.html %}

![Yocto](https://img.shields.io/badge/Yocto-6.0%20LTS%20(wrynose)%2C%20as%20built%202026--10-0A64A4?logo=yoctoproject&logoColor=white)
![RAUC](https://img.shields.io/badge/RAUC-signed%20A%2FB%20update-4B8BBE)
![rollback](https://img.shields.io/badge/live%20rollback-demonstrated%20on%20hardware-2EA44F)
![sbom](https://img.shields.io/badge/SBOM-CycloneDX%2C%20as%20built%202026--10-blueviolet)
![findings](https://img.shields.io/badge/CPE%20matching-0%20%E2%86%92%20100%20%E2%86%92%2046%20(first%20build%2C%20Jul%202026)-critical)
![Raspberry Pi](https://img.shields.io/badge/target-Pi%203%20B%2B-A22846?logo=raspberrypi&logoColor=white)

A custom Yocto layer that boots on a Raspberry Pi 3 B+, takes **signed A/B updates over the
air** with a live rollback proven on hardware, and produces a bill of materials for
vulnerability tracking. The tracker it was fed to ran inside V1.0 and was removed
with it on 2026-11-10. On 2026-11-22 the owner retired the bill-of-materials upload and the device heartbeats for now, so no
tracker is built on the new platform (2026-11-26). The board launched at $35, about a takeaway
dinner; the supply-chain discipline around it does not know that. Getting the last part to
work is where the interesting engineering is, because the obvious implementation produces a
beautiful dashboard that reports nothing.

**State of the rig, as of 2026-10-09 (see the box above for what has happened since):** release 2026.09.1 on Yocto 6.0 LTS (wrynose), running
slot A with both slots good, last over-the-air update 2026-09-01. The layer has
{{ site.data.stats.hardware.yocto_commits }} commits (from [the status page](status.md)); the
repository is private, so there is nothing to link. Most of the numbers below are from the
**first build, July 2026, on the previous LTS (scarthgap, 5.0)**, and each says so. I have not
re-measured them on the current line, and where a figure could not be re-measured I have left
it as a dated figure rather than refreshing it by guesswork.

---

## Two claims on this page were false on 27 October

*Added 2026-10-27, after an outside review of the estate and a re-check of both against the build
host and the fleet service. The sections they sit in are left as written, with a pointer.*

- **"A daily job keeps the bill of materials alive."** On the morning of the 27th this was false:
  the job ran every night, and its last step, uploading the result to the vulnerability tracker,
  failed because the tracker refused the credential (HTTP 401). That was true of every retained
  nightly log, 28 of 28 completed runs from 2026-09-24 to 2026-10-27, and the logs reach back no
  further. Nothing reads the job's exit code (it is a user-level scheduled task, with no service
  unit and no alert), and its preflight probed an unauthenticated endpoint, so a dead key passed it.
  **Fixed that evening:** a new key was minted with the existing credentials script and installed on
  the build host, and an upload run by hand was accepted (SBOM and VEX, both HTTP 200). The preflight
  now authenticates with the key and stops the build up front if the tracker rejects it, so this
  failure now costs seconds instead of a night. What is not proven is the scheduled path: the first
  nightly with the new key runs at 03:30 on the 28th, and still nothing reads its exit code.
- **"The device reports back."** The section describes an agent posting a heartbeat to the fleet
  service. A proof of that is described for 2026-07-14, and I cannot support the repeat claimed for
  2026-09-01 from the release's bill of materials, which lists no agent. As of 2026-10-27 no device had reported
  since 2026-09-01 and the fleet service's device list was empty; the fleet service was removed on 2026-11-10, so this claim is superseded rather than "still true". No image
  recipe installs the agent. It is a statement about a past proof, not a current capability.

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
- **The signing keys** that shipped devices trust live on the build host, with a copy on the house NAS. A restore of
  them has never been tried. **Open.**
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
  chain on an unmerged branch. Nothing has been built, flashed or booted.
- **"The embedded build in the cluster" is parked** until the apps are done.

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

### A daily job keeps the bill of materials alive

*(The upload step of this job failed every night from at least 2026-09-24 until it was fixed by hand on 2026-10-27, and the scheduled path was never shown to work. Since 2026-11-10 its target is gone, and on 2026-11-22 the owner retired the upload for now: see [above](#two-claims-on-this-page-were-false-on-27-october) and the open items.)*

Once a day the build host pulls the long-term-support layer branches, rebuilds, refreshes the
CVE database, regenerates the SBOM and VEX, and re-publishes. The layer pull matters: an LTS
branch receives backported security fixes continuously, so **a daily SBOM without it is a
false sense of security**. It faithfully reports vulnerabilities fixed upstream weeks ago, and
the noise trains you to ignore it.

That job exists because the build-time checker and the tracker do different jobs, and both
are kept. The **build-time checker** is more precise for this ecosystem (the build system's
own CPE knowledge and per-recipe patch state) but it is a snapshot of the CVE data present
when the image was built. The **tracker** re-evaluates the *stored* bill of materials against
fresh data with no rebuild, no re-upload and no device involvement, so an image shipped months
ago picks up a newly published CVE overnight. A fleet cannot be rebuilt every time the world
learns something; that is the whole argument for keeping an inventory rather than only a scan
result.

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

On the first build (2026-07-05, scarthgap, 83 components), adding CPEs took the finding count
from **zero** to about **100**. Same image, same scanner, same day. The only thing that
changed was whether the components could be identified. (An earlier version of this page also
gave a critical/high split for those 100. I can find no record of where it came from, so it
is gone.) Later snapshots, same method: the hardened July image was 118 components and 56
findings; the 2026.09.1 SBOM has 123 components. I did not read current finding counts for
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

It is also small. On the July 2026 scarthgap build the hardened image was **35 MB against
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

## Traps that only real hardware finds

All of which passed every check that was not a physical device.

**A newer bootloader silently disabled the entire A/B mechanism.** Following the upstream
layer's recommended branch pulled in a bootloader release that does not pass its boot
arguments through on this hardware. The device booted perfectly and the update tooling
reported both slots healthy. But the kernel command line no longer carried the active-slot
marker or the panic-reboot setting, so userspace could not tell which slot it was on and
**the automatic rollback was gone**: signed updates, verified bundles, working boots, and no
safety net. Only a serial console showed the truth. On the 5.0 line the bootloader is
therefore pinned, with the reason recorded. On the 6.0 line the stock, newer bootloader works,
proven on hardware by the same rollback test on 2026-08-30. So the fault was one specific
release, narrowed to the 2025.04 one, and the mechanism is still unknown.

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
6.0 line, the A/B rollback test passed while every real install failed. The bundles were
signed and the update tooling reported healthy, but its status command never reads the signing
keyring, so a keyring path that did not resolve (a relative-path fix landed 2026-09-01) broke
installation without showing up anywhere the test looked. Release 2026.09.0 was withdrawn;
2026.09.1, streamed from the artefact repository onto the inactive slot, is the first one
where an update was actually proven. Related, found in the same stretch: the bundle had been
signed with the upstream layer's public demo key, because a default in the layer
configuration beats a recipe's weak assignment. Same shape as the cache and the empty
scanner: configured, plausible, inert.

---

## The device reports back

*(V1.0. As of 2026-10-27 this section described a capability that was not deployed, and since 2026-11-10 the fleet service it reported to is gone: see [above](#two-claims-on-this-page-were-false-on-27-october). On 2026-11-22 the owner retired the device heartbeats for now; nothing is built on the new platform (2026-11-26).)*

A fielded device that cannot be seen is a device you are guessing about. Each one runs a small
agent (a couple of hundred lines, **standard library only, no dependencies**, which is itself
a supply-chain decision) posting a heartbeat to a service running on the cluster.

It reports the stable machine identity, the running image version and variant, **which boot
slot is active**, system-on-chip temperature, undervoltage flags, uptime, and memory and disk
utilisation. It degrades gracefully by design: if a tool it queries is missing, the field is
null and the heartbeat still arrives. An agent that crashes because it could not read one
optional value is worse than no agent, because it takes the device off the map for the wrong
reason.

The cluster side keeps the history in a replicated database and cross-references the artefact
repository to show which devices are behind the latest published release. Verified end to end
on 2026-07-14 (release 2026.07.1): an image carrying the agent was updated over the air onto
the inactive slot, and the device appeared in the dashboard reporting its new version and the
slot it had switched to. That proof was repeated with 2026.09.1 on 2026-09-01.

The dashboard's update button deliberately **shows the command rather than running it.** The
over-the-air path that is proven is the one the tooling drives; a second, self-service
trigger would be an unproven path that looks identical from the outside. Making it real is a
small change; it has not been made because it would need its own verification.

---

### The same path, on a different machine (October 2026)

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
  device.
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
