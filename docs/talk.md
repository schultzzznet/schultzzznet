---
title: "Talk: groups that move together"
description: "Talk, a private messenger in the making for groups that meet in the real world: a bike club, a running group, a family. What it is for, what works today for its owner only, and what the server can read today and after the planned encryption."
tldr_what: "Talk is a messenger in the making for groups that do things together, such as a bike club or a family on a hike. A group has a chat and events, and during an event a live map shows who is where. It runs for one person so far, its owner, and nobody else can get it."
tldr_why: "The aim is that only the people in a group can read its messages and see its positions, not even the person who runs the server. That encryption is planned and not built: today the server can read both. This page says which is which."
tldr_use: "See what the app is for, what works today, and what must be done before anybody else gets it. What it keeps, and for how long, is on the privacy page."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**What it is:** groups, a chat, and events with a live map. When an event is over, you see your own route."
  - "**Who has it, 2026-12-28:** its owner, on two phones, at home and away. It is in no app store."
  - "**What the server can read today:** messages and positions. Talk is not end-to-end encrypted yet."
  - "**What is planned:** end-to-end encryption first. Then the server will no longer be able to read messages, positions or names of groups and events. Nobody else gets Talk before that."
  - "**Not built:** events that repeat, results for the whole group, chats with one person."
---

# Talk: groups that move together

{% include tldr.html %}

{% include in-short.html %}

## What Talk is for

Some groups do things together, again and again: they ride, run or hike. Talk gives such a group one chat, and a map for the time they are out.
Someone starts an event. Who joins it is a dot on the group's map until the event ends.

## Who can read it

- **Today: the group, and the server.** Messages and positions are encrypted on their way, but the server can read them, and so can the person who runs it.
- **After the planned encryption: the group only.** The server will pass on what it cannot read. It will still see who is in which group, when events
  are, and when something is sent.

Until that is built, only the owner uses Talk. [The privacy page](talk-privacy.html) has the full list, and how long everything is kept.

## What works today (2026-12-28)

For the owner, on two phones:

| Since | What |
| --- | --- |
| 2026-12-22 | **Groups and chat.** You join by scanning a QR code or opening a link. Three pages: Now, Groups and Chats. Chats is still empty: a chat with one person is not built. |
| 2026-12-26 | **Events with a live map.** A member starts one, and others join it. The event has its own page with the map, its chat and the people in it. Tried by the owner with two phones. |
| 2026-12-26 | **Your own route** at an event that is over, with distance, moving time and average speed. It is kept [on your phone](talk-privacy.html#what-the-first-version-does-today-2026-12-28). There is no top speed: the places are 25 to 100 m apart, too few for a number to trust. [One ride is measured](apps.html#one-ride-against-a-bike-computer). |
| 2026-12-27 | **Share my route,** as a file for another app. No try on a phone is on record yet. |
| 2026-12-28 | **Events planned ahead,** with "Coming" and "Not today" and an invitation as a line in the group's chat. **Events with no end time.** An event's chat closes 24 hours after the end. Planning ahead is not tried on the phones yet. |

**No push messages,** decided on 2026-12-27. A phone where Talk was not opened since an event was planned stays silent, and the app says so.

**An admin page** for the three phone apps runs since 2026-12-28 and cannot be opened yet. It will show how the app runs, never what people write or where they
are. [Its limits](talk-privacy.html#the-admin-page).

## What is planned

No dates are promised. When something changes, a line goes here and in [Recently](index.html#recently).

1. **End-to-end encryption.** It comes before anybody else gets the app.
2. **Events that repeat,** such as every Monday. Everyone in the group will be included, and can leave one out. The aim is tracking that starts by itself for
   those who said yes to it once.
3. **Results for the whole group,** and one event compared with the last. They wait for the encryption.
4. **A first release,** by invite only, in the app stores, after a legal read and the owner's go.

**Not settled:** how long results are kept, whether a group sees who was fastest, and whether trips in Loc8, the location-sharing app, get the same history.

## Four examples of where it is going

The groups are made up. What is not in the table above is not built.

- **A cycling group with a fixed evening.** The event will repeat every week. During the ride everyone will see who is ahead and who has stopped. Afterwards each
  rider's distance, moving time and average speed will stand beside last week's.
- **A running group.** The same, with pace in place of speed, because that is how runners talk.
- **An event nobody planned.** "Let us go tomorrow instead": copy the last one, change the day, done. Starting one on the spot works today.
- **One person in three groups.** One page shows what is on right now in all of them. That page works today.

There are no screenshots, ratings or user counts yet. An earlier Talk ran on the previous cluster and never had users; it is described on
[History](history.html#talk-a-messenger-with-a-live-event-mode).

Help: the [support page](talk-support.html).
