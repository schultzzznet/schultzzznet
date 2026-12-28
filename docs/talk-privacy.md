---
title: "Talk: privacy"
description: "Draft privacy notice for Talk, a planned private group messenger: what is collected, why, who can read it, how long it is kept, and how to delete it. Not in force until the app is released."
tldr_what: "The draft privacy notice for Talk, a planned private messenger for groups: what it collects, why, who can read it, how long it is kept and how to delete it. It is a draft until the app is released; a first version is used by its owner only."
tldr_why: "Messages and positions are designed to be end-to-end encrypted, so the server holds what it cannot read. The notice lists what the server can still see, and what is not decided, instead of claiming more than the design does."
tldr_use: "Check what a group messenger with live location collects before you are asked to join one. The same page is the privacy link of the app's store listing, once the app exists."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**Status, 2026-12-28:** a draft, not in force. A first version of Talk runs for its owner only since 2026-12-22, and it is not end-to-end encrypted yet, so the notice describes the design; [what that version does](#what-the-first-version-does-today-2026-12-28) has its own section. It has had no legal read yet, and will before the app is released."
  - "**Collected, as designed:** your chosen name, your devices and their keys, which groups you are in, when and how large your messages are, and, if you agree, your position during live events. Positions and messages are encrypted; the server cannot read them."
  - "**Not collected:** no phone number, no email address, no national identity number, no advertising identifier, and no tracking across other apps or sites. Nothing is sold."
  - "**Kept:** your account until you delete it; a position for a short time while the event runs; a finished track in the group's encrypted history until you or the group owner delete it (proposed, not final)."
  - "**Your choices:** leave out one event, stop tracking, delete your track, download your data, delete your account."
---

# Talk: privacy

{% include tldr.html %}

{% include in-short.html %}

**Draft of 2026-12-09, not in force.** *Update 2026-12-28:* a first version of Talk runs, for its owner only. It is not end-to-end encrypted yet, so it does not do what this notice promises, and nobody else gets it before it does. What it does today is [written below](#what-the-first-version-does-today-2026-12-28). This is the notice we intend to publish, written first so it
can be read and criticised before the app exists. It has not had a legal read, and it will before the app is released. It says
what the design does; it does not claim more.

## The short version

- Messages and positions are end-to-end encrypted. Only the people in the group can read them. The server holds what it cannot read.
- Your position is shared only while an event of a group is live, only if you agreed to that for the group, and only with the
  group.
- No phone number, no email address, no national identity number. No advertising. No selling of anything.

## What is collected, and why

| What | Why | Who can read it |
| --- | --- | --- |
| A chosen name and the invite you joined with | To make your account and sign you in | The server; the people in your groups see your name |
| Your devices, with their public keys and, for notifications, a push address | To deliver messages to the right phone | The server |
| Which groups you are in, and your role | To deliver, and to check who may change a group | The server |
| When a message is sent, and how large it is | To deliver it | The server |
| Messages, reactions, names and descriptions of groups and events | The app's purpose | Members of the group only. Encrypted: the server cannot read them |
| Your position while an event is live | The live map | Members of the group only. Encrypted: the server sees that one was sent, not where |
| Your track and numbers after an event | The result page and history | Members of the group only. Encrypted, and you can delete your own |
| A report you make | Moderation | The group's admins, or the person who runs Talk if there are none |
| Network addresses of connections | Running the service | The people who run it. Logs keep no message contents and are kept for days, not months |

**Location:** collected only with your permission, only while an event is live, and for the app's function. It is linked to
your account, because the group has to see whose pin is whose. It is not used to track you across other apps or sites and
is not shared with advertisers.

## What the server cannot do

It cannot read what anyone writes, where anyone is or was, the name of a group or an event, or the speeds and distances in a
result. Anyone who asks the people who run Talk for that data can be given only what is listed above as readable by the server.

## How long it is kept

- **Your account:** until you delete it.
- **Messages in transit** are deleted from the server after a short time once delivered. The exact time is not set yet.
- **A position:** the design has deleted positions after 7 days. Finished tracks move into the group's encrypted history.
- **A finished track and its numbers:** proposed, until you or the group owner delete them. Not final.
- **Invites:** about 30 days.

## Your choices

- Leave out one occurrence, or turn off "track me while an event is live" for a group.
- Delete your own track.
- Block and report.
- **Download my data**, in the app.
- **Delete my account**, in the app. The server's copy is removed. Copies already on other members' phones stay on those phones; we
  cannot reach into someone else's phone.

## What the first version does today (2026-12-28)

Read from the app's and the server's own code. Only the owner uses this version. It differs from the notice above:

- **Not end-to-end encrypted.** Messages and positions are encrypted on their way, but the server can read them, and so can the person who runs it.
- **Your position** is sent only while an event is on, after you said yes for that group, and after you opened the app during the event:
  about once a minute, and more often when you move. The group sees only your newest one, and only until the event ends. An event can have no end time. It then goes on, and your position with it, until you say "Not me today" or somebody ends it; the app asks you about it every 4 hours. The
  server deletes positions after 7 days. It deletes them at once when you say "Not me today" (those of that event), take your yes back, leave the
  group or are taken out of it, or delete your account, and when the group is deleted.
- **Backups keep what is deleted for longer.** The first backup copy keeps deleted positions and messages up to 7 days longer. **Known gap:** a second backup copy is
  not cleaned up by itself, so deleted data can stay there with no end date, also after you delete your account. How that copy gets an end is not decided yet.
- **Your own route at an event** is kept on your phone, in an encrypted file whose key does not leave the phone. The app never sends the route, and nobody
  else can open it in the app. But the places along it are also sent one by one for the live map, when there is a network, so the server and its backups have those too, as said above.
- **Share my route** makes a file of it for another app, only when you ask, and it says first that the file shows where you were and when, also where you started and ended.
  The file holds the event's name and date, and your own places with their times. It holds nobody else's places, and Talk adds no name of a person; the event's name goes in as it was written. The app deletes its own copy within about 10 minutes, or when it is next opened. What the other app does with the file is up to that app.
- **The route goes** when you delete it, leave the group or are taken out of it, sign out or delete your account, and when the group is deleted. It does not move to a new
  phone. Deleting it on the phone does not delete the positions the server still has; those go as said above.
- **About events,** the server keeps the name, who started or planned one, when it began and ended, who ended it early, when it was called off, when its invitation goes out, and who said yes, "Coming" or "Not today", and when. There is no time
  limit yet: it goes when the group is deleted. Your own yes goes when you take it back, and all three answers go when you leave the group or delete your account. A "Not today" that you take back stays, with the time you took it back. If you delete your account, the events you started or ended in other people's groups keep your account's number, without your name, until the group is deleted.
- **Messages** stay on the server for up to 30 days, less if the message, your account or the group is deleted. The backups named above hold them too. Your phone keeps its own copy, in the same encrypted file.
- **The app's version** and the kind of phone (iPhone or Android) are sent with each call, to count which versions are in use.
- **Map pictures** come from our own server.

## What encryption does not protect

A phone that is unlocked, lost or infected shows what is on it. A member of a group can copy or screenshot what they see. And
the server still sees who is in which group and when messages are sent.

## Not decided yet

Who provides the map pictures for a release, and so what that provider can see about the area you look at; the exact retention times; and
whether a ranking of members is shown. The page will say before release.

## Contact

support@schultzzz.net, or see [Talk support](talk-support.html). A security problem goes through the private route in the
[Customers' corner](customers.html).
