---
title: The apps
tldr_what: "The apps the platform proves itself against. Four run at home (2026-12-28): Warn (road hazards), Loc8 (location in invite-only groups), Talk (groups, chat, events with a live map and your own route afterwards) and the pipe view (a read-only view of the CI line). Only their owner uses them. A web page for Warn is decided."
tldr_why: "Each app pushes a slice through every layer, and each state is written as it is: an app that only its owner uses is not called released, and a slice that runs on a test cluster is not called live."
tldr_use: "A realistic small app set to test a platform with, a sign-in pattern where the app never sees the password, and a web page design that keeps tokens out of the browser and shows strangers only rough positions."
reread: 2026-12-28
body_read: 2026-12-28
description: The apps on the new platform - hazard warnings, location sharing, messaging, a CI line view and a planned web page - what runs, what is built, what is only designed.
summary:
  - "**Live at home:** Warn, since 2026-12-26 also away from home on the owner's own devices, with a second step at sign-in and a new phone app; and the pipe view, a read-only view of the CI line, since 2026-12-01: the first timed *app in a day*, 6 h 24 min to live."
  - "**Live at home for its owner only:** Loc8, since 2026-12-15, and since 2026-12-17 also away from home on the owner's own devices, with a second step at sign-in. It opens on a map with your own dot; groups start from Share with someone, and only then are positions sent, to that group. Nobody else has an account, and a power-off drill and more safety checks come before anyone gets one."
  - "**Live at home for its owner only:** Talk, since 2026-12-22: join a group by invite, chat, and events with a live map, since 2026-12-28 also planned ahead; your own route at an earlier event stays on your phone, unless you share it. Messages are **not** end-to-end encrypted yet; that comes before the first release to others."
  - "**Decided, not built:** a web page for Warn (2026-12-06): a compiled web app inside Warn's own image, a server session so the browser holds no token, and a public 'nearby' view with rough positions only."
  - "**New, 2026-12-27:** three GPS modes in all three phone apps, Precise, Normal and Saver, after [one night's measurement](#what-one-night-cost-the-battery). [One ride](#one-ride-against-a-bike-computer) with Talk is measured, in Normal and in Precise; Saver is not measured, nor what the modes save. A dot in each phone app says whether it is connected."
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
Sign-up is switched off in the settings the login service is built from, so only I can make an account;
a test from outside is owed before anybody else is let in. V1.0's apps, their screenshots of 2026-10-09 and their bugs are kept on
[History](history.html#v10-apps-what-loc8-warn-and-talk-did); this page is about V2.0.

## What runs, what is built, what is designed (read 2026-12-28)

| App | State | What that means, 2026-12-28 |
|---|---|---|
| **Warn backend** | **live** at home | Since 2026-12-26 the phones reach it over HTTPS, at home and away, on the owner's own devices only, with a second step at sign-in. The old way in, plain HTTP on the home network, is closed since 2026-12-28; it answers the health checks alone. 2 to 4 replicas, on a three-instance database with a quorum rule for failover since 2026-12-03. Its latest signed build was pinned on 2026-12-28. It answered every request during the power-off drill of 2026-11-25. Its contract is fuzzed in CI |
| **Warn phone app** (Flutter) | **new** 2026-12-26, for its owner only | Written anew. It opens on a map, warns out loud with the phone locked, takes a report in two taps, and says when it does not warn. Its tests run on every change. On the first day a report made on one phone reached the other, locked, in 30 and 29 seconds, one time each way. On a drive and through a night, both phones got an answer every time they asked. Owed: hearing the same hazard again after driving far away and back, and seeing it say that it has stopped on a real phone; what one night cost the battery is [below](#what-one-night-cost-the-battery). It is on the owner's two phones and in no app store |
| **Pipe view** | **live** at home since 2026-12-01 | A read-only view of the CI line. It was the first timed *app in a day*: 6 h 24 min from start to live; the record is partial, because the owner's first use is recorded in words only. Updated through 2026-12-12: the train order on top, a section for what is not scheduled, a Now tab, cell times and failure reasons |
| **Loc8 core** | **live** at home since 2026-12-15, for its owner only | Merged on 2026-12-10 (five slices in one bundle), with three more slices after it: members, leaving and deleting a group, joining by code with the group owner's approval, trails and your own history (positions are kept 7 days). Its own kind gate is green and holds its merges; it caught a real bug before main (below). At home it runs as two copies on two machines: one was stopped while messages were flowing, and none was lost. Its database is in the weekly restore test. Since 2026-12-18 a group's owner can make others admins. Since 2026-12-28 a group shows each member's GPS mode, and one can suggest another; only the person changes it. In one test it kept sending from a phone in a pocket, mostly locked, on mobile data: 26 positions in 24 minutes, about 12 of them walking, none missing. Owed: a longer walk, and the same with the Android phone |
| **Loc8 phone app** | **in use**, by its owner only | On the owner's two phones, against the home site. There is no release path to anybody else. *Since 2026-12-13 (slice L1):* the app opens on a map, not on a list of groups. Your own dot comes from the phone's GPS while the app is open and is not sent unless you share with a group; groups start from a "Share with someone" sheet (make a group, or join with a code) |
| **Talk** | **live** at home since 2026-12-22, for its owner only | Join a group by invite, chat, see the members. Since 2026-12-26 also events with a live map: a member starts one, and who joins is seen by the group on the map until it ends. An event has a page of its own, with the map, its chat and who is on the map. When it is over, the page shows your own route, with distance, moving time and average speed. That route is kept [only on your phone](talk-privacy.html#what-the-first-version-does-today-2026-12-28). Since 2026-12-27 that route can be [shared as a file](talk-privacy.html#what-the-first-version-does-today-2026-12-28) with other apps. Since 2026-12-28 an event can also be planned ahead, with an invitation as a line in the group's chat, or have no end time, and its chat closes 24 hours after the end. The owner has tried the events on two phones and they work, on a ride and on a walk; sharing a route and a planned event are not tried yet, and one with more people is owed. Events that repeat, results for the whole group, and friends are not built. Messages and positions are not end-to-end encrypted yet: that design, on the open MLS standard, is recommended and not built, and it comes before the first release to others. Its public page: [Talk](talk.html) |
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

## A dot that says whether it works

An app that follows a position can stop, and nobody notices. It happened: installing a new version stopped Loc8 without a word, and positions were lost.
Since 2026-12-26 each of the three phone apps has a small dot in its top line:

| Dot | What it means |
|---|---|
| **Green**, full | Connected. In Loc8 also: your positions arrive, when you share. In Warn also: it will warn you |
| **Orange**, a ring | Connecting, or it works only in part |
| **Red**, with a bar | No connection, or the app does not do its job |

Each colour has its own shape, so nobody has to see the colour. A tap says in one sentence what it means. Warn's dot is a grey ring
when its warnings are turned off. The dot is as honest as the last answer, and no more: when the network goes
without a word, it can stay green for about half a minute.

## What one night cost the battery

**Measured (2026-12-27).** One Android phone, still and not charging, with Loc8 and Warn both on. In about six and a half hours the
battery went from 47 to 28 percent, about 3 percent an hour.

**What we learnt.** The phone's own count over 23 hours says that the GPS was on nearly all the time, also when the phone lay still, and
that it stood for about a third of the use. So the GPS is one third of the problem, not all of it. The other two thirds are not split up yet.
The two apps also keep the processor awake and ask the network about once a minute.

**What we changed.** Three modes, chosen by the person, in all three phone apps since 2026-12-27:

- **Precise:** the GPS never rests.
- **Normal:** the GPS rests after 5 minutes without movement, and the phone's motion sensor wakes it.
- **Saver:** it rests after 2 minutes. Warn then reads the GPS less often; Loc8 and Talk ask for rougher places, exact to about 100 m, so a place can be off.

**What a rest costs.** In Warn, in Normal and in Saver, the first warning after a rest can come late: we expect about 5 to 15 seconds, and at worst about 55.
On a fast road a warning can then be missed. That is an estimate, not measured. Precise has no such wake-up.

The GPS stays on as long as one app asks for it, so the hardest setting among the apps in use decides.

**What this does not show.** It is one phone and one night. The iPhone is not measured. How much the modes save is a guess until
the same night is measured again, and that number comes here, also if it is a poor one.

## One ride against a bike computer

**Measured (2026-12-27).** One hour by bike, 20 km, much of it in dense forest, with Talk on two phones and a bike computer recording on its own.

| Against the bike computer's line | Android phone, Normal | iPhone, Precise |
|---|---|---|
| Half of the places are within | 2.5 m | 3.8 m |
| 95 of 100 are within | 17 m | 27 m |
| Worst | 45 m | 75 m |
| Distance; the bike computer says 19.9 to 20.0 km | 19.5 km | 20.0 km |

**What it shows.** Three devices agree within a few metres, and Normal is enough for a ride. The iPhone also gave a few places 300 to 500 m off, for about five
seconds; four such places are left out of its numbers, and one of the Android phone's, and the app now leaves such jumps out of the route.

**What it does not show.** Which one is right: a bike computer has an error of its own under trees. It does not compare the phones or the modes either, because each
phone ran another mode, and it was one ride. The battery was not measured.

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
generator is gone, and no standing load runs on the new cluster (read 2026-12-13). Warn, Loc8, Talk and the pipe view live
in the new private repository; V1.0's Talk code stays in the old one.
