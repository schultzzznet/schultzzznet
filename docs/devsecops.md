---
title: DevSecOps — the whole chain, and what it actually proves
tldr_what: "The security chain from commit to running pod, control by control, with what each control actually proves rather than what it is marketed to prove. The security layer of the product production platform."
tldr_why: "Seven controls on the first version were configured, green and doing nothing, found by checking, not by alerts. The new chain scans, signs and attests six images, refuses unsigned ones at admission and rescans what runs, and each step says how far it is proven."
tldr_use: "The measurement traps as a checklist for your own controls, a supply chain from secret scan to runtime rescan with each link's state, and an honest list of what admission, default-deny and signing do and do not cover."
reread: 2026-12-14
body_read: 2026-12-14
summary:
  - "**What it is:** the chain from commit to running pod, and for each control what it actually *proves*. Rewritten for the new platform (built 2026-11-10); V1.0's material moved to [History](history.html#v10-security-the-old-chain) on 2026-12-13."
  - "**The supply chain, read 2026-12-13:** a secret scan of all history on every pull request; an SBOM and a vulnerability gate before every image push (a fixed High or Critical, or any known-exploited finding, fails it); six images signed with SBOM and provenance attestations; admission refuses an unsigned image of ours (proven live 2026-11-20); the cluster checks the delivery artifact's signature (since 2026-12-13)."
  - "**After it runs:** a daily rescan of our pinned images (red on 2026-12-06, green on 2026-12-07 after a fix) and an in-cluster scan of every running image (daily since 2026-12-15, weekly before) that alerts a chat channel. Vulnerabilities are listed in a triage file with expiring loans and, for customers, as numbered notices on the [Customers' corner](customers.html)."
  - "**Not proven or not built:** vendor signatures are checked in report-only mode; no host or kernel scan; no vulnerability tracker (by choice) and no SBOM store yet (planned); the default-deny gap at pod start (2026-11-10) not re-run."
---

{% include tldr.html %}

{% include in-short.html %}

![gates](https://img.shields.io/badge/pre--commit%20hook%20ids%20%282026--11--11%29-62-24A1C1?logo=github&logoColor=white)
![self-tests](https://img.shields.io/badge/check%20scripts%20with%20a%20self--test%20%282026--11--11%29-30-2E2E5F)
![admission](https://img.shields.io/badge/admission%20policies%20%282026--12--13%29-3%20Deny%2C%203%20Audit-326CE5?logo=kubernetes&logoColor=white)
![signed](https://img.shields.io/badge/images%20signed%20%2B%20attested%20%282026--12--13%29-6-2EA44F)
![netpol](https://img.shields.io/badge/default--deny%20probe%20%282026--11--10%29-FAIL%3A%201%20to%203%20s%20gap-critical)
![encryption](https://img.shields.io/badge/encryption%20at%20rest-configured%2C%20not%20read%20back-orange)

Security controls are easy to install and hard to keep honest. This page walks the whole
chain, commit to running pod, and at each stage says what the control *actually proves*
rather than what it is marketed to prove.

**What changed, and how to read this page.** On 2026-11-10 the platform this page used to
describe was torn down, and a new cluster was brought up that night and on 2026-11-11 (three
control-plane servers and three laptop agents). Sections 1 to 5 and 7 describe the new
platform. Every claim there carries a date and one of four words: **proven** (seen working on a live run, with a date), **built** (in place, not yet seen working),
**planned**, or **open** (defined once on [how we work](how-we-work.html)). Each part below says when it was read. Figures that are not measured yet say so; none is carried over from
V1.0. V1.0's gates, scanning, exposure and host material moved to
[History](history.html#v10-security-the-old-chain) on 2026-12-13, in full and dated. Section 6, the measurement traps, is kept in place
because its lessons did not depend on the platform.

> **Monitoring runs; nothing pages a person.** Alerts reach a chat channel since 2026-11-16, an outside dead-man's
> switch watches the alert heartbeat, and nothing pages, waits for an acknowledgement or escalates (read 2026-12-14).
> How monitoring came up: [the delivery chain](platform.html). Anything with nothing to count says "not measured yet".

---

## The supply chain end to end, read 2026-12-13

*Added 2026-12-13, read from the private repository's main branch and its records that day; the delivery artifact's
row updated 2026-12-14.* One picture and one table
for the whole chain, from a commit to a vulnerability listing. The sections after it go deeper; where an older section
and this one disagree, this one is newer.

```mermaid
flowchart LR
  SRC["Source<br/>secret scan of all history,<br/>lint, IaC scan<br/>(live)"]
  DEP["Dependencies<br/>Renovate: patches merge<br/>on green, rest on a tick<br/>(live)"]
  SCAN{"Scan before push<br/>SBOM + vulnerability gate<br/>(live)"}
  SIGN["Sign by digest<br/>+ SBOM and provenance<br/>attestations (live)"]
  REG[("Registry<br/>one source<br/>of our images<br/>(live)")]
  ADM{"Admission<br/>signature: Deny (live)<br/>vendor signatures:<br/>report only"}
  RUN["Running pods"]
  RES["Rescans<br/>daily: our pinned images<br/>and every running image<br/>(live)"]
  LIST["Listings and alerts<br/>triage file, chat alert,<br/>Customers' corner<br/>(live)"]
  ART["Delivery artifact<br/>manifests signed by digest<br/>(live since 2026-12-08)"]
  FLUX{"Flux on the home site<br/>checks the artifact's<br/>signature before apply<br/>(live since 2026-12-13)"}
  SRC --> SCAN
  DEP --> SCAN
  SCAN -->|pass| SIGN --> REG --> ADM --> RUN
  SRC -->|merge to main| ART --> FLUX --> ADM
  RUN --> RES --> LIST
```

| Link | What runs | State, 2026-12-13 |
|---|---|---|
| **Source: secrets** | A secret scanner reads the whole git history on every pull request; it is a required part of the checks job. A guard refuses plaintext in an encrypted-secrets folder | **live**. The scanner is kept until 2027-03-31 although its makers call it feature-complete; a planted-secret test of the history scan and a clean scan of its own image are the conditions, **decided, not built**. A second scanner beside it, that cannot fail the job, is **decided, not built** |
| **Source: code and config** | Workflow, shell and Dockerfile linters, each from an image pinned by digest and each with a self-test that shows it can fail; an infrastructure-as-code scan of workflows and manifests on every pull request | **live**. A finding is accepted only by a triage entry that expires |
| **Dependencies** | Renovate keeps digests and versions moving: a 3-day cooldown (14 days for a major), patches and digests merge themselves once green, everything else waits for the owner's tick on its dashboard, and security tools wait 14 days | **live**; the first update merged by Renovate itself on 2026-12-08. Rebuilt images merge themselves since 2026-12-28 ([why not before](lessons.html#20-a-rule-that-was-on-and-never-acted)). The dashboard lists unresolved known vulnerabilities |
| **Scan before push** | Every publish builds the exact image it will push, makes an SBOM (Syft) and matches it (Grype). It fails on a fixed High or Critical finding not accepted in the triage file, and on a fixed finding of any severity that is on the public list of vulnerabilities known to be exploited | **live**. Its self-tests plant an old base image and an old logging library with a famous flaw, and both must be refused. A scan of vendor image bumps in pull requests is **planned** |
| **Build** | Images of ours are built and pushed only on main, on hosted runners. Pull-request CI runs at home, one throwaway VM per job, and pushes nothing. A check enforces the routing | **live** |
| **SBOM** | A CycloneDX SBOM for each of six images of ours; a check shows its packages sit in the pushed image's layers | **live**; kept 14 days as a run artifact. No SBOM store and no nightly re-match of stored SBOMs: **planned**. A vulnerability tracker was tried for V2.0 and dropped |
| **Sign** | Signed by digest with a CI key that only main can reach; no entry in a public transparency log, because the repository is private. Each image also gets an SLSA provenance and an SBOM attestation, and a verify step checks both and must refuse a control key | **live** for the six images. The signing model for app repositories of their own is **open**. Post-quantum readiness of the keys is **planned** ([SN-002](customers.html)) |
| **Delivery artifact** | The bundle of manifests the cluster pulls is signed by digest with the CI key before its tag moves | signed **since 2026-12-08**; **checked by Flux on the home site since 2026-12-13**, before anything is applied (the source reported verified that day). Whoever can merge to main still decides what is signed |
| **Admission** | Our app images must carry the CI signature (Deny, fail closed); vendor images must be on a pinned list (Deny); a baseline pod policy (Deny since 2026-11-21) | **live**. Signed admitted and unsigned refused, proven on the real site 2026-11-20 over 72 rounds. An image signed with *another* key refused is proven only on a throwaway cluster and in CI. Attestations are not checked at admission, because the registry has no referrers API; they are checked in CI and in the daily rescan |
| **Admission, report only** | Vendor signatures (a keyless check for four vendor components), a registry list and required limits | **built, report only**. Vendor signatures move to Deny after a green gate at home and a week with no fail and no error; no record of that week. Many vendors do not sign, and stay digest-only |
| **Rescan, daily** | For every image of ours the home site pins: check the signature, provenance and SBOM attestation, then rescan with that day's database | **live**: red on 2026-12-06 (TLS library Highs in two internal tools), green on 2026-12-07 after the fix. It does not scan vendor images, and its red reaches a person only by e-mail, because the workflow holds no chat secret by choice |
| **Rescan, daily, in the cluster** | Every morning (Sundays only until 2026-12-15) a job lists every running pod's images and scans them, with a canary image that must be found and a minimum list length. It fails on a blind scanner, an untriaged fixed High or Critical in an image of ours, or a known-exploited finding in any image; other vendor findings go into a digest ranked by exploit likelihood (EPSS), which never fails the run | **live** since 2026-11-28; its first findings were fixed. A failed run alerts the chat channel. A record of a first live run is not written yet |
| **Hosts and runtime** | Host and kernel scanning, OS patching and reboots, a CIS benchmark run, runtime threat detection | **not built.** The benchmark tool is built and has never run; runtime detection is held until the first public path |
| **Listings** | Accepted findings in a triage file in git (each loan: id, image, reason, an expiry of at most 90 days; a check fails on an expired one; three on 2026-12-13); one record line per weekly scan kept in the log store; step summaries of each publish and rescan; Renovate's dashboard | **live**. No portal page lists vulnerabilities and no tracker exists in V2.0, by choice |
| **Listings for customers** | Numbered security notices and known issues, each with a locked public issue | **live** since 2026-12-07 on the [Customers' corner](customers.html). A portal for following items without a GitHub account is **planned** |

**What the chain does not prove.** That a signature from another key is refused on the real site; that a wrongly
signed delivery artifact is refused there (only the good case was seen); that vendor bytes are the vendor's (report-only); anything about the hosts' own packages.
A zero from the scanner means "nothing it could match", not "nothing there" (section 6).

---

## 1. The gates before a commit becomes an image

Status of this section: the gates exist and ran on 2026-11-10 and 2026-11-11. What each one
proves is stated per row; "proven" means seen to fail on purpose.

| Gate | Where it runs | Catches | Status |
|---|---|---|---|
| **Pre-commit** (62 hook ids, 2026-11-11) | on the author's machine | a secret in the working tree, and a **secret scan over the whole history**, plus the check scripts below | built; each hook's self-test is proven below |
| **Check scripts** (30 scripts in the scripts folder define a `--self-test`, 2026-11-11; 20 of them are named `check-*`, the rest are build, lint and gate helpers) | pre-commit and the pull-request workflow | each one a rule of the repository (an objective is cited, a pin has a marker, a manifest has the right shape) | proven: each self-test plants the failure and must see it caught |
| **The kind gate** | pull request | the warn and location app gates on a throwaway local cluster (the location app's since 2026-12-10, holding its merges): the site applied there, then the checks against it | built, passed once: green on 2026-11-10 after two red attempts, each a flake of the gate itself and fixed since; not shown to pass every time |
| **The aggregate ci-gate** | pull request | one check that is green only when the others are | **required on main since 2026-12-10**, beside the main check and the objectives line (three required checks). Strict up-to-date is off since 2026-12-09 |
| **The objectives line** | pull request, by a workflow that runs from the base commit | a pull request that does not say which objectives it touches | proven: the workflow reads the base commit, so a pull request cannot change the script that judges it |
| **Contract fuzzing against the OpenAPI** | against the reference app | responses that break the published schema | proven: when the fuzz was added (around 2026-11-07 and 11-08) it found eight faults, since fixed. A ninth, a repeated `radius` parameter accepted, was still open on 2026-11-11 |

**A test counts only once it has been seen to fail on purpose.** That is the rule behind the
self-tests. The controller that provisions the home CI runners goes further: its self-test is
gated by 221 mutants, each a small deliberate breakage of the controller, and the gate passes
only if every mutant makes the self-test fail (as stated in the runner runbook of 2026-11-09; not recounted since).

**The aggregate gate became required on 2026-12-10.** It exists so that one place says "everything that ran, passed".
It was kept out until then because a cancelled run could leave a stale red result that held a merge (the proof of
2026-11-10 is on [How we work](how-we-work.html#proof-b-the-cancelled-required-check)). How the line around it is being
made faster without loosening a rule is [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk).

**What is not in the new set.** The static code analysis of the old pipeline, the web-app
baseline scan, the exposure contract and the rate-limit contract are not part of it. The last
two asserted properties of a public edge, and the new platform has no public entrance on
2026-11-11 (one LAN-only ingress for the reference app), so there is nothing for them to assert
([V1.0's version](history.html#v10-security-the-old-chain)). On 2026-12-13 there is still no public name: an edge
in front of the ingress is configured from git since 2026-11-25 and publishes nothing, and a referee machine off the
private network runs the public attack cases against it every night. *Update 2026-12-13:* the SBOM and vulnerability
gate runs before every image push on main, and on pull requests for Warn and the pipe view (the table above). The
location app's pull requests are not scanned yet; its scan runs at publish. A scan of vendor image bumps in pull
requests is still **planned**.

None of these gates check who, or what, authored the commit. **A change proposed by
[the cloud model used as a development peer](index.md) walks through the identical gates**,
and the owner, the one human login that merges, is accountable for what it produced. Required
approvals are 0 (2026-12-13); four risk tiers, with the owner's go on the higher two, are decided and not built
([How we work](how-we-work.html#11-fast-and-safe-delivery-on-trunk)), and a reviewer agent with its own identity is
still owed. AI-assisted is not a bypass lane.

---

## 2. Build, sign, and the step most people skip

```mermaid
flowchart LR
  S["source"] --> B["build image<br/>version + git-SHA tag"]
  B --> P["provenance statement"]
  B --> G["sign with the CI key"]
  P --> G
  G --> V["VERIFY the signature"]
  V --> R[("registry")]
  R --> A["admission<br/>checks the signature again"]
  A --> K["pod starts"]
```

Two decisions carry most of the weight.

**Provenance and SBOM: attested, checked in CI, not at admission.** Each signed image also
carries an SLSA provenance and a CycloneDX SBOM attestation (six images on 2026-12-13: the warning app, the location
app, the pipe view, the image scanner, the map tile server and the Flutter CI image). CI and the daily rescan check
them; admission does not, because the registry offers no referrers API.

**The signature is verified, not merely produced.** Signing without a verification step is
ceremony. The pipeline verifies right after signing, and the cluster verifies again when the
pod is created (§3). The verify step is the control; the signing step is its input.

**The signing key is reachable only from the main branch.** First-party images are signed with a
CI key stored as a secret of a GitHub environment that only the main branch may use, so a
pull request, including one from a stranger, cannot reach a signing key. The key was rotated on
2026-11-08. The key's custody is an open item (2026-11-11). Status:
**built; the rotation is recorded, and the main-only restriction is configuration I have read
rather than attacked.** "How many running first-party images verify" is **not measured yet**
(2026-11-11); the live engine has verified the reference app's running image (§3).

**Tags carry the version and the commit, never a floating `latest`.** A floating tag lets a
rollout pull a cached older layer and report success, so "what is running" stops being
answerable at the moment you need the answer. Upstream (vendor) images are pinned by digest
from a closed list instead (§3).

---

## 3. Admission: the cluster refuses what the pipeline did not build

Status: **proven** on 2026-11-11 (live and Ready when read), when there were two policies,
both in Deny mode. On 2026-12-13 (read in git) there are six. Three are in Deny mode with
failure policy Fail, so if the engine cannot decide, the pod is refused rather than let
through. Three more only report: resource limits, allowed registries, and vendor signatures (a keyless check of
the signatures of four vendor components, merged in report-only mode; it moves to Deny after a green gate at home and a
week with no fail and no error).
The engine was upgraded live on 2026-11-20, and runs three replicas since 2026-11-25.

| Policy | Refuses | Status |
|---|---|---|
| **Image signature** | a pod whose first-party image is not signed by the CI key | proven on a throwaway local cluster on 2026-11-07 for three cases: signed passes, signed by another key is refused, unsigned is refused. On the real site on 2026-11-20, before, during and after the live upgrade: the signed image admitted, an unsigned one refused |
| **Closed vendor list** | a vendor image that is not on the list, or is listed but not pinned by digest | one off-list image was refused on the real site on 2026-11-10 (a line in the history of the day). Recorded on the real site on 2026-11-20 and 2026-11-25: a listed image by tag only refused, an unlisted image refused |
| **Baseline pod policy** | a privileged pod, host namespaces or host paths, added capabilities and the like | Deny on the real site since 2026-11-21; a probe saw the four planted pods refused and the two good ones admitted |

How a namespace comes under the rules: **namespaces opt in by label**, which the tenant
template sets. The admission engine's own namespace and the operators' namespaces never opt in,
because a policy that refuses its own engine's pods can lock the cluster out of repairing
itself.

What I have not yet recorded (2026-11-26): the refusal of an image signed by *another key*
on the real site. It is written as a procedure and has not been run and written down
(**open**). The local-cluster proof is not the same claim as a proof on the site that
matters. The refusal of a listed image that is not pinned, open on 2026-11-11, was seen on the
real site on 2026-11-20.

---

## 4. Network policy, Pod Security and quota

**Network policy** (read 2026-11-11): 27 policies. Each of the four tenant namespaces has a
default-deny policy plus the allows it needs. The engine is the network controller built into
K3s.

> **The default-deny probe failed on 2026-11-10.** The probe starts a pod and tries to reach
> what should be denied. For a window of one to three seconds at pod start the traffic got
> through, before the policy took effect. Status: **FAIL, open**, and not re-run (2026-11-26). Two further things are not
> tested at all: ingress from outside the namespace, and limits on DNS egress.

**Pod Security** (read 2026-11-11): a restricted level is set on 6 of the 13 namespaces. Four tenant
namespaces *enforce* restricted. One namespace enforces baseline and audits restricted. The
reconciler's namespace only warns. The rest, which hold the engines and operators, carry no
label. Status: **proven** (2026-11-11) as a count, **open** as a boundary: I counted labels; I did not try to
start a privileged pod in each. Since 2026-11-21 the admission engine also refuses a pod that
breaks the baseline pod policy in the namespaces it covers (§3).

**Quota** (read 2026-11-11): 5 quota objects. A quota refused the database replicas, first on CPU limits and then on memory requests, because the namespace's totals were set for the application alone. The first
fix was a hand patch, and it did not hold: Flux reverted every hand patch within minutes, as it should. Only a change
in git held. That is the intended behaviour, learned the slow way.

---

## 5. Secrets and the supply chain, honestly

**Secrets in git** (status: **built and in use**, 2026-11-11). Secrets are encrypted with SOPS
and age before they are committed. They are applied in per-namespace units, because a single
unit deadlocked on first apply: the decryption key had to arrive before anything that needed
it. Values enter by files, never typed on a command line and never passed as an argument, so
they stay out of shell history and process lists.

- **Recovery of the encrypted values from the recovery key has not been tested. Open (2026-11-26).**
  A copy of the recovery key went into a password manager on 2026-11-26; a decrypt with the
  workstation off is still owed.
- **Rotation of the old values is open.** The values from V1.0 remain in the
  previous repository's history until rotated.
- **Encryption at rest** is configured in the API server's configuration. It has not been
  read back from the live API server (no record of a read-back on 2026-11-26), so the status is **built**.

**Supply chain, what the digest does and does not prove.** Vendor images are admitted by digest
from a closed list. The digest was read from the registry on a pull request and reviewed. So the
cluster trusts *the digest as pinned on a reviewed pull request*. It does **not** prove the bytes
came untampered from the vendor. *Update 2026-12-13:* for four vendor components that sign, a keyless signature check
runs in report-only mode (**built**, not enforcing); most vendors do not sign, and for them the gap stays **open**.
The Flux artifact that carries the manifests to the cluster is **signed since 2026-12-08**, and Flux on the home site
checks that signature before applying it since 2026-12-13 (**live**).

**Dependency updates** (read 2026-12-13): **live.** Renovate waits 3 days after a release, and 14 days for a major.
Patches and digests merge themselves once every check is green (the owner's choice of 2026-11-27); everything else
waits for the owner's tick on its dashboard, which also lists unresolved known vulnerabilities. Security tools and the
admission and signing engines wait 14 days and always need the owner, as do risky areas (workflows, check scripts,
hooks, the contract). Kubernetes moves one minor at a time. The first self-merge was on 2026-12-08, an app patch; the first of a digest on 2026-12-28. The
full description is on [the delivery chain](platform.html#dependency-updates).
*Update 2026-12-15:* Renovate works every night instead of on Mondays, and minor updates of the apps' Java libraries and patches of the dashboard, log and trace services now merge themselves too ([how an update gets in](update.html)).

**Where CI runs** (2026-11-26). Every pull-request job runs at home since 2026-11-12, on one
throwaway virtual machine per job, with no secret in that machine. Jobs that hold a key, such as
publishing an image from the main branch, run on GitHub-hosted runners (workflows read
2026-11-26). The included hosted minutes and a $20 spending limit have run out.

---

## 6. Measurement traps found by checking

Each of these produced *confident, wrong* numbers. They were found on V1.0,
on a vulnerability tracker that **no longer runs** (it went with V1.0 on
2026-11-10). The lessons did not depend on the tracker, so they stay. The dated figures are
receipts from the time; I cannot re-measure them.

**Most of every SBOM was unmatchable filler.** The generator's file cataloger emitted a
component per file: bare paths, no package identifier. A vulnerability tracker matches on
package identifiers, so those rows could never produce a finding. In the worst case, one
application, **7,110 components were 6,847 noise**; turning the cataloger off left about 260,
with the matchable set byte-identical. The repo's own comment gives the general range as
85 to 96 percent of an SBOM. On a minimal base image: 92 components to 15, the same 14
packages. (I once wrote 264 for the remainder; 7,110 minus 6,847 is 263.)

**A rejected upload still created the project.** The generator's default output format had
moved to a specification version the tracker rejects. The upload returned an error, *and the
project was created anyway, with its tags applied*. "Does the project exist?" would have said
yes forever while nothing was ingested. The format is now pinned, with a comment saying why.

**The inventory API caps result rows regardless of the requested page size.** "No test-scope
dependencies are present" was concluded from the first 100 of 7,110 components. It happened
to survive the full set, but the evidence had not earned it. The honest total is in a
response header.

**A 403 with an empty body is indistinguishable from zero violations.** The credential that
uploads SBOMs had never been granted permission to read policy violations back, so every
"did this fail the policy?" query returned an empty, unauthorized response that looked
exactly like a clean pass. The fix was a permission grant, not a policy change; until then a
policy that fired correctly was invisible to the one system meant to act on it.

**Licence data was generated correctly, then deleted immediately before upload.** One filter
clause stripped every licence from the SBOM on its way to the tracker. It arrived with the
nightly scan on 2026-05-24 and was removed on 2026-08-13, 81 days. Its
justification was written down and *true when written*: an older tracker rejected the
licence formats, and licences were not needed for vulnerability matching. Both halves
expired when the tracker was upgraded and a copyleft policy began to need exactly that field.

Found by testing the assumption rather than reading the comment: upload the unfiltered
document and see. It returned success, ingested **243 licences** (at the time, 2026-08-13),
and the copyleft policy fired for the first time. Four applications went from zero licences
to a full set. Two theories were tested and **disproved**
on the way, which is the part worth keeping: a merge step was suspected of stripping the
licences (it keeps both copies), and the tracker of preferring the licence-free duplicate (it
keeps the licence). Guessing would have produced a plausible fix for the wrong cause.

> **Defensive code written against an external tool's behaviour has an expiry date, and
> nothing tells you when it passes.** A comment explaining why something is disabled is a
> claim about a version that has since moved.

The policy's first honest version then over-fired: hundreds of copyleft hits, every one of
them ordinary base-image operating-system tooling, none an application dependency. It was
split into an informational count of copyleft anywhere and a **failing** check scoped to
application dependencies only, without weakening what it guards against.
[The fuller licensing picture](compliance.md) lives on its own page.

---

## 7. What this does not do

Stated plainly, because a control you misunderstand is worse than one you lack. Written
2026-11-11, re-read and updated 2026-11-26 and 2026-12-13.

- **A scanner match is a hypothesis, not a vulnerability.** A finding says a package name and version match a known
  flaw; whether the flaw can be reached in this image is not checked. The image gate runs before every push, and on
  the pull requests of Warn and the pipe view (2026-12-13); the location app's pull requests and vendor image bumps
  are not scanned in pull requests (planned).
- **The pull-request gate is narrower than a green check suggests.** It checks the repository's
  rules, the site on a local cluster, the app images for known vulnerabilities, and who is accountable for a change.
  It has no static code analysis, and a vulnerable dependency outside an image of ours (a vendor image bump, a tool)
  merges clean. That is a gap, not coverage.
- **No host scan and no reboot coordination exist on the new platform. Open (2026-12-13).** The host layer
  applies, by playbook, a firewall profile and a timer for disk wear. Node access does not
  follow the decision yet: a known gap being worked on. No login
  on the nodes, two keys only and an alert on every login were **decided on 2026-12-12 and are not built**
  ([Choices](choices.html#node-access-no-login-two-keys-an-alert-on-every-login)). The nodes are not patched,
  scanned or rebooted by anything yet; a reboot coordinator is picked and not installed.
  [V1.0's account](history.html#v10-security-the-old-chain) shows what V1.0 did and what it got wrong.
- **SBOMs are made and attested for six images (2026-12-13)**, and the weekly scan of the images that run is live. There
  is no SBOM store and no nightly re-match of stored SBOMs.
- **Runtime behaviour is not monitored for exploitation (2026-11-26).** Monitoring runs, but it
  watches health, not attacks, and nothing pages a person (see the note at the top).
- **The default-deny gap, the vendor-digest trust and the unread encryption at rest** are open, each described above.
  The Flux artifact's signature, open here until 2026-12-13, is checked by the cluster since then.
- **Closing a tracked finding does not verify a fix.** There is no tracker on the new platform, by choice; the triage
  file's loans expire instead. The principle stands for whichever tracker comes next.

---

## 8. V1.0 (retired 2026-11-10)

*Moved on 2026-12-13.* V1.0's gates, its scan derived from the cluster, its two-axis prioritising, its public-edge
exposure contract, its host and kernel patching findings, its finding-to-work flow and its chaos controller are kept in
full, dated, on [History: V1.0 in detail](history.html#v10-security-the-old-chain). None of it is current. The measurement
traps in section 6 stay here, because their lessons did not depend on V1.0.

---

## Read next

- **[High availability, audited](reliability.md)**: the single-fault inventory and the patching incident in full.
- **[The operations agent](aiops.md)**: why today's agent reads only; the write-path lessons of V1.0 are on [History](history.html).
- **[Testing, quality gates, and grading our own maturity](quality.md)**: the quality half of the gate table.

---

<sub>Written for publication. Machines, addresses, hostnames and credential locations are
absent by construction and enforced by a guard that fails the build.</sub>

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
