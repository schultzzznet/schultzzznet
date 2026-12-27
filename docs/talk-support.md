---
title: "Talk: support"
description: "Help for Talk, a planned private group messenger: joining, tracking, deleting your data, losing a phone, and how to reach a person. Written before the app exists."
tldr_what: "The support page for Talk, a planned private messenger for groups. It says how joining, tracking and deleting will work, and where to ask for help. A first version is used by its owner only, so most answers are what is planned."
tldr_why: "An app store listing needs a support address from day one. This page is written before the app exists, and says plainly that it is planned, so nobody reads a promise as a feature."
tldr_use: "A place to find what to do when you cannot join, want to stop being tracked, want your data or want it gone. The same page is the support link of the app's store listing."
reread: 2026-12-27
body_read: 2026-12-27
summary:
  - "**Status, 2026-12-27:** a first version of Talk runs, for its owner only. The answers below describe how the app is designed to work. When it exists, each answer is re-read against the app and dated."
  - "**Contact:** email support@schultzzz.net for help; a problem with the site or a question can also go through the public forms named on the Customers' corner page. A security problem goes only to the private route that page names, never by this address."
  - "**What you can do yourself, as designed:** leave a group, leave out one event, stop tracking, delete your own track, report a message, block a person, download your data and delete your account, all inside the app."
  - "**Limits:** with end-to-end encryption we cannot read your messages, so we cannot recover them if you lose every phone without the recovery key, and we cannot see a report's text unless it is sent to us."
---

# Talk: support

{% include tldr.html %}

{% include in-short.html %}

**Status, 2026-12-27: a first version of Talk runs, for its owner only.** The answers below describe how the app is designed to work, so you can see
what to expect. They are not yet a description of an app you can install. See [the Talk page](talk.html).

## How to reach a person

- **Email:** support@schultzzz.net. Say which phone and which version of the app you use, and what you did. Never put a password,
  a recovery key or security details in an email.
- **A problem with this site, or a question:** the public forms linked from the [Customers' corner](customers.html).
- **A security problem:** only through the private route named in the Customers' corner. Do not use the email address for it.
- A message is read by a person. No answering time is promised, and none is claimed.

## Joining a group

- **You need an invite.** Talk is invite-only. Someone in the group shows you a QR code or sends you a link. Scan it or tap
  it; there are no codes to type.
- **It does not work?** Ask for a fresh invite: an invite can expire. Check that the app is up to date.
- **An account** is made by joining. No phone number, no national identity number and no email address is asked for.

## Tracking

- **When am I tracked?** Only when an event of a group is live, and only if you agreed once, for that group, to be tracked
  while an event is live. You can switch that off for the group at any time in the group's settings, or leave one
  occurrence out.
- **It stops by itself** at the end time of the occurrence.
- **Phone settings** control whether the app may use your location in the background. Talk asks for it with a plain
  explanation. You can use the chat without it.

## Your results and your track

*Today (2026-12-27):* the first version shows only your own route at an earlier event. It is kept on your phone, and *Delete my
route* on the event's page removes it. The rest of this section is the design.

- After an event, your track and numbers are kept in the group's encrypted history, which only the group's members can read.
- You can delete your own track from the result page. The group owner can delete a result of the group.
- How long results are kept is not final. Proposed: until you or the group owner delete them.

## Your data

- **Download my data:** in the app's settings. The file is made on your phone from what it can read, and it is only sent
  anywhere if you send it. The server's part of the file lists what it knows about you: your account, devices, group
  memberships, and the times and sizes of what you sent.
- **Delete my account:** in the app's settings. This removes what the server holds about you. Copies already on other
  members' phones stay on those phones, as with any end-to-end encrypted messenger.

## Reporting and blocking

- **Report a message:** press and hold it. The messages you pick are sent, decrypted from your phone, to the group's admins.
  In a chat with one other person, who has no admin, the report goes to the person who runs Talk.
- **Block a person:** from their profile. They cannot start a chat with you.
- Reports about unlawful or harmful content are answered; no answering time is promised until one is measured.

## Losing a phone

- Each phone has its own keys. A new phone joins by re-scanning an invite or by restoring from your recovery key, which you
  are asked to save when you start.
- **If you lose every phone and have no recovery key, the history cannot be read again.** We cannot help with that: we
  never had the key. This is the price of end-to-end encryption.

## Privacy

What is collected, and why: [the privacy page](talk-privacy.html), a draft until the app exists.
