---
title: "The loop: from an idea to a happy customer, with agents"
tldr_what: "The whole software lifecycle on one page, as one loop: discover, slice, build test first, ship through the gates, run, measure, learn, and back. Cagan's product practice and Kniberg's slices at the front, the platform behind them, and AI agents filling Brooks' surgical team, each step with its status."
tldr_why: "AI made prototypes cheap, so discovery gets more tries; it did not make delivery easier. Here one person plays Brooks' surgeon and agents fill most of the crew, through the same gates as anyone. Which roles agents really fill, and which links of the loop are not built yet, is stated row by row."
tldr_use: "A map you can hold against your own team: the seven steps of the loop, the surgical team's ten roles with who fills each when agents join, and the honest gaps. Each step links to the page that covers it in depth."
reread: 2026-12-04
summary:
  - "**What it is:** one page that ties the lifecycle together as a loop, from an idea to a happy customer and back to the next idea. The depth is on other pages; this one shows how the parts fit and who does each."
  - "**The idea:** discovery just became cheap and delivery still has to be solid. Agents make prototypes cheap; the platform makes a proven slice into a real product. One person, or a small team, can now do both."
  - "**The team:** Brooks' surgical team of 1975, with agents in most of the crew's seats. The owner is the surgeon, and the surgeon's work moves from how to solve the problem to which problem to solve."
  - "**Where it stands, 2026-12-04:** delivery and running are built; the front of the loop is a rule, and one first slice is live, used by the owner only. The loop has never closed: no outside user has seen a slice, and the outcome and flow measures are planned, not built."
---

# The loop: from an idea to a happy customer, with agents

{% include tldr.html %}

{% include in-short.html %}

An aside, for the reader who wants the whole lifecycle in one view. The other pages go deep on one part each: deciding what
to build ([Product practice](product.html)), building and shipping it ([the delivery chain](platform.html)), running it
([High availability](reliability.html)) and the AI in each ([AI in development](ai-dev.html),
[the operations agent](aiops.html)). This page shows how they fit together, and who does each step now that agents are on the
team. Every row says what is built and what is only the aim, read 2026-12-04.

## Discovery just became cheap. Delivery still has to be solid.

Marty Cagan's case for product discovery, testing an idea with real people before building it, rests on prototypes being
cheap. In September 2025 he wrote that AI tools have brought the cost of live-data prototypes "way down", "truly game
changing for serious product creators", and that such prototypes are "not for building actual products"
([The purpose of prototypes](https://www.svpg.com/the-purpose-of-prototypes/)). That is the split this platform is built
around. Agents make the experiments cheap, so discovery gets more tries. They do not make delivery easier: a slice that has
proven itself still has to become a real product, signed, traced, backed up and drilled. Cagan calls the two halves
dual-track agile: two tracks, not two teams ([Dual-Track Agile](https://www.svpg.com/dual-track-agile/)).

## The loop

```mermaid
flowchart LR
  D["1. Discover<br/>four risks, prototypes"] --> S["2. Slice<br/>thin, riskiest first"]
  S --> B["3. Build<br/>test first, with an agent"]
  B --> G["4. Ship<br/>through the gates"]
  G --> R["5. Run<br/>K3s, GitOps, drills"]
  R --> M["6. Measure<br/>outcome, flow, telemetry"]
  M -.->|"not built"| L["7. Learn<br/>a record per slice"]
  L -.->|"by hand today"| D
```

The dashed arrows are the links that are not built. Steps 1 to 5 run; the loop has never closed on a real user.

| Step | What it means | Here | Status, 2026-12-04 |
| --- | --- | --- | --- |
| **1. Discover** | Answer Cagan's four big risks before building: will people value it, can they use it, can it be built, does it work for the business. Prototype to learn, not to ship. | A four-risk box on every app design page, checked by a script; a feasibility prototype proved the live-update path on throwaway clusters. [Product practice](product.html) | **Built** (since 2026-11-17). Live-data prototypes in front of outside users are **planned**; no outside user has seen a slice. |
| **2. Slice** | Cut the feature into thin slices that each run end to end, the riskiest first, after Henrik Kniberg: earliest testable, usable, lovable. | The first slice runs on a real phone before anything is built behind it. Two designs: the location app (the phone slice next) and pipe view, a read-only view of the CI line, whose first slice is live since 2026-12-01. | **Built** as a rule. The owner's first use of pipe view gave a verdict in words; no timed or outside use yet. |
| **3. Build** | Small changes, test first, contract first; the AI as the pair that writes. After Kent Beck's extreme programming and test-driven development. | A frontier model writes the changes and the checks referee them. The warning app's API is a written contract with a breaking-change gate. [Quality](quality.html) | Agent pairing **built**; contracts **built** for one app; test first as a rule is **planned** and not measured. |
| **4. Ship** | Every change through the same gates, a person's or an agent's. | Home CI on throwaway virtual machines, signed images, admission that refuses anything unsigned (72 refusals in a live upgrade, 2026-11-20). [The delivery chain](platform.html), [DevSecOps](devsecops.html) | **Built**. Faster delivery on trunk without loosening a rule (checks by path before the merge, the full set after it, a promotion gate in front of the live site) was decided on 2026-12-10 and is **planned**: [How we work, section 11](how-we-work.html#11-fast-and-safe-delivery-on-trunk). |
| **5. Run** | Keep it up and recoverable. | Six machines in one K3s cluster, Flux pulling from git, three copies of every database, failure drills and power-offs. [High availability](reliability.html) | **Built**; reliability is the aim, not yet a claim. |
| **6. Measure** | Did it work for the user (the outcome named before building), and how well does the line flow (DORA's four keys)? | Metrics, logs, traces and alerts to a chat channel. [Status](status.html) | Telemetry **built**. The outcome measure is a rule since 2026-11-27 with nothing built; DORA's four keys are **planned**. |
| **7. Learn** | Write down what each slice's use showed before the next slice merges, and feed it back to discovery. | The rule is written. Anomalies become backlog items when the owner notices them. | **Open**: no check enforces the record, and nothing feeds the backlog automatically. |

**The whole loop, timed.** Rapid application development, after James Martin, asks for working software early, in short
timeboxes, with the user. The test of the loop here is *an app in a day*: a new app through every step, with the time on
record. The first timed run was pipe view, a read-only view of the CI line drawn from git: from its first build step (the
design done beforehand) to live on the home site in 6 h 24 min, on 2026-12-01, with every hold-up recorded. Its timed first
use is still owed, so the run passed in part, and the loop's last two steps were not in it. [Applications](applications.html)

## The surgical team, with agents

In *The Mythical Man-Month* (1975), Fred Brooks described the surgical team, after Harlan Mills: one chief programmer, the
surgeon, does the core work, and a crew of nine supports the surgeon. Brooks wanted the productivity of one great mind with the
reach of a team. Agents now fill most of the crew's seats, and that changes the surgeon's work too: in Brooks' team the
surgeon writes the code; here the agent writes most of it, and the surgeon decides what is worth writing and judges what
comes back. Henrik Kniberg puts it as AI as a colleague, not a tool (*Generative AI in a Nutshell*).

| Role in Brooks' team | What it did | Who fills it here | Status, 2026-12-04 |
| --- | --- | --- | --- |
| **Surgeon** | Specifies, designs, writes and tests the core | The owner: picks the problem, decides, approves the important changes, answers for every merge | **Practised** |
| **Copilot** | The alter ego: knows all the code, thinks, discusses, evaluates | The frontier model in the working session, which also writes most of the code and the words. It is not independent of what it wrote. | **Practised**; its effect on output not measured |
| **Administrator** | Money, people, space, machines | The owner, with the machines changed only by reviewed plays | **Practised**, by hand |
| **Editor** | Turns the surgeon's drafts into finished documentation | The model drafts the pages; a guard fails the site build on stale summaries, missing leads and counts out of step with the platform; the owner reads | **Built** |
| **Two secretaries** | Correspondence and records for the administrator and the editor | Commit messages, pull request texts, decision records and run records, written by the agent with each change | **Practised** |
| **Program clerk** | Keeps the team's technical records in one library | Git, and the status, plan table and trace rebuilt by scripts and checked in CI | **Built** |
| **Toolsmith** | Builds the special tools the surgeon needs | The agent writes the checks and scripts, each with a self-test that plants faults and must catch them | **Built** |
| **Tester** | Test cases, scaffolding, day-by-day debugging | The planted-fault self-tests, contract fuzzing of the live app in the test-cluster gate, failure drills | **Built** in part; test first is **planned** |
| **Language lawyer** | Masters the language and its tricky corners | The model knows Kubernetes, Ansible and Jinja in depth, and is still wrong at times: a wrong claim about a manifest reached this site on 2026-11-26 and was corrected, so claims are now checked by rendering first | **Practised**, misses recorded |
| *Not in Brooks' team:* **independent reviewer** | A second judgement on each change | A reviewer agent with its own identity is proposed. A second AI identity is not independent judgement either. | **Open**: the identity does not exist |

**What is measured and what is not.** Here it is one person with agents, and that works: the whole platform was built this
way. Whether the same holds for a small team, and how much the agents add, is not measured.

## What AI changes, and what it does not

- **It changes the cost of trying.** A live-data prototype costs far less than it did (Cagan's "way down"), so discovery
  can afford more tries and the riskiest question can be asked first. How much less, here, is not measured.
- **It changes where the team's time goes.** Less on how to solve the problem, which the agents do more of; more on which
  problem is worth solving, and on judging what comes back.
- **It does not change the bar.** An agent's change walks through the same gates as a person's, and nothing merges on an
  agent's say-so. [AI in development](ai-dev.html)
- **It does not answer the value risk.** Whether people want the thing, and will pay for it, is judged by people using it.
  No model can stand in for that, and here no outside user has been asked yet.

## Read next

- [Product practice](product.html): the four-risk box, the slice rule and what is practised against what is only the aim.
- [AI in development](ai-dev.html): the agent's ground rules and who reviews, honestly.
- [The delivery chain](platform.html): steps 4 and 5 in depth.
- [The estate](index.html#the-path-layer-by-layer): the same path as five layers, with counts.

## Sources

- Marty Cagan, [The four big risks](https://www.svpg.com/four-big-risks/),
  [The purpose of prototypes](https://www.svpg.com/the-purpose-of-prototypes/) and
  [Dual-Track Agile](https://www.svpg.com/dual-track-agile/).
- Henrik Kniberg, *Making sense of MVP* (2016), and [Generative AI in a Nutshell](https://leanpub.com/ainutshell).
- Fred Brooks, *The Mythical Man-Month* (1975), the chapter "The Surgical Team".
- Kent Beck, *Extreme Programming Explained* and *Test-Driven Development: By Example*.
- James Martin, *Rapid Application Development* (1991).
- DORA, [the 2024 report](https://dora.dev/research/2024/dora-report/): the four keys.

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
