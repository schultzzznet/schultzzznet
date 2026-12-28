---
title: Product practice
tldr_what: "How we decide what is worth building before we build it. Every app feature answers four risks (value, usability, feasibility, viability) and is built in thin slices, tried on a real phone."
tldr_why: "Shipping safely is the easier half. Here a check fails the build when a design page leaves a risk empty. The page also shows what the method missed: the apps are in daily use, and their design pages still say not tested."
tldr_use: "A light way to put product discovery into a repository: a four-row table to copy into any design page, a slice rule that takes the riskiest part first, and a check that keeps the table filled in."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**Product work comes first now.** On 2026-12-23 the owner judged that there was too much platform and too little product."
  - "**Two rules since 2026-11-17:** every app design answers four risks, and every feature is built in thin slices, the first one end to end on a real device."
  - "**Where it stands, 2026-12-28:** Loc8 and Talk are in daily use and Warn is being tried, by one person, the owner. Use has already changed them. Whether anyone else wants them is not tested."
  - "**What a script checks:** that no risk is left empty, not that a result is true. That a slice is tried before the next one starts is a rule without a check."
---

# Product practice: deciding what is worth building

{% include tldr.html %}

{% include in-short.html %}

Delivery answers "can we ship it safely?". It does not answer "should we?". A platform judged on deploys and uptime alone can get
very good at shipping things nobody uses. So the rules here start before any code, on the design page.

That was easier to write than to do. On 2026-12-23 the owner judged that there was too much platform and too little product.
Product work comes first now. The aim is a killer app: one app worth running as a product for years. It is not found yet.

## Dual track: discovery and delivery

**Discovery just became cheap. Delivery still has to be solid.** In September 2025 Marty Cagan wrote that AI tools have brought
the cost of live-data prototypes, a thin working slice in front of real users, "way down", and that such prototypes are "not for
building actual products" ([The purpose of prototypes](https://www.svpg.com/the-purpose-of-prototypes/)). The platform is the
other half: a slice that earns its place is built properly, signed, traced, backed up and drilled. Here it is one person with AI agents; how much they add is not measured
([The loop](sdlc.html#the-surgical-team-with-agents)).

Two tracks, not two teams ([Dual-Track Agile](https://www.svpg.com/dual-track-agile/)):

| Idea | After | Here | Status, 2026-12-28 |
| --- | --- | --- | --- |
| Four big risks answered before building | Cagan | the four-risk box on every design page, checked by a script | practised since 2026-11-17 |
| Thin slices: earliest testable, usable, lovable | Kniberg; Kniberg and Cockburn | the riskiest part first, on a real phone | practised, on three phone apps |
| Feasibility prototype | Cagan | a throwaway trial app proved live updates on throwaway clusters | practised (2026-11-17 and 19); two runs on a home CI machine failed on 2026-11-19, on timing under limited CPU |
| User and live-data prototypes | Cagan | a thin slice in front of outside users, with their use measured | aim; no outside user has seen a slice |
| Outcomes over output | Cagan, *Empowered* | every app names, before building, the measure that will say it worked | aim; a rule since 2026-11-27, nothing built |
| AI as a colleague, not a tool | Kniberg, *Generative AI in a Nutshell* | a frontier model writes, the checks referee | practised; its effect on output not measured |

## The four-risk box

Every app design page carries a table with one row per risk. The four risks are Marty Cagan's:

| Risk | The question |
| --- | --- |
| **Value** | Will someone use it, or choose it over what they do now? |
| **Usability** | Can they work out how to use it, without help? |
| **Feasibility** | Can it be built on this platform, with what we have? |
| **Viability** | Does it work for the rest of the business: cost, the law, and the [launch gates](saas.html), the list that must be done before a stranger signs up? |

Each row names who judges the risk, the cheapest test that would show the answer, and the result. The template to copy:

```text
**Slice:** 0 (nothing has been used yet)

## Four risks

| Risk | Who judges | Cheapest test | Result |
| --- | --- | --- | --- |
| **Value** | who decides it is worth having | the cheapest test that would show it | what the test showed |
| **Usability** | ... | ... | not tested |
| **Feasibility** | ... | ... | ... |
| **Viability** | ... | ... | ... |
```

Each risk is judged by a person or a referee, never by the code itself. The cheapest test is the least work that could give the
answer, which is rarely the full feature.

## Slices: the riskiest part first, on a real device

A feature is built in thin slices, each running end to end, after Henrik Kniberg's account of the minimum viable product and
the "elephant carpaccio" exercise.

1. **The first slice runs end to end on a real device** and tests the risk the feature exists to take, before anything is
   built behind it.
2. **Each slice is labelled testable, usable or lovable.** Kniberg's "lovable" includes "willing to pay for". An app with one
   user cannot test that, and the label says so.
3. **What people did decides the next step, not the plan.** Since 2026-12-28 an app gets no new slice while it has checks
   on a real phone still open. Repairs always go in.

## What enforces it, and what does not

- **Built:** a check fails a design page whose risk table has an empty cell or a placeholder. From slice 2 on, "not tested" fails
  too for value and usability. The check has a test that plants each fault.
- **Open:** the check reads the form, not the truth. On 2026-12-28 the main design pages of Loc8 and Talk still said slice 0 and
  "not tested", while both apps were in daily use. The check passed them.
- **Open:** no check holds the next slice until the last one has been tried.

## Where it stands, 2026-12-28

Loc8 and Talk are in daily use on the owner's phones, and Warn is being tried. The owner is the only user of all three. What that
use changed:

| What use showed | What changed |
| --- | --- |
| Loc8 opened on a list of groups, and showed nothing until you shared | It opens on a map with your own dot (2026-12-13) |
| Installing a new version stopped Loc8 without a word, and positions were lost | Each app shows [a dot that says whether it works](apps.html#a-dot-that-says-whether-it-works) (2026-12-26) |
| One night with Loc8 and Warn on cost about 3 percent of the battery an hour | [Three GPS modes](apps.html#what-one-night-cost-the-battery) (2026-12-27); what they save is not measured |

The four risks for the three apps together:

| Risk | What we know | What we do not know |
| --- | --- | --- |
| **Value** | The owner uses them | Whether anyone else would. One person with two phones tests use, not value between two people |
| **Usability** | The owner finds his way | Whether a newcomer does, without help |
| **Feasibility** | At home, one of two copies of Loc8 and of Talk was killed under ten live streams; no acknowledged message was lost (2026-12-15 and 22). A phone in a pocket sent 26 positions in 24 minutes, none missing (2026-12-25) | A longer walk, and an event with more people |
| **Viability** | Loc8 keeps positions for 7 days | Cost and the law for other people's data. Nobody else gets in before Talk is end-to-end encrypted, the terms are written and the launch gates are passed |

## What this is not

- **Not proof of product success.** There is one user and no market.
- **Not a full discovery practice.** There are no interviews and no prototypes in front of many users. This is the part that fits
  in a repository and can be checked.
- **Not a gate for every change.** A proposal of 2026-11-22 makes the four-risk box the first gate of one delivery line. It is
  not accepted, and none of it is built.

## Read next

- [The apps](apps.html): what each does, what is measured and what is owed.
- [Applications of the platform](applications.html): everything the platform is meant to carry.
- [How we work](how-we-work.html): the delivery half, change by change.
- [What it would take to offer an app as a service](saas.html).

## Sources

- Marty Cagan, [The four big risks](https://www.svpg.com/four-big-risks/) and
  [The purpose of prototypes](https://www.svpg.com/the-purpose-of-prototypes/).
- Henrik Kniberg, *Making sense of MVP* (2016), and Henrik Kniberg and Alistair Cockburn, *Elephant carpaccio* (2013): thin
  slices, and earliest testable, usable and lovable product.
- Marty Cagan, [Dual-Track Agile](https://www.svpg.com/dual-track-agile/) and
  [Empowered](https://www.svpg.com/books/empowered-ordinary-people-extraordinary-products/).
- Henrik Kniberg, [Generative AI in a Nutshell](https://leanpub.com/ainutshell) (a video, then a book).
