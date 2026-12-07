---
title: "Customers' corner"
description: "Security notices, known issues with their fix plans, how updates arrive, and how to report a problem, for anyone who uses what the platform builds. There are no customers yet."
tldr_what: "The page for anyone who uses what this platform builds: dated security notices, known issues with their fix plans, how updates arrive, and how to report a problem. There are no customers yet; the page exists so the answers are ready when the first one comes."
tldr_why: "Customers ask the same things: is my data safe, what is broken and when is it fixed, what should I update, and who do I tell. Here each answer is dated and says planned, in progress or fixed, like the rest of the site."
tldr_use: "A pattern for a customer page started before the first customer: a notice list with a status word and a next-update date, known issues linked to their evidence, and no detail of an open weakness."
reread: 2026-12-07
body_read: 2026-12-07
summary:
  - "**What it is:** started 2026-12-07, before there are any customers. No app on this platform is released or reachable from the internet yet. It holds security notices, known issues, how updates arrive and how to report a problem."
  - "**Notices:** a post-quantum readiness review (2026-12-07), **planned**, nothing for anyone to do; and High-severity findings in a TLS library inside internal tools (2026-12-06), **in progress**: fixed in two of our images, running since 2026-12-06 and not yet confirmed by a scan; one more internal component waits for its base image to ship the fix."
  - "**Known issues:** losing one machine can still stop an app for a while (14 single points open, 7 of them on an app's path), a database failover took about 74 s against a 30 s target, alerts wake nobody, and there is no off-site backup copy. Each has its plan and a link."
  - "**Updates:** every image of ours is scanned before it is signed, our images pinned to one exact build are scanned again every day, and every running image every week; a fixed High or Critical finding fails unless a dated loan accepts it. Recent upgrades were rehearsed on a test cluster first. No response time or certification is promised."
  - "**Reporting:** the public repository's security policy names a private route. A route for customers' general questions does not exist yet and will be published here."
---

# Customers' corner

{% include tldr.html %}

{% include in-short.html %}

*Started 2026-12-07. Every notice and issue below has a date and one status word. A notice is **planned**,
**in progress**, **fixed** or **no action needed**; a known issue is **open**, **in progress** or **fixed**. Nothing here
names a machine, an address, a key or an exact software version, on purpose, and an open weakness is described only by
its effect and its plan.*

## What this page is

There are no customers yet. The platform carries the backend of one reference app. No app on it is released, none is
in an app store, and none is reachable from the internet yet ([the apps](apps.html), [the estate](index.html), both read
2026-11-26). The point of the platform is to make an app and
keep it running for years. When that app has users, they will want to know what is wrong, what is being done about it,
and what they should do. This page is where that goes, so it is in place before anyone asks.

What goes here: security notices, known issues with their fix plans, how updates reach the platform, and how to report a
problem. What does not: anything that would help someone attack the platform. An open weakness appears only as its
effect and its plan, or not at all until it is fixed. Where a full account exists elsewhere on the site, this page links
to it instead of repeating it.

**How often it is reviewed.** When a notice is added or changes status. Apart from that, the site's own guard fails the
build if this page's summary has not been checked again within 45 days, or its body within 60, so it cannot quietly go
stale.

## Security notices

Newest first. "Next update" says when the notice gets its next dated line. Where it gives a date, that date is the
page's 45-day re-check limit (see above), which the site's guard enforces for the page as a whole, not for each notice.

| Date | Notice | Status | Affects | What you should do | Next update |
|---|---|---|---|---|---|
| 2026-12-07 | [Post-quantum readiness review](#2026-12-07-post-quantum-readiness-review) | planned | The platform's encrypted secrets, its links and its login keys. No released app and no customer data | Nothing | When the review starts; at the latest by 2027-01-21 (the 45-day re-check) |
| 2026-12-06 | [High-severity findings in a TLS library inside internal tools](#2026-12-06-high-severity-findings-in-a-tls-library-inside-internal-tools) | in progress | Internal tools only. No released app and no customer data | Nothing | After the first daily rescan of the running images that passes, and after the weekly scan of 2026-12-13 |

### 2026-12-07: Post-quantum readiness review

**Status: planned, not started.** What you should do: nothing.

**Why now.** A large enough quantum computer would break the public-key methods most of the internet uses today, the
ones this platform uses included. None is known to exist. Two things changed in early December 2026: on 2026-12-03
OpenSSH's development tree made a different key type (ECDSA P-384) the default for new keys and put a hybrid
post-quantum signature first, and a US government advisory of 2026-12-01 left EdDSA, the family of the Ed25519 keys used
here for logins, out of its approved suites. No break of Ed25519, or of X25519 (the key exchange behind the encrypted
secrets), has been published (read 2026-12-07, from secondary sources). Existing keys keep working.

**Where the risk sits, highest first.** What a future break could still harm comes first.

| Risk and what will be done | Why it ranks here | Status |
|---|---|---|
| Secrets kept encrypted in git. They are encrypted with a method based on X25519, and git keeps every old copy. A post-quantum hybrid recipient is added beside the present one if the tooling allows it, and a restore from it is shown before the old key goes. | Data stored now could be decrypted later, so this is the highest risk. | planned |
| The key exchange each link really uses is recorded, in a dated record. The workstation's SSH already uses a hybrid post-quantum key exchange by default (read 2026-12-07); what the other machines negotiate has not been read. | A link's recorded traffic could be decrypted later too. | planned |
| Login keys move off Ed25519 one machine at a time, through the same configuration tooling that manages the machines. The old key stays until the new one is shown working. | A login key matters only at the moment of login, so a later break cannot replay an old session. Lowest of the three. | planned |

The order of work is not the order of risk. The review starts with an inventory: every key and what uses it, and the
key exchange each link negotiates, recorded with dates; a key nothing needs any more is retired. Then the secrets, then
the login keys. This notice gets a dated line as each step is done. The review starts after the current work queue. It
is not urgent: nothing is known to be broken.

- 2026-12-07: the review is an item in the platform's plan, accepted the same day.

### 2026-12-06: High-severity findings in a TLS library inside internal tools

**Status: in progress.** Fixed in two of our images, which run since 2026-12-06; a scan's confirmation is owed. One more
internal component still waits for the fix. What you should do: nothing.

**What happened.** The scans described [below](#how-the-platform-itself-is-kept-up-to-date) found High-severity
findings that already had a fix in the TLS library (the code that encrypts network connections) inside two of the
platform's own internal images: the image scanner itself, and a read-only view of the delivery line. Neither is an app a
user runs. The daily rescan of the running images failed on them on 2026-12-05 and 2026-12-06, and the weekly scan of
everything that runs failed on 2026-12-06.

**What was done.** On 2026-12-05 both images were rebuilt with the fixed library. The base image they start from did not
carry the fix yet, so their build files upgrade the library on top of it; that upgrade is to be dropped once the base
image ships the fix. On 2026-12-06 the rebuilt, signed images replaced the ones that ran.

**What is still open.** One more internal component runs a vendor's base image unchanged, with nothing built on top, and
still carries the old library. It is neither an app a user runs nor reachable from the internet. It gets the fix when
that base image ships it; until then the weekly scan lists it, so it is not forgotten.

**What is owed.** No scan had passed the rebuilt images when this was written (read 2026-12-07). The next daily rescan
of the running images and the weekly scan of 2026-12-13 are expected to confirm the fix; this notice gets a dated line
after the first that passes.

## Known issues and fix plans

Open problems that would affect a user, once there are users: availability, data and correctness. Each is stated
briefly, the effect a user would see first and the technical detail after it; the link goes to the page with the
detail and the evidence. Dates inside a row are when something happened; the Read column is when the row's source was
last read.

| Issue | Effect | Workaround | Plan | Status | Read |
|---|---|---|---|---|---|
| Losing one machine can still stop an app for a while | An app could stop until the machine is back. Of 30 single points of failure in the register, 15 are accepted, none of them on an app's path; 1 is proven fixed (cluster DNS, by a power-off on 2026-11-25); 14 are open, 7 of them on an app's path | None | The power-off drills, then the upgrade phase ([Progress](progress.html), [High availability](reliability.html)) | in progress | 2026-11-26 |
| A database failover is slower than its target | An app could not save for over a minute when a database machine failed. A power-off of the primary's machine lost none of 4,612 confirmed writes, but writes stopped for about 74 s against a 30 s target (2026-12-03). In an earlier drill, new connections through the database's connection pools failed for 50 to 63 s (2026-12-01) | None | The safety setting goes on the second database next, then a drill for it ([Now](now.html)) | in progress | 2026-12-07 |
| Nobody is woken by an alert | An outage at night is seen only when someone reads the chat channel. Alerts reach a chat channel; nothing pages a person | None | No date yet ([Status](status.html), [How we work](how-we-work.html)) | open | 2026-11-26 |
| No off-site backup copy | An event that destroys the house could lose data. A second copy sits on the house NAS since 2026-11-24, in the same house | None | No date yet ([The estate](index.html)) | open | 2026-11-26 |
| An older backup may not restore in full | Going back to an older point in time may not work. On 2026-11-24 the newest backup restored, but an older one stopped at a log segment the store listed and could not serve. Point-in-time recovery and a total-loss restore have not been run | Restore from the newest backup | A weekly restore test of both databases is merged; its first scheduled run is due on 2026-12-09 ([High availability](reliability.html), [Now](now.html)) | in progress | 2026-11-26 |
| Restoring the encrypted secrets from their recovery key is untested | If the working key were lost, the platform's secrets might not be recoverable. A recovery key exists; restoring from it has not been tested | None | A test of the recovery key with the owner's workstation switched off waits for the owner ([How we work](how-we-work.html), [Now](now.html)) | open | 2026-11-26 |
| The sign-in check cannot see a login database outage | A short login outage may not show on the status page. The sign-in probe stayed good through a login database outage of about 20 s (2026-11-17) | None | A probe that needs the database is to be designed ([High availability](reliability.html)) | open | 2026-11-26 |
| Failover is slower when both backup helper pods are down | An app could not save for longer when a database machine failed at such a time: the failover starts about 13.5 s after the loss instead of about 3 s (2026-11-17) | None | No date yet ([High availability](reliability.html)) | open | 2026-11-26 |
| The apps have known gaps | Loc8's geofence alerts are detected on the server and never shown; Warn counts votes without tying them to a user, so a count cannot be trusted yet; several settings rows do nothing; nothing tests the maps or real-time behaviour | None needed yet: none of the apps is released | Listed on [the reference apps](apps.html) | open | 2026-11-26 |

## Patching and updates

### How the platform itself is kept up to date

Each line says how far it goes and when it was read.

- **Every image of ours is scanned before it is signed** (since 2026-11-13). The scan fails on any High or Critical
  finding that has a fix, unless a triage file in git accepts it. An entry there is a loan, not a decision: it names
  the finding and the image, gives a reason, and expires within 90 days, after which it fails the check again. A
  finding with a fix that is known to be exploited fails at any severity, unless a dated loan accepts it.
- **Every image of ours that runs is scanned again every day,** with that day's vulnerability database, and its
  signature is checked again, so a flaw published after an image was built shows up the next day. **Every image that
  runs,** vendor images included, is scanned once a week in the cluster. Both scans found real problems on their first
  runs, on 2026-11-29; the fixable ones were fixed the same day ([Now](now.html)). A vendor image's High or Critical
  finding without a known exploit does not fail the weekly scan; it goes into a ranked list that drives the next update.
- **Dependency updates** arrive as pull requests from Renovate, an update bot, and pass the same checks as any change.
  Since 2026-11-28 patch and digest updates of ordinary dependencies are set to merge themselves, after a three-day wait
  and only once every check is green. Security tools, platform infrastructure such as the database and the login
  service, monitoring, the machines' own pins and anything the owner approves never merge themselves; they wait for
  the owner. Security updates are not held back by the weekly schedule. The platform's own images are rebuilt and
  re-pinned by the signed delivery pipeline, not by Renovate. The first Renovate update was merged on 2026-12-07, by
  hand; none had yet been seen merging on its own (read 2026-12-07). The rule is to go up a version: a pin needs a
  stated reason and an expiry ([How we work](how-we-work.html)).
- **Vendor images** may run only from a closed list, each fixed to one exact build. Their vendors' signatures are
  checked when they are admitted, in audit mode since 2026-12-03: a failed check is logged, not yet refused
  ([Now](now.html), [DevSecOps](devsecops.html)).
- **Upgrades are rehearsed before they run live, more and more.** The Kubernetes minor upgrade of 2026-11-18 was dry-run
  first; it went through in part, and a network policy gap showed after it. The edge router and the admission engine
  are installed and upgraded from git, each rehearsed on a test cluster first (2026-12-01), and the recent database
  changes were tried on a test cluster first (2026-12-02 and 2026-12-03). Since 2026-11-20 the rule is that a failure
  scenario is rehearsed on a simulated cluster before it runs live; the nightly suite on a cluster shaped like home is
  planned, not built ([Lessons](lessons.html), [How we work](how-we-work.html), [Now](now.html)). The order of work is
  build, then break, then upgrade: an upgrade runs only on a cluster that has survived losing a machine
  ([Progress](progress.html)).
- **Not there yet.** Scheduled patching of the machines' operating systems is not live (2026-11-26), and there is no
  vulnerability tracker ([The estate](index.html), [Compliance](compliance.html)).

### What users should do

No app is released yet, so today there is nothing to update. When one is:

- Keep the app updated from the store it came from. A fix to the app only reaches you through an update.
- Watch this page. A fixed security issue that affects a released app, a known issue a user would see, and any change
  that needs something from you (for example signing in again) will be posted here, with a date and what to do.
- There is no notification, mailing list or feed yet. A notice appears only on this page. The page's full history is in
  [the public repository](https://github.com/schultzzznet/schultzzznet/commits/main/docs/customers.md).

There is no promised response time, no support contract and no certification. This is a personal platform, and the
page says so rather than imply otherwise.

## Reporting a problem

- **A security problem**, such as something published on this site that should not be, or a flaw in the published
  scripts or examples: [the security policy](https://github.com/schultzzznet/schultzzznet/blob/main/SECURITY.md) names a
  private way to report it (GitHub's private vulnerability reporting, with a fallback) and what to expect. Please do not
  open a public issue with the details. The platform the site describes is private and is not offered for testing.
- **Anything else, for a customer:** there is no route yet; one will be published here.

## Questions other pages already answer

Each page carries its own dates and says what is proven and what is not.

| Question | Page |
|---|---|
| How is it secured, from a change to a running app? | [DevSecOps](devsecops.html): the security chain from commit to running pod, control by control, with what each control proves and what it does not. |
| What happens when a machine fails? | [High availability](reliability.html): which pieces survive losing a machine and which do not, with the drills that tested them. No uptime is claimed. |
| Are the numbers real? | [Status](status.html): figures read off the running platform by a script, with the method beside each one. A guard fails the build when they are more than three weeks old. |
| Where does the work stand? | [Progress](progress.html): the build order, the drills and the single points of failure, as counts on a stated day. |
| How are changes made, checked and recovered? | [How we work](how-we-work.html): how changes are made, checked, approved, broken on purpose and recovered, each marked proven, built, planned or open. |
| What about the law: GDPR, the EU Cyber Resilience Act, licences? | [Compliance](compliance.html): graded against a stated target in public, including where it falls short. Account deletion in the login service is live since 2026-11-16. |
| How is AI used, and what data may leave? | [Alerting and monitoring](aiops.html): the operations agent reads the platform and acts on nothing. A hosted model may only be asked through a narrow, capped door, for listed people, after a filter in code replaces addresses and refuses secrets; no live question had gone out as of 2026-12-06. |
| How is AI used to build it? | [AI in development](ai-dev.html): AI-written changes walk through the same checks as anyone's, and merge only when the owner asks. |
