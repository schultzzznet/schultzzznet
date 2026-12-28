---
title: "Talk: groups that move together"
description: "Talk, a planned private messenger for groups that meet in the real world: a bike club, a running group, a family. Four examples, how it works, what it keeps private, and what exists today (a first version, used by its owner only)."
tldr_what: "Talk is a private messenger in the making for groups that do things together, such as a Monday cycling training. The group gets a chat, a live map during an event, and later a result page. A first version (invite, chat, events with a live map, your own route afterwards) runs for its owner only, and is not end-to-end encrypted yet."
tldr_why: "Every message and every position is meant to be end-to-end encrypted, so only the people in the group can read them, not even the people who run the server. It is designed for people in several groups at once, with recurring events."
tldr_use: "Read the four examples to see what the app is for, the privacy page for what it will keep, and the dated status lines for what exists. A pre-page for the app store listing: the support and privacy pages are linked below."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is (planned):** a private messenger for groups that meet in the real world. A group has events; an event can repeat every week; each time it happens, the group sees each other on a live map, and afterwards gets the results."
  - "**Status, 2026-12-28:** a first version runs at home, for its owner only: join by invite, chat, events with a live map, now or planned ahead, and your own route at an earlier event, kept on your phone unless you share it. Events that repeat, and results for the group, are not built. It is not end-to-end encrypted yet. This page describes the design, not an app you can install."
  - "**Privacy, as designed:** messages and positions are end-to-end encrypted; only members can read them; the track of a finished event is kept encrypted and each person can delete their own; sign-up is by invite only; there is a way to report a message and to download your data."
  - "**First slice (partly built):** group, event, occurrence, everyone included by default, tracking that starts by itself, and the live map. The test is simple: a second phone joins by QR or tap and the two see each other on the map, with no help."
  - "**Second slice (planned):** results and history for finished events. Three questions about it are still the owner's to settle, listed at the end."
---

# Talk: groups that move together

{% include tldr.html %}

{% include in-short.html %}

**Status, 2026-12-28: a first version, for its owner only.** It has groups, invites, chat, and an event that a member starts by hand or plans ahead. The event has a page of its own, with a live map of everyone who joins, its chat and the people in it. When it is over, the page shows your own route and nobody else's. Everything else below is the design. There is no Talk app that others can install, and no screenshots yet: the pictures on this page are
numbered slots, each saying what the real screenshot will show. This page was written before the app, on purpose, so what
the app promises is public and dated before anyone is asked to trust it.
The earlier version of Talk, which ran on the previous cluster, is described on [History](history.html#talk-a-messenger-with-a-live-event-mode);
it never had users and is not what this page describes.

## What Talk is for

Talk is for groups of people who do something together, in the real world, again and again: a cycling club that rides
on Monday evening, a running group with a long run on Saturday, a family on a hike. The group has a chat. When an event
is on, the app opens on a map where everyone in the group is a pin, and when it is over the group gets the results.
Messages and positions are private to the group: only its members can read them.

## Four examples

### 1. Old Boys, a cycling group: Monday Training

*Old Boys* is a cycling group, a made-up example. Its event *Monday Training* repeats every week, at the same time. Everyone in the group is
included. On Monday evening, at the start time, the app opens by itself on the map: each rider's pin moves, and anyone
can see who is ahead and who has stopped. At the end time the tracking stops by itself.

Afterwards the group sees a result page. For each rider it shows the distance, the moving time, the average speed and the top speed. The event page lists all past
Mondays side by side, so the group can see how this week compares with last week.

> **Screenshot slot 1.** *Caption: "Monday Training, live: everyone on one map."* Must show: the live map of Old Boys'
> Monday Training with four or five riders as coloured pins with short trails, a "live now" label with the time left, and
> one rider paused.
>
> **Screenshot slot 2.** *Caption: "The result, the same evening."* Must show: the result page of one Monday, with one row
> per rider and the columns distance, moving time, average speed and top speed.

### 2. Old Runners, a running group: the Saturday long run

*Old Runners* is a running group with the same shape and different numbers. Its event *Saturday Long Run* repeats weekly,
and mostly the same people take part. The result is shown in pace and distance, not in speed in kilometres an hour,
because that is how runners talk. The numbers come out the same way as for a bike: the phone works them out.

> **Screenshot slot 3.** *Caption: "A long run, in pace and distance."* Must show: the result page of one Saturday Long
> Run, one row per runner with distance, moving time and average pace, and the event page's list of earlier Saturdays
> behind it.

### 3. An ad-hoc ride: copy last Monday

Not every ride is on the calendar. Someone says on Wednesday: let us ride tomorrow instead. In the group, they tap *copy
the last one*, change the day, and go. Or they tap *start now*. Either way it is two taps from the group, and the people
from last time are included already.

> **Screenshot slot 4.** *Caption: "Two taps from the group."* Must show: the group page of Old Boys with the *Copy last
> Monday Training* and *Start now* buttons, and below them the next planned Monday.

### 4. One person, three groups

Many people are in several groups at once: one cycling group and two running groups, say, each with a few events of its
own. Talk has one home screen for all of them. It shows each group and its events, and a banner at the top says what is
live right now, so nobody has to open three groups to find out which of them is out on the road.

> **Screenshot slot 5.** *Caption: "All your groups, and what is live now."* Must show: the home screen of one person in
> three groups (one cycling, two running), a "live now" banner for Monday Training at the top, and the other groups'
> next events underneath.

## How it works, in words

- **Group.** A named set of people, such as *Old Boys*. It has a chat and an owner. Everything below belongs to a group.
- **Event.** A named thing a group does, such as *Monday Training*. It can repeat (a weekday, a time and a usual length),
  but repeating is an option and not a requirement: some events happen once.
- **Occurrence.** One time the event happens, such as this Monday. This is what goes live. An occurrence can also be made
  on the spot, by copying the last one or starting now.
- **Live.** While an occurrence is live, everyone in the group is included by default, and a member can leave out one
  occurrence. Tracking starts by itself for people who agreed once, for that group, to be tracked while an event is live.
  That is one question per group, not one per event. The app opens on the map, the home screen shows a "live now" banner, and
  tracking stops by itself at the end time.
- **Results.** When the occurrence is over, it becomes a historic event. Each member's track, distance, moving time,
  average speed and top speed are kept, the group sees a result page, and the event page lists every past occurrence
  and compares them. The phone of each member works out its own numbers. The server cannot, because it cannot read the
  positions at all.
- **Joining.** Scan a QR code or tap a link. There are no codes to type. The invite carries what the phone needs to join the
  encrypted group, so nobody has to set anything up.

> **Screenshot slot 6.** *Caption: "Scan, and you are in."* Must show: the join screen on a second phone just after
> scanning a group's QR code, with the group name, who invited, and the one question about tracking while an event is live.

## What it will keep private

Stated only as far as the design has settled it. The [privacy page](talk-privacy.html) goes further, and says what is not
settled.

- **End-to-end encrypted.** Messages and positions are encrypted on the phone and decrypted only on the phones of the
  group's members. The server stores and passes on what it cannot read.
- **The tracks of finished events** are kept encrypted in the group's history, readable only by its members. Each person can
  delete their own track.
- **Invite-only.** An account is made by joining through an invite. No phone number, no national identity number and no email address is asked for.
- **Report and export.** A member can report a message to the group's admins, and can block a person. A member can download
  their data from the app.
- **What the server still sees:** who is in which group, when messages are sent and how large they are, and that a
  position was sent. It does not see where anyone is.
- **Map pictures:** the first version gets them from our own server. For a release the provider is not chosen yet; see the [privacy notice](talk-privacy.html).

Questions, deletion and getting help: the [support page](talk-support.html).

## What exists today, and what is planned

| Date | What | State |
| --- | --- | --- |
| 2026-12-09 | The design: groups, events, occurrences, live tracking, results, end-to-end encryption | Written, in the private design pages. Not built. |
| 2026-12-18 | The first slice of the app and its server: join by invite, chat | Built. At home since 2026-12-22, for its owner only. Not end-to-end encrypted yet. No store listing, no way for others to try it. |
| 2026-12-26 | Events, part one: a member starts an event now, others join, and the group sees them on a live map until it ends | Built and at home, for its owner only. Not end-to-end encrypted yet. Tried by the owner with two phones on 2026-12-26 and 2026-12-27. |
| 2026-12-26 | The first piece of slice 2: your own route at an event that is over, with distance, moving time and average speed | Built, on the owner's phones. The route is kept [only on your phone](talk-privacy.html#what-the-first-version-does-today-2026-12-28). No top speed: the places are 25 to 100 m apart, by the GPS mode, and that is too few for a number to trust. [One ride is measured](apps.html#one-ride-against-a-bike-computer). |
| 2026-12-27 | Share my route: a route file for other apps, after a question that says what it shows | Built, on the owner's phones. No try of it on a phone is on record yet. |
| 2026-12-28 | Events planned ahead, with "Coming" and "Not today", an invitation as a line in the group's chat, events with no end time, and a chat that closes 24 hours after the end | Built, at home and on the owner's phones. Planning ahead is not tried on the phones yet. No push messages: a phone where the app was not opened since stays silent, and the app says so. |
| No date | **The rest of slice 1:** events that repeat, everyone included, tracking that starts by itself | Planned |
| After slice 1 has been used by people (no date) | **The rest of slice 2:** results for the whole group, and comparing events. Both wait for the encryption | Planned |
| After both, and the owner's go | First release, invite-only, in the phone app stores | Planned. Not a date. |

No date is promised. When something changes, a dated line goes here and in [Recently](index.html#recently).

## Three things still to settle (slice 2)

These are the owner's to decide. The recommendation is stated, and may change.

1. **How long are results kept?** Proposed: until the member or the group owner deletes them. The alternative is a fixed
   time, for example two years.
2. **Ranking or personal numbers?** Proposed: each member sees the group's results and their own numbers; a ranking of
   who was fastest is left for later.
3. **Do rides in the location-sharing app get the same history?** Proposed: yes. The data has the same shape, so it is built
   once and both apps use it.

## What this page is not

It is not a launch announcement and not a privacy policy in force: the [privacy page](talk-privacy.html) is a draft until
the app exists. No ratings, user counts or reviews are shown because there are none.
