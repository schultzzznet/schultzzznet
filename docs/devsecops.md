---
title: "DevSecOps: the whole chain, and what it actually proves"
tldr_what: "The security chain from commit to running pod, control by control, with what each control actually proves rather than what it is marketed to prove."
tldr_why: "Seven controls on the first version were configured, green and doing nothing, found by checking, not by alerts. The new chain scans, signs and attests eight images, refuses unsigned ones at the door and scans again what runs, and each step says how far it is proven."
tldr_use: "The measurement traps as a checklist for your own controls, a supply chain from secret scan to daily rescan with each link's state, and an honest list of what admission, default-deny and signing do and do not cover."
reread: 2026-12-29
body_read: 2026-12-28
summary:
  - "**Before the push:** a secret scan of all history on every pull request, and a list of parts (SBOM) and a vulnerability gate for every image. A fixed High or Critical flaw, or any flaw known to be exploited, stops it."
  - "**At the door:** eight images of ours are signed and attested. The cluster refuses an unsigned one (proven live 2026-11-20), and Flux checks the signature on the configuration it applies (since 2026-12-13)."
  - "**After it runs:** two daily rescans, one of our own pinned images and one of every image that runs. Accepted flaws are loans with an end date; there were none on 2026-12-28. Customers see numbered notices on the [Customers' corner](customers.html)."
  - "**Known gaps:** nothing updates or scans the nodes' operating system yet, a new pod is open for 1 to 3 seconds before its network rules apply (probed 2026-11-10, not run again), and most vendors do not sign."
  - "**V1.0's material** moved to [History](history.html#v10-security-the-old-chain) on 2026-12-13."
---

{% include tldr.html %}

{% include in-short.html %}

![admission](https://img.shields.io/badge/admission%20policies%20%282026--12--28%29-3%20refuse%2C%203%20report-326CE5?logo=kubernetes&logoColor=white)
![signed](https://img.shields.io/badge/images%20signed%20%2B%20attested%20%282026--12--28%29-8-2EA44F)
![netpol](https://img.shields.io/badge/default--deny%20probe%20%282026--11--10%29-FAIL%3A%201%20to%203%20s%20gap-critical)
![encryption](https://img.shields.io/badge/encryption%20at%20rest-configured%2C%20not%20read%20back-orange)

Security controls are easy to install and hard to keep honest. This page follows a change from commit to running pod and says at
each stage what the control *actually proves*. Four words carry the state: **proven** (seen working, with a date), **built** (in place,
not seen working), **planned** and **open** ([how we work](how-we-work.html)).

A **digest** is the fingerprint of one exact build. An **attestation** is a signed statement about it, and **provenance** is the one that says how it was built.
**Admission** is the check at the cluster's door. **Default-deny** means that no traffic is allowed unless a rule allows it.

---

## The supply chain end to end {#the-supply-chain-end-to-end-read-2026-12-13}

*Read 2026-12-28.*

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

| Link | What runs | State |
|---|---|---|
| **Secrets in source** | A scanner reads the whole git history on every pull request. A guard refuses plaintext in a folder meant for encrypted secrets | **live**. Its makers call the scanner feature-complete, so we keep it only until 2027-03-31. Two tests of the scanner itself, and a second one beside it, are **decided, not built** |
| **Code and config** | Linters for workflows, scripts and Dockerfiles, and a scan of the infrastructure code | **live**. Each linter has a self-test that shows it can fail |
| **Dependencies** | Renovate moves versions and digests: 3 days of waiting, 14 for a major. Patches, digests and minor updates of the apps' Java libraries merge themselves when every check is green. The rest waits for the owner; so do security tools, always | **live** since 2026-12-08, for rebuilt images since 2026-12-28 ([why not before](lessons.html#20-a-rule-that-was-on-and-never-acted)). More: [how an update gets in](update.html) |
| **Scan before push** | The exact image that will be pushed gets an SBOM (Syft) and is matched against known flaws (Grype) | **live**. Its self-test plants an old base image and an old logging library with a famous flaw; both must be refused. Warn, the pipe view and the admin page are also scanned on the pull request; Loc8 and Talk only at the push. Scanning a vendor's new image in the pull request is **planned** |
| **Build** | Our images are built and pushed only from main, on hosted runners. Pull requests run at home, one throwaway machine per job, with no secret inside | **live** |
| **Sign** | Eight images are signed by digest, each with its SBOM and a statement of how it was built (SLSA provenance). A verify step checks all of it, and must refuse a wrong key | **live**. No entry in a public log, because the repository is private. Post-quantum keys are **planned** ([SN-002](customers.html)) |
| **The configuration itself** | The bundle of manifests is signed too. Flux checks the signature before it applies anything | signed since 2026-12-08, **checked since 2026-12-13**. Refusing an unsigned bundle is shown on a throwaway cluster only |
| **Admission: refuses** | An image of ours without our signature; a vendor image that is not on the list or not pinned by digest; a pod that breaks the baseline rules | **live**, [below](#3-admission-the-cluster-refuses-what-the-pipeline-did-not-build) |
| **Admission: reports only** | The signatures of the four vendor components that sign; a list of registries; resource limits | **built**. Refusing on vendor signatures waits for a clean week on record |
| **Daily rescan of our images** | Signature, provenance and SBOM checked again, then a scan with that day's database | **live**. Red on 2026-12-06 for flaws in a TLS library, green on 2026-12-07 after the fix |
| **Daily scan of what runs** | Every image of every running pod, ours and vendors'. A planted old image must be found, or the scan counts as blind | **live** since 2026-11-28, daily since 2026-12-15. A failed scan alerts the chat channel. Other vendor flaws go into a list ranked by how likely they are to be exploited |
| **Hosts and runtime** | Updates and reboots of the nodes' operating system, a scan of hosts and kernels, a benchmark run, detection of attacks at run time | **not built**, [below](#7-what-this-does-not-do) |
| **Accepted flaws** | A file in git: id, image, reason, and an end date at most 90 days ahead. An expired one fails a check | **live**. None on 2026-12-28; three on 2026-12-13. The home-made format is to be replaced by an open one, [below](#a-decision-about-a-flaw-written-once) |
| **Notices for customers** | Numbered notices and known issues, each with a public issue | **live** since 2026-12-07 ([Customers' corner](customers.html)) |

**What the chain does not prove.** That the live site refuses an image signed with *another* key, or a badly signed bundle: both are shown on throwaway clusters only. That a
vendor's bytes are the vendor's. Anything about the nodes' own packages. A zero from a scanner means "nothing it could match", not
"nothing there" ([section 6](#6-measurement-traps-found-by-checking)).

---

## 1. The gates before a commit becomes an image

| Gate | Catches | Status |
|---|---|---|
| **Pre-commit hooks**, on the author's machine and again in CI | a secret, now or anywhere in the history, and every rule of the repository | **proven**: each check has a self-test that plants the fault and must see it caught |
| **The kind gates** | an app or a platform change that does not work on a real, throwaway cluster | **built**. Not green every time: some reds are the gate's own flakes |
| **The aggregate gate** | a job that failed, was cancelled or never ran | **required since 2026-12-10**, as the third required check. It waited a month, because a cancelled run could leave a stale red ([the proof](how-we-work.html#proof-b-the-cancelled-required-check)) |
| **The objectives line** | a pull request that does not say which objectives it touches | **proven** |
| **Contract fuzzing** | an answer that breaks the published API | **proven**: it found eight faults in early November, since fixed. A ninth, a small one, was still open when last read (2026-11-11) |

**A test counts only once it has been seen to fail on purpose.** The controller that runs our CI machines goes further: its self-test must
catch 468 small deliberate breakages of the controller (2026-12-10).

**Not part of the gates:** static analysis of our own code, and a scan of the running web apps from outside. The public entrance is attacked on purpose every
night by a machine off the private network, with a fixed list of cases.

**Who wrote it does not matter.** A change proposed by an AI goes through the same gates, and one person, the owner, is accountable for the
merge. No approval is required (the owner's choice, 2026-12-15, until a reviewer with its own identity exists). Four risk tiers are decided
and not built ([How we work](how-we-work.html#11-fast-and-safe-delivery-on-trunk)).

---

## 2. Build, sign, and the step most people skip

**The signature is verified, not merely produced.** Signing without checking is ceremony. The pipeline checks right after it signs, and the
cluster checks again when a pod is made.

**The provenance and the SBOM are checked in CI and in the daily rescan, not at the door.** Our registry lacks the function that the
admission engine needs for that.

**Only main can sign.** A pull request, a stranger's included, cannot reach the signing key. That is configuration we have read, not attacked
(**built**). The key was changed on 2026-11-08.

**No floating `latest`.** Tags carry the version and the commit. A floating tag lets a rollout pull an old layer and report success, and then
"what is running" cannot be answered when it matters.

---

## 3. Admission: the cluster refuses what the pipeline did not build

Three policies refuse, and if the engine cannot decide, the pod is refused. Three more only report. The engine runs three copies since 2026-11-25.

| Policy | Refuses | Proven on the live site |
|---|---|---|
| **Image signature** | an image of ours that our CI key did not sign | 2026-11-20: signed admitted, unsigned refused, over 72 rounds, also while the engine was upgraded |
| **Closed vendor list** | a vendor image that is not listed, or not pinned by digest | 2026-11-20 and 2026-11-25: both cases refused |
| **Baseline pod rules** | a privileged pod, access to the host, extra rights | 2026-11-21: four planted pods refused, two good ones admitted |

Every app's namespace comes under these rules by a label in its template. The engine's own namespace and the operators' do not: a policy that
refuses its own engine can lock us out of the repair.

**Open:** an image signed with *another* key is refused on a throwaway cluster (2026-11-07). On the live site that test has not been run.

---

## 4. Network policy, Pod Security and quota

*Counted {{ site.data.stats.generated_at | slice: 0, 10 }}.*

**Network.** {{ site.data.stats.admission.network_policies }} policies. {{ site.data.stats.admission.tenants_default_deny }} of
{{ site.data.stats.admission.tenant_namespaces }} app namespaces start from "nothing is allowed".

> **The default-deny probe failed on 2026-11-10.** For one to three seconds after a pod starts, traffic that should be denied gets through.
> After that the rules hold. **Open**, and not run again. Traffic coming in from outside the namespace, and limits on DNS going out, are not
> tested at all.

**Pod Security.** {{ site.data.stats.admission.namespaces_podsecurity_restricted }} of {{ site.data.stats.cluster.namespaces }} namespaces
carry the strictest level. That is a count of labels, not a test of each one.

**Quota.** {{ site.data.stats.admission.quotas }} quotas. In November one refused the database's replicas, because it had been sized for the app
alone. We raised it by hand, and Flux put it back within minutes, as it should. Only the change in git held.

---

## 5. Secrets and the supply chain, honestly

**Secrets live in git, encrypted** (SOPS and age), and are decrypted inside the cluster, one unit per namespace. Values enter from files, never on a
command line.

- **They have a second home since 2026-12-28.** An hourly job copies them to a password manager outside the house, and an alert fires after
  24 hours without a good copy. The owner read one back and it was the same. The key that signs our images is not in that copy, by choice. Who keeps it,
  and where, is still an open item.
- **Decrypting with the recovery key alone is untested** ([KI-006](customers.html#ki-006)). Until it is, the secrets might not be
  recoverable if the working key were lost.
- **Some secrets from V1.0 still have to be changed.** They are being replaced or retired one by one, no date yet.
- **Encryption at rest** inside the cluster is configured and not read back (**built**).

**A digest proves less than it seems.** Vendor images are admitted by a digest that a person saw in a pull request. That proves we run what we
pinned. It does not prove that the bytes came untouched from the vendor. Four vendor components sign, and their signatures are checked in report-only mode;
for the others the gap stays open.

---

## 6. Measurement traps found by checking

Each of these gave a *confident, wrong* number. They were found on V1.0, on a vulnerability tracker that is gone since 2026-11-10. The
figures are from that time. The lessons did not depend on the tracker.

**Most of every SBOM was filler.** The generator listed every file as a component, with no package identifier, so nothing could ever match it. In the
worst case **6,847 of 7,110 components were noise**. Turning that off left the matchable set byte for byte the same. Across the images, 85 to 96
percent was filler.

**A rejected upload still created the project.** The tracker refused the format, returned an error, *and made the project anyway*. "Does the
project exist?" would have said yes forever, with nothing in it.

**The list stops at 100 rows, whatever you ask for.** "No test dependencies are present" rested on the first 100 of 7,110. It happened to be true.
The honest total was in a response header.

**A refusal looked like zero violations.** The upload credential had never been allowed to read violations back. Every question got an empty 403,
which looked exactly like a clean pass. A policy that fired correctly was invisible.

**Licences were generated, then deleted just before upload.** One filter had removed them for 81 days. Its reason was written down and *true when
written*: an older tracker refused them. Then the tracker was upgraded, and a copyleft policy began to need them. We found it by uploading the
unfiltered file: **243 licences** arrived, and the policy fired for the first time. Two likelier causes were tested first and
**disproved**; a guess would have fixed the wrong thing.

> **Code that defends against another tool's behaviour has an expiry date, and nothing tells you when it passes.**

Then the policy fired too much: hundreds of hits, all ordinary system tools in base images. It was split in two: a count for information, and a check that fails
on the apps' own dependencies only. [The fuller licensing picture](compliance.md).

---

## 7. What this does not do

A control you misunderstand is worse than one you lack.

- **Nothing updates or reboots the nodes' operating system yet, and nothing scans it.** A flaw that is already fixed elsewhere can stay open on a node longer than it
  should. The plan: updates and reboots declared in git, one node at a time. The tool for the reboots is picked, not installed. What V1.0
  did, and got wrong, is on [History](history.html#v10-security-the-old-chain).
- **Who may log in to a node is not yet as strict as decided.** The plan is no logins, two keys and an alert on every login
  ([Choices](choices.html#node-access-no-login-two-keys-an-alert-on-every-login)).
- **A red rescan of our own images reaches a person only by e-mail,** so it can be missed for a while. The daily scan of everything that runs does
  reach the chat channel. The plan is the same as for every scheduled job that fails: it must reach a person the same day.
- **Alerts wake nobody.** They reach a chat channel; nothing pages, waits for an answer or escalates ([KI-003](customers.html#ki-003)).
- **Nothing watches for attacks at run time.** Monitoring watches health. Detection comes before anyone but the owner uses the apps.
- **A match is a hypothesis, not a vulnerability.** The scanner knows a package's name and version. Whether the flaw can be reached is not checked.
- **A green pull request is narrower than it looks.** A flaw in a vendor's new image, or in a tool, merges clean and is found by the next
  morning's scan.
- **The decisions are not signed yet, and the door does not ask for a parts list** (**planned**). There is no vulnerability tracker, by choice
  ([what we have instead](#a-decision-about-a-flaw-written-once)).
- **Our own table counts the gaps.** Every part of the estate has a row with six questions: is there a parts list, is it matched with today's flaws, is
  there a place for decisions, is it attacked in a test, does it get its updates, and can we prove who built it. On the first evening 26 of 78 answers were a plain yes. The rest
  have a plan item each, and a check fails when something new is in no row.

### A decision about a flaw, written once

Decided on 2026-12-29, and most of it built the same day. V1.0 kept its flaws in a tracker with a screen to click through. V2.0 rests on open standards that other
tools can read, with the decisions in git:

| Job | Standard | State, 2026-12-29 |
|---|---|---|
| What is inside | CycloneDX; the robots' build system adds SPDX | **live** for our images, the phone apps, the robots, the machines and the images made by others |
| Known flaws | CVE, ranked by the list of flaws under attack (KEV) and the chance of an attack (EPSS) | **live**; the chance of an attack in the cluster only |
| "This does not affect us, because ..." | OpenVEX, one file per image, each statement with an author, a reason and an end date after at most 90 days | **live**, not signed yet |
| Who built it, and how | cosign signatures, SLSA provenance | **live** for our cluster images |
| One view | A private page that reads the files above, for everything together | **live** on one computer; behind the sign-in is **planned** |

A decision is then written once, and the build and the daily scan both obey it. A risk may be accepted only when no fix exists.

### What does the tracker's job instead

A tracker is good at one thing above all: you hand it the parts list of a release once, and it keeps checking that list as new flaws are published. That
matters most for the old release that is still in use, because nobody builds it any more. So we take over its jobs one by one, and say
which are done:

| What a tracker gives you | How we do it | State, 2026-12-29 |
|---|---|---|
| New flaws in what runs on the servers | Every day we scan what is **running**, not what was built last. An old version still in use is scanned like a new one | **live** |
| An alarm | The daily scan raises an alert on a flaw that is under attack, in anybody's image, and on a serious flaw with a fix in one of ours | **live** |
| Worst first | Ranked by the chance of an attack, and by the list of flaws under attack | **live** in the cluster |
| New flaws in an old release on a robot or a phone | The parts list is kept with every release and checked again every day, until nobody uses that release | **live** |
| "Where do we use this part?" | A search through the kept lists: every product, every release, every machine | **live** |
| Which releases are still in use, and until when they get fixes | One list in git, with an end date per release | The list is **live**; no end date is promised yet |
| Why a flaw was set aside, who decided, and for how long | The OpenVEX statement, with git as its history | **live** |
| One screen, with the days beside each other | The private page in the table above | **live** since 2026-12-29 |

```mermaid
flowchart LR
  R["A release<br/>server, phone or robot"] --> L["Its parts list<br/>kept as long as the release is in use"]
  N["Today's list<br/>of known flaws"] --> C["Checked again<br/>every day"]
  L --> C
  D["Decisions in git<br/>OpenVEX"] --> C
  C --> P["One page:<br/>worst first, per release"]
  C --> A["An alert when an old<br/>release gets a new serious flaw"]
```

**Does it work on old releases?** We tried it on 2026-12-29 with saved lists from the robots' build system, the oldest from July, and with old and new releases of the
three phone apps. Checking them all took under a minute. It also showed why the decisions belong in the same place. For one robot list, about half of the hits were
flaws the build system had already repaired, and its own file said so. The only hits in the phone apps were a mix-up between two things with the same name.

**What is better, and what is not.** The decision is written once, and the build, the daily scan and the page all obey it. Any tool that reads the same standards can take over the
files. What a tracker has and we do not is years of use by others.

**What the first evening taught us.** Two images gave the scanner nothing to read, so their "no flaws" meant nothing; the page now says that in words. And our
first check of open ports was wrong: it knocked so fast that our own computer ran out of connections, and that looked like closed doors. It now does a failed knock again, and
says so when it could not knock at all.

**Why not the tracker itself?** We used Dependency-Track before and looked at it again. Its current version still misses many flaws in the operating system packages of an
image, by one user's published measurement and an open issue. It also cannot take in our scanner's results or our decisions, so each decision would be made twice. We have not run that
version ourselves. It gets a fair trial when a fix is released.

---

## Read next

- **[High availability, audited](reliability.md)**: what happens when a machine dies.
- **[The operations agent](aiops.md)**: the AI next to the platform, and why it only reads.
- **[Testing, quality gates, and grading our own maturity](quality.md)**: the quality half of the gates.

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
