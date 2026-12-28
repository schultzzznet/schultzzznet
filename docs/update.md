---
title: How an update gets in
tldr_what: "The road of one update, from a new release somewhere in the world to the running system at home: found, sorted, tested, merged, pulled, rolled out."
tldr_why: "Everything we run stands on other people's software, and new flaws in it are published every day. Updates have to be routine and safe, or they wait too long."
tldr_use: "Six steps you can compare with your own, a real example with its times, and an honest list of what this road does not cover."
reread: 2026-12-28
body_read: 2026-12-28
summary:
  - "**The idea:** nobody updates the running system by hand. A change is proposed, tested, and merged into the repository. The cluster then fetches it by itself."
  - "**Safe updates need no person.** They wait three days, pass every check and merge themselves, every night. Riskier ones are prepared and wait for the owner's yes."
  - "**A real one:** on 15 December 2026 a security fix for an app's web server went from proposed to running in under two hours, with the app answering throughout."
  - "**Not covered:** the machines themselves, and undoing a bad update, which is a new change and not automatic."
---

# How an update gets in

{% include tldr.html %}

{% include in-short.html %}

*Written 15 December 2026.*

---

## Six steps

```mermaid
flowchart LR
  F["1 Find<br/>a bot sees<br/>a new release"] --> S{"2 Sort<br/>safe or<br/>risky?"}
  S -->|safe| T["3 Test<br/>every check, and<br/>a throwaway cluster"]
  S -->|risky| O["The owner<br/>says yes"] --> T
  T --> M["4 Merge<br/>packed and<br/>signed"]
  M --> P["5 Pull<br/>the cluster looks<br/>every two minutes"]
  P --> R["6 Roll out<br/>one copy<br/>at a time"]
```

1. **Find.** Every version we use is written down in the repository. Renovate, an update bot, compares that list with what has been
   released. It looks for *new*. Our own scans look for *dangerous*, every day, in everything that runs.
2. **Sort.** Small updates wait three days, in case the release itself turns out to be bad, and then go on by themselves. The bigger and
   riskier ones, such as the database, the login service and the cluster software, are prepared one at a time and wait for the owner.
3. **Test.** Each update is a pull request, like any other change. A change to what the platform runs is also started in a small throwaway
   cluster, where the apps must come up and answer.
4. **Merge.** Once everything is green, the change goes into the main branch. The whole setup is then packed and signed.
5. **Pull.** Flux, inside the cluster, looks for a new package every two minutes. It checks the signature, and applies only what is
   different. Nothing outside has to reach in.
6. **Roll out.** A new copy starts next to the old ones. Only when it says it is ready is an old one stopped. If it never gets ready, the old
   ones keep running.

Our own apps take one step more. The merge builds, scans and signs a new image of the app. A second, small change then tells the cluster to
use it, and the cluster refuses an image without our signature.

## A real one: 15 December 2026

The web server inside one of our apps had a smaller flaw that we had accepted for a limited time, until a fix was released. How we got there
is [a story of its own](near-miss.html).

| Time (UTC) | What |
|---|---|
| 17:14 | The fix is proposed |
| 18:25 | Every check is green, among them three runs on throwaway clusters. Merged |
| 18:30 | The app's new image is built, scanned and signed |
| 18:32 | The second change: use this image |
| 18:48 | Checked and merged |
| 18:53 | The cluster has picked it up and starts a first new copy |
| 18:57 | That copy is ready. One old copy stops, and the next new one starts |
| 19:03 | Both new copies serve. The old ones are gone |

Most of that time is testing and waiting for a free test machine. The old copies served the whole time.

One honest note: the bot did not find this one. We had set that version ourselves, in a place it did not read. It reads it now, and a
daily check asks whether a fix we are waiting for has been released.

## The rebuilt images that waited for nothing

*Added 28 December 2026.* An image can be built again under the same name, with fixes in it. We had said that such an update may merge itself, like any small one.
None ever did. The bot checks the three-day wait twice, and for a rebuilt image the second check looks for a date that it never fills in. So it waited for ever, and a
person merged them. It is a known fault in the bot, still open. We went round it with one rule, and a waiting image merged itself within two minutes. By the bot's own code the first check
still holds back a new image for three days; we have not yet seen it do so on a live update. [What we learnt from it](lessons.html#20-a-rule-that-was-on-and-never-acted).

## What this road does not cover

- **The machines.** The cluster software, the operating systems and the computers outside the cluster are updated by scripts that a person
  starts.
- **Services with a single copy**, such as the dashboards and the log store, are away for a moment while they restart.
- **An automatic way back.** A version that starts well and then behaves badly stays, until a new change puts the old one back. So someone
  looks at the running system after a merge.
- **A bad release that nobody notices in three days.** The wait helps against that. It does not rule it out.

## Read next

- **[A near miss, in full](near-miss.html)**: how a dangerous version was found, and where the safety net had holes.
- **[The big picture](academy-big-picture.html)**: the same road in detail, with an exercise you can run on a laptop.
- **[DevSecOps, end to end](devsecops.html)**: the scans and signatures along the way.

<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
  mermaid.initialize({ startOnLoad: false, theme: 'neutral' });
  document.querySelectorAll('pre > code.language-mermaid').forEach((el) => {
    const div = document.createElement('div');
    div.className = 'mermaid';
    div.textContent = el.textContent;
    el.parentElement.replaceWith(div);
  });
  mermaid.run();
</script>
