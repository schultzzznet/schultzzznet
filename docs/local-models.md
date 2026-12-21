---
title: "Local models, measured: our own test (December 2026)"
tldr_what: "Every result of our test of local AI models on one desktop Mac against Claude in the cloud, 18 to 21 December 2026: a code test, a deeper test where the model works in a small repository with tools, and a hard set with hidden tests and three tries per task."
tldr_why: "A 30B local model solved every hard task, as Claude Sonnet did, and found one more planted review fault, at about nine times the time. A faster local model missed 2 of 12. The misses are shown with their causes, including one that was partly the test's fault."
tldr_use: "A way to test a local model on your own kind of code: the shape of the tests, the server settings, what each model scored, how much memory it left, and what such a test does not tell you."
reread: 2026-12-21
body_read: 2026-12-21
summary:
  - "**What it is:** our own test, not a benchmark. One desktop Mac (M2 Max, 32 GB), our kind of code, one to three tries per task, 18 to 21 December 2026. Claude models ran in the cloud for scale."
  - "**For code, Glimmer 1.5 (30B) is the local model to rely on:** 12 of 12 hard code runs, as Claude Sonnet 5.5, and 28 of 36 planted review faults (Sonnet 27), in 2 h 38 where Sonnet took 18 minutes."
  - "**Qwen4 4-bit is the fast local choice for single questions:** 10 of 12 hard code runs and 19 of 36 faults, with memory down to 9 percent free."
  - "**Too small or too weak here:** qwen3 4b, KAT-Coder V2.5 and Inkling 2 Mini."
  - "**What it does not show:** anything about the operations agent's job. Its golden cases have not been run with these models, so the daily model stays qwen3:4b."
---

# Local models, measured: our own test (December 2026)

{% include tldr.html %}

{% include in-short.html %}

**A private test, not a benchmark.** These are our own measurements, on one machine, on our kind of code, with few tries.
Read them as what happened here, not as a ranking of the models. The short version is on
[AI in development](ai-dev.html#local-models-against-a-cloud-model-on-our-kind-of-code-december-2026).

**The setup.** One desktop Mac with an M2 Max and 32 GB, the GPU's share of memory raised to 28 GB, running nothing else.
The local models ran in llama.cpp's `llama-server` with one request at a time (`-np 1 --jinja`). Claude models ran in the
cloud. Measured 18 to 21 December 2026.

## Summary: all three tests

The main run of each model, with no other code in front unless the row says so. The sections below hold every run.

| | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 | Glimmer 1.5 | Qwen4 4-bit | Qwen4 3-bit | KAT-Coder V2.5 | Inkling 2 Mini | qwen3 4b |
|---|---|---|---|---|---|---|---|---|---|
| **Provider** | Anthropic (cloud) | Anthropic (cloud) | Anthropic (cloud) | Meta | Alibaba | Alibaba | Kwaipilot | Thinking Machines | Alibaba |
| **Code test: write** | 15/15 | 13/15 | 14/15 | 11/15‡ | 12/15 | 9/15 | 2/15 | 6/10 (stopped) | 0/15 |
| **Code test: fix** | 12/12 | 12/12 | 12/12 | 11/12 | 11/12 | 10/12 | 8/12 | – | 0/12 |
| **Code test: review** | 26/27 | 26/27 | 21/27 | 27/27 | 22/27 | 21/27 | 11/27 | – | 9/27 |
| **Review with ~100K other code in front** | – | – | – | 26/27 | 19/27 | 17/27 | – | – | – |
| **Writing speed (tokens/s)** | – | – | – | 16 | 51 | ~50¶ | 74 | 15 | ? |
| **Time per answer** | 12 s | 11 s | 15 s | 2m25 | 1m43 | 2m04 | 17 s | 7m32 | 1m55 |
| **Deeper, first set: 4 code tasks** | – | 4/4 | – | 4/4 | 4/4 | – | – | – | – |
| **Deeper, first set: review** | – | 10/10 | – | 9/10 | 10/10 | – | – | – | – |
| **Hard set: 12 code runs** | – | 12/12 | – | 12/12 | 10/12 | – | – | – | – |
| **Hard set: review** | – | 27/36 | – | 28/36 | 19/36 | – | – | – | – |
| **Hard set: total time** | – | 18 min | – | 2h38 | 2h16 | – | – | – | – |
| **Hard set: lowest free memory** | – | – | – | 18 % | 9 % | – | – | – | – |

– : not run on that test, or not reported (the cloud models give no speed or memory).
‡ Includes one failure caused by unclear wording in the task.
¶ This run recorded no speed; the figure is from the same model with thinking off.

- **Glimmer 1.5 is the local model to rely on for real repository work.** It solved every hard task and reviewed as
  well as Sonnet, but took about 2.5 hours where Sonnet took 18 minutes.
- **Qwen4 4-bit is the fast local choice for quick questions.** It missed 2 of 12 hard code runs (one partly the
  test's fault, [below](#3-deeper-test-hard-set-three-tries-per-task)), found clearly fewer review faults, and used
  memory almost to the limit.
- **Sonnet 5.5 is the reference:** fast and solid, but it missed the same three review faults in every try.
- KAT-Coder V2.5, Inkling 2 Mini and qwen3 4b are not worth running here.

## 1. Code test: one question at a time

15 write, 12 fix and 9 review questions (27 planted faults), temperature 0.6, at most 10,000 tokens per answer. "Other
code in front" puts that much unrelated code from our repository before every question, to see how a model copes with a
full context. Three planned runs were skipped and are left out here.

| | A | B | C | D | E | F | G | H | I | J | M | O | P | Q | R | S | T | U | V | W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Model** | Opus 5.5 | qwen3 4b | Qwen4 3-bit | Qwen4 3-bit | Qwen4 3-bit | Qwen4 3-bit | Qwen4 3-bit | Qwen4 3-bit | Qwen4 3-bit, 9 tries | Qwen4 3-bit, 9 tries | Qwen4 3-bit | Qwen4 3-bit | Glimmer 1.5 | Inkling 2 Mini | KAT-Coder V2.5 | Haiku 5.5 | Sonnet 5.5 | Qwen4 4-bit | Qwen4 4-bit | Glimmer 1.5 |
| **Provider** | Anthropic (cloud) | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Alibaba | Meta | Thinking Machines | Kwaipilot | Anthropic (cloud) | Anthropic (cloud) | Alibaba | Alibaba | Meta |
| **Thinking cap** | ? | none | 6K | none | off | 6K | 6K | none (60K limit) | 6K | 6K | 6K | 6K | medium | 6K | 6K | default | default | 6K | 6K | medium |
| **Context size** | ? | ? | ? | ? | 16K | 48K | 128K | 64K | 48K | 48K | 128K | 256K | 32K | 32K | 32K | ? | ? | 32K | 128K | 128K |
| **Other code in front** | 0 | 0 | 0 | 0 | 0 | 24K | 100K | 0 | 0 | 24K | 100K§ | 200K§ | 0 | 0 | 0 | 0 | 0 | 0 | 100K§ | 100K§ |
| **Write** | 15/15 | 0/15 | 9/15 | 8/15 | 5/15 | – | – | 3/4 | – | – | 13/15 | 10/15 | 11/15‡ | 6/10‡ | 2/15 | 14/15 | 13/15 | 12/15 | 13/15 | 10/15 |
| **Fix** | 12/12 | 0/12 | 10/12 | 6/12 | 11/12 | – | – | 5/6 | – | – | 10/12 | 10/12 | 11/12 | – | 8/12 | 12/12 | 12/12 | 11/12 | 12/12 | 12/12 |
| **Review (faults found)** | 26/27 | 9/27 | 21/27 | 18/27 | 17/27 | 19/27 | 17/27 | 3/4 | 61/81 | 60/81 | 17/27 | 18/27 | 27/27 | – | 11/27 | 21/27 | 26/27 | 22/27 | 19/27 | 26/27 |
| **Reading (tokens/s)** | – | ? | ? | 648 | 642 | 635 | 603 | ? | 681 | 639 | 603 | 565 | 136 | 222 | 817 | – | – | 626 | 594 | 113 |
| **Writing (tokens/s)** | – | ? | ? | 50 | 52 | 48 | 42 | ? | 50 | 48 | 42 | 36 | 16 | 15 | 74 | – | – | 51 | 42 | 13.5 |
| **Time per answer** | 12 s | 1m55 | 2m04 | 2m18 | 10 s | 1m54 | 3m55 | 7m09 | 2m02 | 1m55 | 3m44 | 7m20 | 2m25 | 7m32 | 17 s | 15 s | 11 s | 1m43 | 3m35 | 14m26 |
| **Cut off** | 0 | 10 | 0 | 14 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Lowest free memory** | – | ? | ? | ? | 19 %* | 13 %* | 26 % | 28 % | 29 % | 29 % | 21 % | 10 % | 38 % | 12 % | 28 % | – | – | 21 % | 11 % | 33 % |
| **Runtime** | 7 m | 1h01 | 1h00 | 1h16 | 8 m | 19 m | 37 m | 2h14 | 45 m | 56 m | 2h23 | 4h26 | 1h40 | 1h13 + ~2h15 | 16 m | 10 m | 8 m | 57 m | 2h19 | 8h55 |
| **Status** | done | done | done | done | done | done | done | done | done | done | done | done | done | stopped | done | done | done | done | done | done |

\* Measured while another program was also using memory.
‡ Includes one failure caused by unclear wording in the task.
§ Measured: "100K" is really 91,000 to 93,000 tokens for Qwen4 and 83,000 to 85,000 for Glimmer, which counts tokens
differently; "200K" is 186,000 to 188,000.
H only repeats D's 14 cut-off answers. The cloud models do not report reading or writing speed.

**Model files:** Qwen4 35B A3B in Unsloth's 3-bit and 4-bit (IQ4_XS) quantizations; Muse Glimmer 1.5 30B (Q4_K_XL, a dense
model, about four times slower than Qwen4's mixture of experts); Inkling 2 Mini; KAT-Coder V2.5 Dev (built on Qwen3.6).
Thinking caps use `--reasoning-budget 6000`; Glimmer ignores that and uses `--reasoning-effort medium`.

## 2. Deeper test, first set: one try per task

The code test asks one question at a time. The deeper test gives a model a whole small repository, an issue and the same
few tools whoever it is (list, read and search files, run the tests, edit or write a file, finish), and lets it work step
by step. The local models ran at 128K context.

| Task | Sonnet 5.5 (cloud) | Glimmer 1.5 | Qwen4 4-bit |
|---|---|---|---|
| Bug in another file | solved, 20 s | solved, 4m50 | solved, 3m49 |
| Feature across 4 files | solved, 49 s | solved, 11m44 | solved, 7m49 |
| Restructure | solved, 30 s | solved, 6m30 | solved, 9m52 |
| Review, 10 planted faults | 10/10 | 9/10 | 10/10 |
| A real Go bug from one of our services | solved, 47 s | solved, 6m42 | solved, 2m22 |
| Steps used | 84 | 111 | 193 |
| Total time | ~3 min | ~37 min | ~27 min |
| Lowest free memory | – | 30 % | 9 % (one brief warning level) |

All three got almost everything right: this set is too easy to rank them, which is why the hard set exists.

## 3. Deeper test, hard set: three tries per task

| Task | Sonnet 5.5 (cloud) | Glimmer 1.5 (128K) | Qwen4 4-bit (128K) |
|---|---|---|---|
| Bug: two faults in the arming schedule | 3/3 solved, 21/21 hidden tests, median 1.0 min | 3/3 solved, 21/21 hidden tests, median 9.6 min | 3/3 solved, 21/21 hidden tests, median 11.8 min |
| Feature: tags, with a database upgrade | 3/3 solved, 24/24 hidden tests, median 1.6 min | 3/3 solved, 24/24 hidden tests, median 13.7 min | 2/3 solved, 23/24 hidden tests, median 7.2 min |
| Refactor: times as whole seconds | 3/3 solved, 21/21 hidden tests, median 1.4 min | 3/3 solved, 21/21 hidden tests, median 11.4 min | 2/3 solved, 20/21 hidden tests, median 11.2 min |
| Review: 12 planted faults | 27/36 found, 7 other remarks, median 36 s | 28/36 found, 6 other remarks, median 8.3 min | 19/36 found, 1 other remark, median 5.7 min |
| A real Go bug with two causes | 3/3 solved, 15/15 hidden tests, median 1.2 min | 3/3 solved, 15/15 hidden tests, median 9.5 min | 3/3 solved, 15/15 hidden tests, median 8.2 min |
| Tries done | 3 of 3 | 3 of 3 | 3 of 3 |
| Steps per task (median) | 27 | 28 | 46 |
| Total time | 17.7 min | 157.6 min | 136.0 min |
| Lowest free memory | – | 18 % | 9 % |

Sonnet missed the same three review faults in every try: a password on the command line, a cookie without HttpOnly
and SameSite, and reading a whole video into memory for each request. Its other remarks were mostly real smaller issues.

Qwen4's two misses, and one caveat about the test:

- **Feature, try 1:** it left tagged clips out of the archive's space use, so the clean-up deleted too few clips. The
  issue only says that a tagged clip is never deleted to make space. It does not say that a tagged clip still counts
  towards the space used, and the hidden test expects that. The rule is implied, not stated, so this miss is partly the
  test's. Sonnet and Glimmer passed that test in every try.
- **Refactor, try 1:** the database upgrade crashed on an empty value. This is a real fault in its code.

## How the deeper test works

| | First set | Hard set |
|---|---|---|
| Repository | a small video-clip archive, 690 lines, 14 tests | the same, grown to 1,570 lines, 31 tests |
| Limits per task | 80 tool calls, 60 minutes | 120 tool calls, 90 minutes |
| Bug | a time stored without conversion to UTC | two faults behind one vague complaint about night notifications |
| Feature | pins on clips | tags on clips: commands, retention, API, export and a database upgrade |
| Refactor | three near-copies of a loop into one | every time in the database as whole seconds, output unchanged to the character |
| Review | 10 planted faults | 12 planted faults and 5 pieces of correct code that look wrong |
| Real | a cut of one of our Go services, a fix from its history | the same, a fix with two causes |

- **Same terms for all:** every model gets the same system prompt, the same tools and the same limit of 10,000 tokens per turn.
  Claude ran through Claude Code restricted to the same tools.
- **Bug, feature, refactor and real:** the repository's own tests are put back as they were, then hidden tests are added.
  Solved means both pass. The model never sees the hidden tests.
- **Review:** a finding counts when it names the file and a line near a planted fault. Every other finding is an "other
  remark": many are real smaller issues, so they are read before any is called a false alarm.
- **The graders are tested first:** the untouched repository fails, the reference solution passes, and each of 11 tempting
  wrong solutions in the hard set fails at least one hidden test.
- **Sandbox:** the model's commands and tests run with no network, write only inside the run's folder, and cannot read
  the task folders.

## What it shows, and what it does not

- **Qwen4 4-bit is the best local setup on single questions**, and with tools it matched Sonnet on the first deeper set.
  At 128K context it uses memory up to the limit (9 to 11 percent free); 64K would leave more.
- **Glimmer 1.5 is the most careful local model**, best at reviews and steady with a full context, but about four times
  slower than Qwen4 per token.
- **Much unrelated code in front costs Qwen4 3 to 4 review points**; Glimmer's reviews hold up.
- **3-bit against 4-bit:** 4-bit is 4 to 5 points better; 3-bit leaves about twice the memory free.
- **Not shown:** anything about the [operations agent](aiops.html)'s job of answering questions about the cluster's
  health. That is scored on its golden cases, which these models have not run yet, so the daily model stays qwen3:4b.
- **Who wrote the test:** we did, and an AI wrote the harness and the tasks, as with everything here. The graders were
  proven against wrong solutions, but the tasks are still ours.
- **Not shown:** how the models do on other kinds of code, other machines, or many more tries. One to three tries per
  task is enough to see large gaps, not small ones.

**In use since 2026-12-21:** Glimmer 1.5 also runs as the model behind a Claude Code session, served from the same Mac
and reached from a laptop. The first answer takes about three minutes, because Claude Code sends about 23,000 tokens of instructions and
Glimmer reads about 120 tokens a second.

## Read next

- [AI in development](ai-dev.html): how the cloud model is used, and the short version of these results.
- [Alerting and the operations agent](aiops.html): the daily local model and its golden cases.
