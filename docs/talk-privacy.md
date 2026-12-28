---
title: "Talk: privacy"
description: "Draft privacy notice for Talk, a private group messenger in the making: what the server can read today, what it will no longer read after the planned encryption, how long data is kept, and how to delete it. Not in force; only its owner uses Talk."
tldr_what: "What Talk collects, who can read it, how long it is kept and how it is deleted: today, and after the planned encryption. It is a draft and not in force. Only the owner of Talk uses it so far."
tldr_why: "Today the server can read messages and positions, because the end-to-end encryption is planned and not built. The page puts today beside the plan, and names what is not solved, so that nobody takes a promise for a fact."
tldr_use: "Check what a group messenger with a live map knows about you before you are asked to join one. When the app is released, the final notice will stand here."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**Status, 2026-12-28:** a draft, not in force. One user, the owner. It has had no legal read, and will before the app is released."
  - "**Readable by the server today:** messages, positions during an event, names, and who is in which group. The provider that holds our third backup copy could read them there too. After the planned encryption: no longer messages, positions or the names of groups and events."
  - "**Kept today:** positions 7 days, messages up to 30 days. Our two backups keep both about 8 days longer, and the bin of the copy outside the house about 30 days after that. Events stay until the group is deleted."
  - "**Not collected:** no phone number, no email address, no national identity number, no advertising identifier. Nothing is sold, and nobody is tracked across other apps."
  - "**Known gaps:** the login name outlives a deleted account until the owner removes it, and it stays in the backups with no end date."
---

# Talk: privacy

{% include tldr.html %}

{% include in-short.html %}

**A draft, not in force.** Only the owner uses Talk. Nobody else gets it before the encryption is built and the final notice has had a legal read.

## Who can read what

"The server" also means the person who runs it. The backups are a second way in: the provider that holds the third copy could read it
([how long it is kept](#how-long-it-is-kept)).

| What | Today | After the planned encryption |
| --- | --- | --- |
| Your messages | Your group **and the server** | Your group only |
| Your position during an event | Your group **and the server** | Your group only. The server will see that one was sent, not where |
| Names of groups and events, and the name you show | Your group **and the server** | Your group only |
| Your login name, your groups and your role in them | The server | The server |
| When events are, and who said yes, "Coming" or "Not today" | Your group and the server | The same |
| When a message is sent, and how large it is | Your group sees when; the server sees both | The same |
| Your route at an event that is over | You, on your phone. **The server has the places it was sent** | The group's results are planned. You will be able to delete your own |

**The encryption will not protect everything.** A phone that is unlocked, lost or infected shows what is on it. A member of a group can always copy what they see.

## What the first version does today (2026-12-28)

Read from the app's and the server's own code.

### Your position

- It is sent only while an event is on, after you said yes for that group, and after you opened the app during the event: about once a minute, and more often
  when you move, also with the phone locked.
- The group sees only your newest place, and only until the event ends.
- An event can have no end time. Then it goes on, and your position with it, until you say "Not me today" or somebody ends it. The app asks you every 4 hours.

### Your route

- It is kept on your phone, in an encrypted file. The app never sends the route itself.
- **Share my route** makes a file for another app, only when you ask. It says first that the file shows where you were and when, also where you started and ended.
  It holds the event's name and date and your own places, nobody else's. Talk deletes its own copy within about 10 minutes, or when it is next opened. What the
  other app does with the file is up to that app.

### Other things

- **The app's version** and the kind of phone (iPhone or Android) are sent with each call, to count which versions are in use.
- **Network addresses** of connections can be in the logs. The cluster keeps its logs 7 days. How long the entrance keeps its own is not written down yet.
- **Map pictures** come from our own server. Who provides them for a release is not decided.
- **Messages on your phone** are kept there in the same encrypted file as your route.

## How long it is kept

This is today. The times after the encryption are not decided.

| What | On the server | Gone sooner when |
| --- | --- | --- |
| Positions | 7 days | You say "Not me today" (that event), take your yes back, leave the group, or delete your account; the group is deleted |
| Messages | Up to 30 days | You delete the message or your account; the group is deleted |
| Invites | Up to 30 days | A new one replaces it |
| Events: name, times, who planned, started or ended them | Until the group is deleted | |
| Your answers to events | Until you leave the group or delete your account | You take your yes back. A "Not today" that you take back stays, with the time |
| The cluster's logs | 7 days. Talk writes no message text and no names into them | |

- **When you delete a message,** its text goes at once. That you sent one, and when, stays until the 30 days are over.
- **On your phone,** your route and the messages go when you leave the group or are taken out of it, sign out, or delete your account, and when the group is
  deleted. You can also delete one route. That does not delete the positions the server still has.
- **Backups keep what is deleted for longer:** up to 7 days in the first copy and about 8 in the second. If the second copy has to be built again, it can once
  be about 15 days. Until 2026-12-28 the second copy had no end date.
- **A third copy lies outside the house,** at a cloud storage provider, since 2026-11-17. It is refreshed every hour from the second copy. What the second copy
  deletes goes from the third within minutes, and then lies in the provider's bin, which empties itself after about 30 days. **We do not encrypt the files
  before they go there, so the provider could read them.** That is accepted for now, while the owner is the only user. No restore from this copy has been tried.
- **Together:** what you delete is out of the app at once or by the limits above, out of the first two copies about a week later, and out of the bin about
  30 days after that.
- **A restore test** runs weekly for every database. Talk's joined on 2026-12-28 and passed its first run, started by hand, with almost no data in it.

## Deleting your account

You do it in the app. Your name, your messages, your positions, your answers and the groups you own go from the server. These things stay:

- **Your account's number,** without your name, with when it was made and deleted. It also stays on events you started or ended in other people's groups, until
  that group is deleted.
- **What is on other people's phones.** We cannot reach into them.
- **Known gap: your login name** stays with the sign-in service until the owner removes it by hand. That must be solved before anybody else uses Talk.
- **Known gap: the sign-in service's backups** have no end date in the second and the third copy, so a login name stays in them. How they get an end is not decided.

## The admin page

One page for the three phone apps, for support. It runs since 2026-12-28 and **cannot be opened yet**. It is not on the internet and will not be.

- **It will show** accounts by login name, how many people are in a group, when events are, how many said yes, settings, and counts of how the app runs.
- **With a reason, it will also show** who is in a group, which groups a person is in, and who said yes or "Not today". It will not show who said "Coming".
- **It will never show** messages, positions, routes, places, or the names of groups and events. The part of the server that answers it will not be allowed to read
  them.
- **Every look at a person** will need a reason and leave a line in a log. A line cannot be changed on the page, and is kept for a year. Only the owner will have a role.
- **Nobody can switch this rule off.** But it is a rule for the page. Until the encryption is built, whoever runs the server can still read its database.
- **There will be no back door** in the encryption when it is built: no master key, no recovery key held by us, no hidden member in a group.

## Not built yet

Reporting a message, blocking a person and downloading your data are planned for the first release. Whether a group will see who was fastest is not decided.

## Contact

support@schultzzz.net, or see [Talk support](talk-support.html). A security problem goes through the private route in the
[Customers' corner](customers.html).
