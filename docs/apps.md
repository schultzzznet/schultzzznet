---
title: The apps
tldr_what: "The apps the platform carries today, for one user, the owner: Warn (road hazards, said out loud), Loc8 (location in invite-only groups), Talk (groups, chat and events with a live map) and the pipe view (a read-only view of the CI line). What runs, what is measured, what is stored and who can see it."
tldr_why: "Each app pushes a slice through every layer, and each state is written as it is: an app that only its owner uses is not called released, and none is called end-to-end encrypted before it is."
tldr_use: "A realistic small set of apps to test a platform with, a sign-in where the app never sees the password, honest battery and GPS measurements, and a support page that is built to see how an app runs and not what is in it."
reread: 2026-12-28
body_read: 2026-12-28
description: The apps on the new platform - hazard warnings, location sharing, messaging, a CI line view - what runs, what is measured, what is stored and who can see it, and what is only planned.
summary:
  - "**Live at home, for the owner only:** Warn, Loc8 and Talk, on two phones, at home and away, with a second step at sign-in. The pipe view, a page in the browser, since 2026-12-01."
  - "**Not encrypted end to end:** none of the three. Whoever runs the server can read Loc8's and Talk's messages and positions today. For Talk the encryption is planned, and it comes before the first release to others."
  - "**What is stored:** Loc8 deletes positions after 7 days. Warn's reports leave the map after 24 hours, but stay in the database with no end date yet. [Who can see what](#what-loc8-and-warn-store-and-who-can-see-it)."
  - "**One admin page** for the three apps is in the cluster and cannot be opened yet. It will show accounts, groups and counts, [never messages or places](#one-admin-page-and-what-it-cannot-see)."
  - "**Measured:** [one night](#what-one-night-cost-the-battery) with two apps cost about 3 percent of the battery an hour. On [one ride](#one-ride-against-a-bike-computer) half of the places were within 2.5 m on one phone and 3.8 m on the other. What the GPS modes save is not measured."
  - "**What they are not:** a product. None is in an app store, the Android builds are debug-signed, and nobody can sign up. V1.0's apps, screenshots and bugs are on [History](history.html#v10-apps-what-loc8-warn-and-talk-did)."
---
# The apps: the load the platform proves itself against

{% include tldr.html %}

{% include in-short.html %}

![Flutter](https://img.shields.io/badge/client-Flutter-02569B?logo=flutter&logoColor=white)
![Warn](https://img.shields.io/badge/Warn-live%2C%20owner%20only-2EA44F)
![Loc8](https://img.shields.io/badge/Loc8-live%2C%20owner%20only-2EA44F)
![Talk](https://img.shields.io/badge/Talk-live%2C%20owner%20only-2EA44F)
![Pipe view](https://img.shields.io/badge/pipe%20view-live%20since%202026--12--01-2EA44F)
![Warn web](https://img.shields.io/badge/Warn%20web%20page-decided%2C%20not%20built-lightgrey)

**Warn** says road hazards out loud. **Loc8** shares your location inside small groups you choose. **Talk** is for groups that
do things together: chat, and events with a live map. The **pipe view** shows the platform's own CI line in a browser.

The first three are phone apps for Android and iOS, each with a server on the platform. Together they use every layer:
sign-in, the way in, database, metrics, a signed image, a phone app.

**They are not a product.** None is in an app store, and the Android builds are signed with a debug key. Sign-up is switched
off in the settings the login service is built from, so only the owner can make an account; a test of that from outside is owed before
anybody else is let in. What it would take to offer one is on [SaaS](saas.html).

## What runs, 2026-12-28

| App | Since | What it does today | Owed |
|---|---|---|---|
| **Warn** | Server 2026-11-10, new phone app 2026-12-26 | Opens on a map, warns out loud with the phone locked, takes a report in two taps, and says when it does not warn | The same hazard heard again after driving far away and back; its "I have stopped" notice seen on a real phone |
| **Loc8** | 2026-12-15, away from home since 2026-12-17 | Your own dot on a map, groups you join by a code and a yes, live places, trails, your own history, a chat, admins per group, a pause. It keeps positions while there is no network, and reminds you when it has stopped | A longer walk, one with the Android phone in a pocket, and the reminder seen on a real phone |
| **Talk** | 2026-12-22 | Groups by invite, chat, events with a live map, planned ahead or with no end time, and your own route afterwards. More on [its own page](talk.html) | An event with more people; a planned event and a shared route tried on the phones |
| **Pipe view** | 2026-12-01 | The CI line, read only: the train order, what runs, times and reasons for a failure | The owner's first use is recorded in words only |
| **Warn's web page** | Decided 2026-12-06 | Not built, [below](#the-web-page-next-to-the-flutter-apps-decided-not-built) | All of it |

**All three phone apps** have a dot that says whether they work, three GPS modes and a version number that goes up with every
change a user would notice. In Loc8 a group sees each member's GPS mode since 2026-12-28, and can suggest another; only the
person changes it. No app gets anything new before its open checks on real phones are done or dropped (the owner's rule, 2026-12-28).

**What was seen working:**

- **Warn, 2026-12-26:** a report made on one phone reached the other, locked, in 30 and 29 seconds, one time each way. On a drive
  and through a night both phones got an answer every time they asked.
- **Warn's server, 2026-11-25:** it answered every request while a machine lost its power.
- **Loc8, 2026-12-15:** one of its two copies was stopped while messages were flowing, and none was lost.
- **Loc8, 2026-12-25:** an iPhone, mostly locked in a pocket on mobile data, sent 26 positions in 24 minutes, about 12 of them
  walking. None was missing.
- **Pipe view, 2026-12-01:** the first timed *app in a day*, 6 h 24 min from start to live.

**Where Loc8 starts.** V1.0's Loc8 opened on a map. V2.0's first build opened on a list of groups and showed nothing until one was
shared. Since 2026-12-13 the map comes first again. Your own dot is drawn on the phone and goes nowhere. Positions are sent only
when you turn sharing on for a group, and the map says who you share with.

**A bug caught before the merge (2026-12-10).** A position stored before sharing was turned on hid the later ones from the check
that says who arrived at a place. The test on a throwaway cluster found it, and that is why
[it runs before a merge and not after](how-we-work.html#why-the-kind-gate-stays-before-the-merge).

## What Loc8 and Warn store, and who can see it

Read on 2026-12-28 from the servers' own code. Talk has [a page of its own](talk-privacy.html).

**Neither is end-to-end encrypted.** Everything is encrypted on its way, but the server can read it, and so can the person who
runs it. Today that is the owner, who is also the only user.

| Loc8 stores | How long | Who sees it in the app |
|---|---|---|
| Your positions, with time and accuracy. No speed, no height. Only while you share with a group and are not paused | 7 days | The groups you share with: the newest one, and your trail of the last 24 hours at most, never from before you turned sharing on. You see your own 7 days |
| Arrivals at a group's places, and departures | 7 days | The group |
| Messages | Until you delete your account or the group is deleted. No limit yet | The group |
| Your name, your groups, a group's places, your present GPS mode | Until you change or delete them | Your groups |

**Deleting your account** in Loc8 deletes your messages, positions, arrivals and the groups you own, for everyone in them. An empty,
blocked row stays so that nobody can use the account again. The sign-in itself is not deleted by the app yet; that is owed before anybody else gets an account.

| Warn stores | How long | Who sees it in the app |
|---|---|---|
| A report: the kind of hazard, the place, the time, votes, and your sign-in name | On the map for 24 hours. **Known gap:** the row stays in the database after that, with no end date yet | Everyone signed in sees the hazard. **Known gap:** the reporter's name is not yet kept from other signed-in users |
| The server's log: your sign-in name, when you make or delete a report and when you delete your account | 7 days | Nobody in the app. The person who runs the server can read it |
| Where you are | Not stored and not logged | Nobody. The phone asks for warnings from a place rounded to about 1 km, and works out the distance itself |

**Deleting your account** in Warn deletes the sign-in and takes your name off your reports. The reports stay, without a name.
The log above still has it for up to 7 days, and the backups for longer.

**Backups keep what is deleted for longer.** There are three copies, and the third lies outside the house.

- **Loc8:** the first two copies keep it for about 7 more days, the second one since 2026-12-28.
- **Warn and the sign-in service:** the first copy keeps 30 days. The second has no end date yet, so the third has none either.
- **The third copy** lies at a cloud storage provider since 2026-11-17 and is refreshed every hour from the second. What the second copy deletes goes
  from the third within minutes, and then lies in the provider's bin, which empties itself after about 30 days. **We do not encrypt the files before
  they go there, so the provider could read them.** That is accepted for now, while the owner is the only user. No restore from this copy has been tried.

So what you delete in Loc8 is out of the app at once or by the limits above, out of the first two copies about a week later, and out of the bin about
30 days after that.

## One admin page, and what it cannot see

A person who calls for help should get an answer without anybody reading their messages. So there is one page for Loc8, Talk and Warn. It
runs in the cluster since 2026-12-28 and **cannot be opened yet**; it is switched on step by step. It will be reachable from the
owner's own devices only, never from the internet. Only the owner will have a role.

| It will show | It will never show, to anybody |
|---|---|
| How each app runs: calls, errors, counts | Messages |
| Accounts: the sign-in name, since when, connected or not. With a reason, also a person's groups | Positions, routes and places |
| Groups: how many members and how many share. With a reason, also who they are | The names of groups, events and places |
| Events in Talk: when they are, and how many said yes. With a reason, also who said yes or "Not today" | Who said "Coming" to an event |
| Settings the server knows, such as a pause | Who reported a hazard |

- **A reason first.** To look at a person, the admin will have to pick a reason. The look will go into a log before the answer comes. Nobody will be able to
  change a line of it from the page, and lines will be kept for a year.
- **It will also act:** delete an account or a group, end an event, take a hazard off the map. Before a change it will say what will happen, and want a new reason.
- **The database will refuse the rest.** The page's answers will be read with a role that may open the listed columns and no others. The
  rule will have no switch, not even for the owner.

**This is a rule we keep, not yet a lock.** The page will have no way to a message, but whoever runs the server and its database still has one,
until there is encryption. When it comes there will be no back door: no master key, no recovery key in our hands, no hidden member of a group.

**Not there yet:** a place in each app where you can read who looked at you, and why. It comes before anybody else gets an account.

## A dot that says whether it works

An app that follows a position can stop, and nobody notices. It happened: installing a new version stopped Loc8 without a word, and positions were lost.
Since 2026-12-26 each of the three phone apps has a small dot in its top line:

| Dot | What it means |
|---|---|
| **Green**, full | Connected. In Loc8 also: your positions arrive, when you share. In Warn also: it will warn you |
| **Orange**, a ring | Connecting, or it works only in part |
| **Red**, with a bar | No connection, or the app does not do its job |

Each colour has its own shape, so nobody has to see the colour. A tap says in one sentence what it means. Warn's dot is a grey ring
when its warnings are turned off. When the network goes without a word, the dot can stay green for about half a minute.

## What one night cost the battery

**Measured (2026-12-27).** One Android phone, still and not charging, with Loc8 and Warn both on. In about six and a half hours the
battery went from 47 to 28 percent, about 3 percent an hour.

**What we learnt.** By the phone's own count the GPS was on nearly all the time, also when the phone lay still, and it stood for about
a third of the use. The other two thirds are not split up yet. The two apps also keep the processor awake and ask the network about once a minute.

**What we changed.** Three modes, chosen by the person, in all three phone apps since 2026-12-27:

- **Precise:** the GPS never rests.
- **Normal:** the GPS rests after 5 minutes without movement, and the phone's motion sensor wakes it.
- **Saver:** it rests after 2 minutes. Warn then reads the GPS less often; Loc8 and Talk ask for rougher places, exact to about 100 m.

The GPS stays on as long as one app asks for it, so the hardest setting among the apps in use decides.

**What a rest costs.** In Normal and Saver, Warn's first warning after a rest can come late: we expect about 5 to 15 seconds, and at worst
about 55. On a fast road a warning can then be missed. That is an estimate, not measured. Precise has no such wake-up.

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

**What it shows.** Three devices agree within a few metres, and Normal is enough for a ride. The iPhone also gave four places 300 to 500 m
off, within about five seconds. They are left out of its numbers, as is one of the Android phone's, and the app now leaves such jumps out of the route.

**What it does not show.** Which one is right: a bike computer has an error of its own under trees. It does not compare the phones or the
modes, because each phone ran another mode, and it was one ride. The battery was not measured.

## The web page next to the Flutter apps (decided, not built)

Decided on 2026-12-06: Warn gets a page in the browser, beside its phone app. Nothing is built, and it has no date. It comes after the work
that is open on the phone apps.

- **Part of Warn itself.** Written in React and TypeScript, and served from Warn's own image. No new service to run.
- **The browser holds no token.** Sign-in happens on the server, and the browser keeps only a session cookie.
- **An open "nearby" view for anyone.** Hazards are snapped to a 100 m grid, with no reporter, no description and no ids. The place you ask
  about is snapped to 1 km and never stored.

## How they sign in

No app has a password field. The three phone apps work the same way:

- **Hosted login.** The app opens the login service's own page in the system browser and gets a code back (OAuth 2.0
  authorisation code with PKCE). **The app never sees your password.** A second step is asked for since the apps can be used away from home.
- **Tokens stay in the phone's own safe** (iOS Keychain, Android Keystore). How long they last is not written down for V2.0 yet.
- **One refresh at a time.** Many failing requests start a single refresh, and each is tried once more when it succeeds.
- **Only a rejected refresh token signs you out.** V1.0 had this wrong; how it was found is
  [lesson 12](lessons.html#12-the-bug-that-signed-people-out-and-the-wrong-diagnosis-that-explained-it).

## Known gaps

- **No end-to-end encryption** in any of the three. Planned for Talk first.
- **Warn's votes** are not tied to an account, so a count cannot be trusted yet.
- **Loc8's alerts** for arrivals reach an iPhone only while the app is open.
- **Warn's reporter name** is not yet kept from other signed-in users, and it stands in the server's log for 7 days. It must be gone from other people's phones
  and from the log before anybody else gets an account.
- **Deleted data in backups** has no end date for Warn and the sign-in service.
- **The backup copy outside the house** is not encrypted by us, which is accepted for now, and nobody has restored from it.
- **Nobody but the owner has used any of them,** so nothing here says that they are useful to somebody else.

## Where this fits

The apps sit beside the robots, the embedded image and the printed parts on [Applications of the platform](applications.html). They run on
[the platform](platform.html), and they are why its failovers and restores matter: something real depends on them.
