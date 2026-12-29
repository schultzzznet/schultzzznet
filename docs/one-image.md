---
title: "One sentence, one Linux image: what an AI can carry today"
tldr_what: "One hard job from start to finish: a Linux image of our own for a new robot computer, built by an AI model working with one person. Three machines, two copies of the system, no password in the image. It started on the real board at the first try, from the card and later from the SSD."
tldr_why: "The first try worked because the failures came earlier, on stand-ins, where they cost nothing. One script skipped that step and rejected two good memory cards. Every mistake is on the page, with what caught it."
tldr_use: "A way to give an AI a job this size: what to say, what to keep for yourself, what to demand before anything touches real hardware, and how to write down what is not proven yet."
reread: 2026-12-29
body_read: 2026-12-29
summary:
  - "**The job:** a bootable Linux image for a Raspberry Pi 5, with two copies of the system, a way back after a bad update, and Wi-Fi that joins by itself. Built with Yocto, which compiles all of it from source."
  - "**The result (2026-12-29):** it started on the real board at the first try, just under 20 hours after the first line was committed, a night included. Nearly three hours later it ran from the SSD, also at the first try."
  - "**The method:** try the whole thing on a stand-in first. The AI chose that by itself, and the owner calls it the strongest part of the story."
  - "**The learning:** the larger gain is not speed. It is the jobs that would never have been started."
  - "**The mistakes:** eight are listed, with what caught each. One cost the owner two long waits."
  - "**Not proven yet:** the way back from a bad update on this board, the camera, and an image for the Pi 4. It is not \"fully secure\", and the page says what is missing."
---

# One sentence, one Linux image

{% include tldr.html %}

{% include in-short.html %}

The owner put the whole job in one sentence, on the evening it first worked. The first request was one sentence too, and shorter:

> Make a bootable Yocto image for a Raspberry Pi 3, 4 and 5. On the 5 it must start from both the SD card and the SSD. Fully
> secure, with A/B boot and all drivers, and it joins a given Wi-Fi by itself.

It sounds like one task. It is about ten, and each one can stop the board from starting without telling you why.
It is also what this place [is for](index.html#why-it-exists): learning by doing the hard thing, and learning
what an AI can and cannot carry while doing it. This page follows the Pi 5 part, the new one. The Pi 3 had its image already ([the embedded side](yocto.html)).

---

## Three machines, and none can do the others' work

```mermaid
flowchart LR
  P["One person: decides, moves the hardware, types the passwords"] --> M
  M["Mac: steers, tests, writes the card"] -->|"source code"| L["Linux machine: builds everything from source"]
  L -->|"finished image"| M
  M -->|"memory card"| B["Raspberry Pi 5: starts it"]
  B -->|"what really happened"| M
```

Yocto does not run on macOS itself, so the Mac steers and a Linux machine builds. The board runs a third system, the one we just made.
All three have commands with the same names, and they do not behave the same. **A script that works on one says little about the other two.**
Most of the trouble below comes from that.

## What had to be true at the same time

| Part | Why it is hard |
|---|---|
| Two copies of the system | The kernel is doubled too, so the choice is made before Linux runs, by the board's own boot loader |
| A way back | A new copy is on trial. If it crashes, hangs, or cannot be reached over the network, the board must return to the old one with nobody there |
| Card and SSD | The disk has another name on each. The system finds out at every start which one it runs from |
| Wi-Fi by itself | The same signed image goes on every robot, so neither the name of the network nor its password is in it. Both are typed once, reach one card, and move to a place only the system can read |
| Proof | The finished image is opened and checked before anybody writes it to a card |

## One evening to the next

| When | What |
|---|---|
| 28 December, 23:04 | The first version is committed: two copies, the boot choice, a build of its own |
| Around midnight | The trial of a new copy, and tests that play crashes, restarts and power cuts |
| The next morning | An image that passes its checks, and a script that writes the card on the Mac |
| Afternoon | One image for card and SSD, and an installer from the one to the other |
| 18:52 | The board starts from the card, joins the Wi-Fi without a cable, and lets us in |
| 20:54 | The new image, for card and SSD, is built and passes its checks |
| 21:47 | Installed on the SSD in under three minutes. The card comes out, and the board starts from its SSD |
| 22:34 | The first update, sent over the Wi-Fi: written in 6 seconds, restarted, and accepted about 30 seconds later |

The AI did other work on the platform in between. What kept the thread was not its memory, which is limited and was condensed on the way. It was
what stood in writing: the code, the tests, the notes, and a list of what a real board still had to prove.

---

## And a second computer inside

The robot has two computers. The Raspberry Pi runs Linux and does the thinking. A small chip, an ESP32, will drive the motors: it runs its own
firmware on a real-time system (FreeRTOS), because a motor must stop in time, also when Linux is busy or has crashed.

So one robot needs two builds, by two different tool chains, and they must fit together:

| | Raspberry Pi 5 | ESP32 |
|---|---|---|
| Runs | Linux, built from source with Yocto | Firmware on a real-time system |
| Its job | Seeing, planning, network, updates | Motors, sensors, and stopping in time |
| How new software gets in | A signed package over the Wi-Fi | Through the Pi, over USB |

On the first robot one signed package carries both, and the Pi writes the chip's firmware at every start, so the two are always in step
([how that works](robot-software.html)). The new robot has other wiring, and its real firmware waits for measurements on its motors. Until then the
image leaves the chip alone, on purpose: the wrong firmware could switch the wrong pin.

**Its first words.** The same evening the owner asked for something small: let the blue light on the chip morse "hello world".
Written, tested without the chip, built on the Mac, sent over the Wi-Fi to the Pi and from there into the chip:

```
.... . .-.. .-.. ---   /   .-- --- .-. .-.. -..
```

The AI read the same words over USB, every 17.7 seconds, just as the arithmetic said. It could not see the light. The owner could: it blinks.

---

## Eight mistakes, and what caught them

| The mistake | What caught it |
|---|---|
| The check of a new copy used an option that the board's small toolbox does not have | A look into the finished image, before any board |
| The part that finds the disk took the name of a whole disk for a partition | A test |
| The AI said the board would start from the card. It was set to try the SSD first | Reading the board's own setting |
| The card script rejected **two good cards** | The owner's evening, then a virtual card |
| The repaired card script crawled, because one small Mac command is very slow | The same virtual card |
| The SSD installer used another option the board's toolbox does not have | Trying its commands on the real board, without writing |
| The AI wrote on this page that the image was locked better than it is | A line in the image's own check, read before publishing |
| The AI thought the first update had failed. The board was fine, at a new network address | Looking for its network card, not for the old address |

**The two cards are the best lesson.** The script wrote the image, read it back and compared. As soon as the writing ended, the Mac saw new
partitions, opened them and changed about 1,300 bytes. The check was right, the cards were fine, and the script said stop.

That script had never been run from start to end on a stand-in. On a virtual card the cause was clear within minutes, but
not at the first attempt: the virtual card passed, because the Mac had not opened it. **A stand-in must behave like the real thing.** The
repair: the script writes the table of partitions last, so the Mac has nothing to open until the check is done.

**Two more are worth a line.** The page said "only a key opens it" when anybody on the same Wi-Fi could log in. Closing that became the
first update. And after it the board seemed lost for six minutes: each copy of the system had introduced itself to the router as another machine.

The first and the sixth mistake are the same one, made twice in a day. The AI knew the lesson in one place and did not carry it to the next.

---

## What this says about AI, at the end of 2026

**What it carried.** Kernel, boot loader, update system, disk layout, radio, build system and three kinds of command line, held together as one
job for a day. It wrote the tests as well as the code. Nobody told it to try things on a stand-in first; it did, and that is why the
real board started at the first try.

**What it did not.** It was wrong with confidence about the boot order. It repeated a mistake it had already fixed. It can write to a disk, but
it cannot see that a card is in the wrong slot.

**What stayed with the person.** What to build. What may be erased. Every password. The hardware. And asking "twice, on two different cards?",
which was the clue.

## The real change: what is worth starting

> It would have taken me months, if I had ever completed it. In fact I would probably never have considered it at all.
>
> *The owner, the same evening*

The time saved is the smaller half. **The larger half is the list of things nobody would have started**: too big, too complicated, too many
things to learn first. That list is now worth reading again.

Marty Cagan puts it as knowing what has [only just become possible](https://www.svpg.com/the-most-important-thing/): that is where the best
options come from. In the words of his [four risks](product.html#four-risks), AI has lowered one, whether we can build it. It says nothing about
whether anybody wants it, can use it, or will pay for it. Those three now decide more, not less, because "too hard" is a weaker excuse.

So the question to ask of an old idea is no longer only "can we?". It is "why did we drop it, and is that still true?"

## If you want to try this

1. **Say what must be true, not how.** One sentence was enough to start.
2. **Ask for the whole thing on a stand-in**, from start to end, with a damaged case too. A check that never said no proves nothing.
3. **Try each command where it will run.** The same name is not the same command.
4. **Keep the passwords and the erasing.** Type the one, approve the other.
5. **Demand a list of what is not proven.** Ours is below.

---

## What is proven, and what is not (2026-12-29)

| The sentence said | Today |
|---|---|
| Pi 3 | An image that is built and checked every night |
| Pi 4 | **No image yet** |
| Pi 5 from the card | Started on the real board |
| Pi 5 from the SSD | Started on the real board, with the card taken out |
| A/B boot | An update went from A to B on the real board. The way back from a bad one is tested on a computer, not on this board |
| All drivers | Wi-Fi, SSD, the link to the motor computer and the sensor bus are seen. The camera is not tested |
| Joins the Wi-Fi by itself | Yes, and the password is not in the image |
| Fully secure | **No.** Only a key opens it, and updates are signed. But the board does not check that the system it starts is ours, and the data on it is not encrypted, so a lost card or SSD means a new Wi-Fi password |

"Fully secure" is a sentence no honest page can end with. What it can do is say what is missing.

---

## Read next

- **[AI in development](ai-dev.md)**: the rules this work follows, and what we measure.
- **[The embedded side](yocto.md)**: Yocto for a newcomer, and how an update works step by step.
- **[Lessons](lessons.md)**: more mistakes, kept on purpose.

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
