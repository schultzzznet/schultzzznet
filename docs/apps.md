---
title: The apps
tldr_what: "The apps the platform proves itself against. Four run at home (2026-12-26): Warn (road hazards), Loc8 (location in invite-only groups), Talk (groups, chat, events with a live map) and the pipe view (a read-only view of the CI line). Only their owner uses them. A web page for Warn is decided."
tldr_why: "Each app pushes a slice through every layer, and each state is written as it is: an app that only its owner uses is not called released, and a slice that runs on a test cluster is not called live."
tldr_use: "A realistic small app set to test a platform with, a sign-in pattern where the app never sees the password, and a web page design that keeps tokens out of the browser and shows strangers only rough positions."
reread: 2026-12-26
body_read: 2026-12-26
description: The apps on the new platform - hazard warnings, location sharing, messaging, a CI line view and a planned web page - what runs, what is built, what is only designed.
summary:
  - "**Live at home:** Warn, since 2026-12-26 also away from home on the owner's own devices, with a second step at sign-in and a new phone app; and the pipe view, a read-only view of the CI line, since 2026-12-01: the first timed *app in a day*, 6 h 24 min to live."
  - "**Live at home for its owner only:** Loc8, since 2026-12-15, and since 2026-12-17 also away from home on the owner's own devices, with a second step at sign-in. It opens on a map with your own dot; groups start from Share with someone, and only then are positions sent, to that group. Nobody else has an account, and a power-off drill and more safety checks come before anyone gets one."
  - "**Live at home for its owner only:** Talk, since 2026-12-22: join a group by invite, chat, and since 2026-12-26 events with a live map. Messages are **not** end-to-end encrypted yet; that comes before the first release to others."
  - "**Decided, not built:** a web page for Warn (2026-12-06): a compiled web app inside Warn's own image, a server session so the browser holds no token, and a public 'nearby' view with rough positions only."
  - "**What they are not:** a product. None is in an app store, the Android builds are debug-signed, registration is closed. V1.0's apps, screenshots and bugs are on [History](history.html#v10-apps-what-loc8-warn-and-talk-did)."
---
{% assign s = site.data.stats %}

# The apps: the load the platform proves itself against

{% include tldr.html %}

{% include in-short.html %}

![Flutter](https://img.shields.io/badge/client-Flutter-02569B?logo=flutter&logoColor=white)
![Warn](https://img.shields.io/badge/Warn-live%2C%20owner%20only-2EA44F)
![Pipe view](https://img.shields.io/badge/pipe%20view-live%20since%202026--12--01-2EA44F)
![Loc8](https://img.shields.io/badge/Loc8-live%2C%20owner%20only-2EA44F)
![Talk](https://img.shields.io/badge/Talk-live%2C%20owner%20only-2EA44F)
![Warn web](https://img.shields.io/badge/Warn%20web%20page-decided%2C%20not%20built-lightgrey)

The apps are the load the platform proves itself against. **Warn** maps road hazards that people report, **Loc8**
shares location inside small invite-only groups, **Talk** is a messenger with groups and live events, and the **pipe
view** shows the platform's own CI line. Warn, Loc8 and Talk are phone apps: a Flutter
client for Android and iOS with a Spring Boot service on the platform. The pipe view is already
a page in the browser, and Warn is to get one too, beside its Flutter apps. Together they push a slice through every layer: identity,
ingress, database, metrics, a signed image, a client release.

**They are not a product, and this page says so first** ([what it would take](saas.html)). None of them is in an app store, and the Android builds are
signed with a debug key. The clients talk to a private home cluster, so a visitor cannot install one and use it.
Registration is off in the login service's realm file in git (the live setting was not read), so only I can make an
account. V1.0's apps, their screenshots of 2026-10-09 and their bugs are kept on
[History](history.html#v10-apps-what-loc8-warn-and-talk-did); this page is about V2.0.

## What runs, what is built, what is designed (read 2026-12-26)

| App | State | What that means, 2026-12-26 |
|---|---|---|
| **Warn backend** | **live** at home | Since 2026-12-26 the phones reach it over HTTPS, at home and away, on the owner's own devices only, with a second step at sign-in. The old way in, plain HTTP on the home network, stays open until the new app has passed its owner's test, and is closed then. 2 to 4 replicas, on a three-instance database with a quorum rule for failover since 2026-12-03. Its latest signed build was pinned on 2026-12-12. It answered every request during the power-off drill of 2026-11-25. Its contract is fuzzed in CI |
| **Warn phone app** (Flutter) | **new** 2026-12-26, for its owner only | Written anew. It opens on a map, warns out loud with the phone locked, takes a report in two taps, and says when it does not warn. Its tests run on every change. On the first day a report made on one phone reached the other, locked, in 30 and 29 seconds, one time each way. Owed: a drive, and a night with it on. It is on the owner's two phones and in no app store |
| **Pipe view** | **live** at home since 2026-12-01 | A read-only view of the CI line. It was the first timed *app in a day*: 6 h 24 min from start to live; the record is partial, because the owner's first use is recorded in words only. Updated through 2026-12-12: the train order on top, a section for what is not scheduled, a Now tab, cell times and failure reasons |
| **Loc8 core** | **live** at home since 2026-12-15, for its owner only | Merged on 2026-12-10 (five slices in one bundle), with three more slices after it: members, leaving and deleting a group, joining by code with the group owner's approval, trails and your own history (positions are kept 7 days). Its own kind gate is green and holds its merges; it caught a real bug before main (below). At home it runs as two copies on two machines: one was stopped while messages were flowing, and none was lost. Its database is in the weekly restore test. Since 2026-12-18 a group's owner can make others admins. Owed: the owner's outdoor walks on record |
| **Loc8 phone apps** | **built**, debug only | The phone client and the streaming-trial app exist as debug builds, with no release path. The owner uses the client against the home site. *Since 2026-12-13 (slice L1):* the app opens on a map, not on a list of groups. Your own dot comes from the phone's GPS while the app is open and is not sent unless you share with a group; groups start from a "Share with someone" sheet (make a group, or join with a code). The trial's 30-minute walk on a mobile network is owed |
| **Talk** | **live** at home since 2026-12-22, for its owner only | Join a group by invite, chat, see the members. Since 2026-12-26 also events with a live map: a member starts one, and who joins is seen by the group on the map until it ends. The owner's own test of the events is still owed. Events that are planned ahead or repeat, results, and friends are not built. Messages and positions are not end-to-end encrypted yet: that design, on the open MLS standard, is recommended and not built, and it comes before the first release to others. Its public page: [Talk](talk.html) |
| **Warn web page** | **decided** 2026-12-06, **not built** | Below |

**The bug the location gate caught (2026-12-10).** A position stored before sharing was turned on hid the later ones
from the geofence check. The kind gate for the location app found it before the merge. A design that ran every kind
gate after the merge would have let it onto main ([How we work, section 11](how-we-work.html#why-the-kind-gate-stays-before-the-merge)).

**Map first, then groups (slice L1, merged 2026-12-13).** V1.0's Loc8 opened on a map with your own dot and trail before
you were in any group. V2.0's first build opened on the list of groups and showed nothing until a group's sharing was
on. A written comparison of the two led to the change: two tabs, the map first. Your dot is drawn from the phone's own
GPS while the app is open; it goes through no server, no queue and no log. While you share with a group, the same fixes are sent to
that group, and the map says who you share with. Sharing starts only when you make or join a
group and turn it on, and the map says who you share with. The phone runs one location stream at a time, so the dot
and the group sharing cannot fight over the GPS. What this does not prove: anything about value or use by another
person. Only the owner has used it.

## The web page next to the Flutter apps (decided, not built)

*Decided by the owner on 2026-12-06. Nothing is built. The design may start now; the code waits until Loc8's first slice
has a written record of use. On 2026-12-13 that record does not exist: the owner has used Loc8 on a test cluster, but
Loc8's design page still marks slice 0.*

Warn is to get a web page in the browser, beside its Flutter apps:

- **Built with React and TypeScript, compiled into Warn's own image.** Same origin as the API, so there is no
  cross-origin setup and no new service to run.
- **The browser holds no token.** Sign-in happens on the server, and the browser keeps only a session cookie.
- **An open "nearby" view for anyone.** Positions snapped on the server to a 100 m grid, with no reporter, no description
  and no ids; the asked-for centre is snapped to a 1 km grid and never stored.
- **A map** from open map data for the owner at first, then the platform's own map tiles.
- **One dated exception** to the rule that every hop carrying user data is encrypted: the first slice may run on Warn's
  plain-HTTP name at home, carrying only the snapped centre and the public reply. It was to end the day Warn moved to
  HTTPS under [the public-entrance plan](platform.html#the-public-entrance-private-first-public-later). *Update 2026-12-26:* Warn has moved,
  and the page is not built yet, so it should not need the exception.

**What it does not prove yet.** Anything: it is a design. It is listed so that the order of work is visible.

## How they sign in

The mobile apps work the same way, and none has a password field. The planned web page differs on purpose: the server signs in, and the browser keeps only a session cookie (above).

- **Hosted login.** The app opens the identity provider's own page in the system browser
  and receives a code back (OAuth 2.0 authorisation code with PKCE). **The app never sees
  your password.** "Create account" is the same call with a registration hint.
- **Tokens (V1.0's settings, 2026-10-09; the new realm's token lifespans are not recorded yet).** Held in the platform keychain (iOS Keychain, Android Keystore-backed
  storage). The access token lasts an hour. The offline refresh token lasts 30 days from
  last use, so a phone that is opened at least once a month stays signed in.
- **One refresh at a time.** A burst of failing requests triggers a single refresh, and a
  request that got a 401 is replayed once if that refresh succeeds. Refresh tokens rotate,
  and a double refresh could invalidate the session.
- **Only a rejected refresh token signs you out.** This is the part that was wrong on V1.0; how it was found and fixed
  is [lesson 12](lessons.html#12-the-bug-that-signed-people-out-and-the-wrong-diagnosis-that-explained-it).

## Where this fits

How these apps sit beside the other workloads (the embedded image, the mower and rover work, printing and the killer app that does not exist yet) is on [Applications of the platform](applications.html).

The apps are the workload, and [the platform](platform.md) is the point. They are why the
database failover mattered, why [the incident](incident.md) had somewhere to land, and why
a synthetic traffic generator (V1.0; [History](history.html#v10-on-the-home-page-what-it-ran-measured-and-corrected) describes it)
had real endpoints to hit. That
generator is gone, and no standing load runs on the new cluster (read 2026-12-13). Warn, Loc8 and the pipe view live
in the new private repository; V1.0's Talk code stays in the old one, as inspiration for the new design.
