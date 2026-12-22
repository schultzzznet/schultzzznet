---
title: "SaaS: a service for others, one day"
tldr_what: "What it would take to turn an app on this platform into a paid online service (SaaS) that strangers can sign up for: what is ready, what is weak, what is missing, and the order the work would go in. It is a goal with a plan. No such service exists."
tldr_why: "The platform graded itself for it from its own files: building and shipping software is strong, but nearly every gap is in running it for strangers who pay. The home lab is where it would be built, and never where customers would run."
tldr_use: "A checklist for anyone who can build and ship an app and wonders how far that is from selling it as a service: thirteen needs with an honest grade each, three places to run it, and six steps in order."
reread: 2026-12-22
body_read: 2026-12-22
summary:
  - "**What it is:** a goal since 2026-12-22, next to the [apps](apps.html). Nothing is built for it, nothing is for sale, and no app has been picked."
  - "**The finding (2026-12-21):** the factory is fit, the site is not. Building, checking, signing and shipping is strong; running it for strangers who pay is where the gaps are."
  - "**Decided:** paying customers would run in the cloud, never from the home lab. Home is where it is built and tried."
  - "**Clients:** phones are furthest along; none of the phone apps has a web client today. The next new app gets a web version from the start."
  - "**Not shown:** how far it scales, that it runs in a cloud, or that anyone would pay."
---

# SaaS: a service for others, one day

{% include tldr.html %}

{% include in-short.html %}

**SaaS** (software as a service) here means: strangers sign up, pay, keep their data with us, and expect it to work.
The [apps](apps.html) are what the platform carries today, for their owner. This page is the other half of the idea:
what the same platform would need before one of them, or a new one, could be offered to others.

## The idea, side by side

| At home | In the cloud |
|---|---|
| The lab: new things are tried here first | Where paying customers' apps and data would run |
| The build line: every change is built, tested, scanned and signed here | The same signed builds, from the same source |
| The owner's own use, and later a few test users, for free | Uptime that one house cannot promise |

The platform was designed with a visible line between its core and the site it runs on, so that a second site
is an added folder and not a rewrite. That is the design. It has **not been proven**: no part of this platform has run on a managed
cloud cluster yet.

## How fit is it? Thirteen needs, graded

Our own grades, read from our own files on 2026-12-21. No outside tool or person has judged them.

| Need | Grade | Why |
|---|---|---|
| Ship changes fast and safely | **Strong** | Signed builds, a trial run on a throwaway cluster before the merge, risk tiers, a daily scan ([Delivery chain](platform.html)) |
| Keep data safe | **Good** | A replicated database, nightly backups, restore drills ([High availability](reliability.html)) |
| Watch it | **Good** | Metrics, logs, alerts, and an [AI that reads them](aiops.html). No public status page for a service |
| Phone clients | **Good** for testers | Android and iOS from one template. Nothing in an app store |
| Sign-in | **Good** for us | One login service. Sign-up and password reset are untested with strangers |
| Keep customers apart | **Partly** | Groups keep their members apart. There is no "customer" with its own limits and its own export |
| Run somewhere else | **Designed, not proven** | The cloud test has never run |
| Scale | **Unknown** | One load test, on a busy machine, which we do not trust. Automatic scaling has never been seen working under load |
| Stay up | **Weak** for customers | One house. 14 single points of failure are open, 7 of them on an app's path ([Known issues](customers.html)) |
| Web clients | **Missing** | None of the phone apps has one. One web page is decided, not built |
| A public front door | **Missing** | Only the owner's own devices get in, on purpose |
| Money | **Missing** | No price, no billing, no company behind it |
| Law, trust and support | **Missing**, but written down | 17 launch gates (terms, privacy, export and deletion, support and more). None is checked. One person, and nobody else on call |

The pattern is the finding: what a build line can solve is solved, and what takes customers, money or a second
person is not.

## Where would it run?

| Way | Good | Bad |
|---|---|---|
| At home | Costs almost nothing; it exists | Strangers would have to trust one house: one power feed, one line |
| **In the cloud, with home as the lab** (chosen) | Real uptime, room to grow, the reason the site line was designed | A monthly bill; not proven yet |
| Both at once | Control at home, reach in the cloud | Two sites to run for one person |

**Decided on 2026-12-22:** paying customers run in the cloud, never from the home lab, and it is built here. Friends
and test users at home, for free, come first.

## Phone, web or installed app?

"Should it have a web version?" turned out to have a different answer for each app. Asking what the app promises was more useful
than asking which client is easiest.

| App | On a computer | Why |
|---|---|---|
| Location sharing | No web version of the app. A small web page for whoever runs the service, with counts only and never a position | It lives on a phone: the phone is what has the position |
| Private chat | An installed, signed app linked to the phone, with its own keys. Web for administration only | It is to be end-to-end encrypted, and a web page is fetched from the server at each visit. A hacked server could send a page that reads the messages |
| The next new app | A web version from the start | On a computer, a web page is often the first thing a customer sees |

All three are decisions of 2026-12-22, none is built, and the chat app is
[not end-to-end encrypted yet](talk.html).

## Six steps, in order

1. **The chat app at home,** for the owner's own accounts. Under way.
2. **The first outside users, at home, for free:** a front door, a way to sign up, a button for wishes and bugs, and the
   launch gates that apply to free users.
3. **A web client** for the app that would become the service.
4. **Know the scale:** a load test we trust, automatic scaling seen working, and the single points on the app's path fixed.
5. **The cloud test:** one app with its database on a managed cluster, from the same commit, timed.
6. **Money and law:** the remaining launch gates, then billing.

Steps 2 to 6 have not started.

## What this page does not claim

- **That there is a product.** Which app, and whether anyone wants it, is a [product question](product.html) and comes
  before all of this. The platform waits for the right app; it does not hunt for one.
- **What it would cost.** No cloud price has been looked up.
- **When.** There is no date.
