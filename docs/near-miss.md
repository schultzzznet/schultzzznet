---
title: A near miss, in full
tldr_what: "On 27 November 2026 a security scan stopped a change that had nothing to do with security: eight serious flaws had been published in the web server inside one of our apps, and the app itself had not changed."
tldr_why: "The scan worked, but partly by luck, and the fix took 41 hours to reach the running system after it was merged. Two weeks later we found that another fix we were waiting for had been out for five days, and nothing had told us."
tldr_use: "Three questions for your own setup: do you scan what runs or only what you build, what tells you that a merged fix is live, and what tells you that the fix you are waiting for has been released?"
reread: 2026-12-15
body_read: 2026-12-15
summary:
  - "**What happened:** nothing broke, and no harm is known. A scan refused an app's image because new flaws had been published in its web server since the last scan two days earlier. The app's code and dependencies were the same."
  - "**What worked:** the scan judges the whole image on every build, so an unrelated change was enough to find it. The fix was merged the same day."
  - "**What did not:** finding it took luck, the fix was merged long before it was live, and nothing told us when an awaited fix came out."
  - "**Since then:** a daily scan of what runs (28 November), an earlier warning when a fix is merged but not live (10 December), and a daily check for fixes we are waiting for (15 December)."
---

# Eight serious flaws, found by a change about something else

{% include tldr.html %}

{% include in-short.html %}

*Happened 27 to 29 November 2026 on the current platform, with a second chapter in December. Written from the repository's history
and the build logs on 15 December 2026.*

[The other incident story here](incident.html) is about an outage nothing detected. This one is the opposite: something was detected
before it became an incident. It is still worth telling, because the safety net had holes in it.

---

## An app can become unsafe without changing

An app is packaged as an image: our code, plus everything it stands on, such as a web server and system libraries. New flaws in those
parts are published every day. An image that was clean on Monday can have a critical flaw on Friday, with not one line changed.

So the same image is judged more than once:

```mermaid
flowchart LR
  B["Every build<br/>list what is inside,<br/>compare with today's<br/>known flaws"] --> P["Signed and<br/>published"] --> R["Running"]
  R --> D["Every day<br/>everything that runs<br/>is scanned again"]
  D --> F["Fix, or a written<br/>exception with<br/>an end date"]
  F --> B
```

A serious flaw that has a fix stops the build. If we choose to carry one for a while, that is a loan: a written reason and an end date at
most 90 days away. When the date passes, the check fails until someone deals with it.

## What happened

| When | What |
|---|---|
| 25 November | The app's image is scanned. Nothing blocks it |
| 27 November, morning | A change to which machine runs a build job starts the checks. The scan refuses the app's image: **eight serious flaws, two of them critical**, in its web server |
| Under three hours later | The fix is proposed. The framework the app is built on does not carry the fixed web server yet, so we set the version ourselves |
| 27 November, night | The fix is merged |
| 28 November | A new daily scan of what actually runs is switched on |
| 29 November | Its first run fails, and so does the first weekly scan. One reason: the live system **still runs the old app** |
| 29 November, afternoon | The live app is moved to the fixed image, about 41 hours after the merge |

The app had no public entrance. We know of no attempt to use the flaws, but nobody searched the logs for one, so that is not proof.

## What worked

- **The scan looks at the whole image, not at the change.** That is why a change about build machines could find a flaw in an app.
- **The new scans earned their place on day one.** They found what the build could not: the fix was merged but not live.

## What did not

**We found it partly by luck.** The scan ran only when a change happened to build the app. Without that change, everything would have
stayed green while the live app carried the flaws. The daily scan closed this hole the next day.

**Merged was not live.** Moving the live app to a new image is a separate step. A check complained only after 48 hours, so 41 hours passed
in silence. It now warns after 24. Making the step automatic is decided, not built.

**Nothing told us when a fix came out.** The fixed web server had a smaller flaw of its own, in a feature we do not use, so it was taken on
as a loan. Its fix was found in a review on 12 December, by a person reading.

## The same hole, twice

While writing this up on 15 December, we checked the only other loan. It was for the tool that stores our request traces, and it covered a
flaw that is **known to be used in attacks** elsewhere. It had been accepted because no release had the fix.

A release with the fix had been out for five days.

Our update tool did not help either. It offered the next patch of the version line we were on, and that patch still had the flaw. The fix
was in the next line up.

Both loans ended that day. The update also cleared most of the other serious flaws with a known fix in that tool; none of those left is known to be used in attacks.

## What changed

| Hole | Now |
|---|---|
| Scanned only what was being built | What runs is scanned every day: our own images since 28 November, everything else since 15 December (weekly until then) |
| A merged fix could wait unnoticed | A warning after 24 hours, a failure after 48. Automatic: decided, not built |
| Nobody watched for the fix | Every loan must name the release it waits for, and a daily check fails when a newer one is out. Run against these two cases, it names both |
| The update tool did not follow a version we had set ourselves | It now has a rule for it. It has not yet had a real update to prove itself on |

## Take this with you

A green build says the image was fine on the day it was judged. Staying safe takes three more things: **judge again every day, make sure
the fix reaches what runs, and have something watching for the fix you are waiting for.**

---

## Read next

- **[How an update gets in](update.html)**: the road the fix took, in six steps.
- **[DevSecOps, end to end](devsecops.html)**: the whole chain these scans belong to, and what it does not prove.
- **[One incident, in full](incident.html)**: the outage that nothing detected.
- **[Lessons](lessons.html)**: the rest of the list.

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
