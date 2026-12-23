# 0028. A world may read a visitor's Spore when the visitor offers it

- **Status:** accepted. [Decision 0029](0029-the-reading-of-0028-confirmed.md) confirms the technical lead's reading as the founder's.
- **Date:** 2026-12-23
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

[Living Society](https://github.com/jasonelias144-svg/Living-Society) is a
layer of small page rules, written by Gemini (AI), that stays in the visitor's
own browser: off until the visitor turns it on, showing what it keeps, and
forgetting it all with one button. It can export part of what it keeps as a
short "Spore" code, and import one. A Spore holds how often the visitor has
come with the layer on; where the slider sits on the midpoint page, a homepage
design for the project's site; and a weight for each of that page's nine
voices (each stands for one part of the project): it grows when the visitor
opens that voice, a little when they open one linked to it, and fades as they
open the others. It also holds five values the
rules learned from how the visitor reads: two that set how much detail to
show, one from their pace and one from how much they have done on the page;
two for whether to go deeper into a topic or suggest its opposite; and one for
which side of the project they lean towards. It holds no name, time or text.
[Open Worlds](https://github.com/jasonelias144-svg/open-worlds) are shared
places where residents and visitors meet.

The founder asked, on 2026-12-23: "How do you see Living Society fitting in to
Open Worlds in particular and the whole site generally?" The technical lead
answered that Living Society is the visitor's private side and Open Worlds the
shared side, and that a Spore the visitor chooses to carry could join them: a
world would meet the visitor with their pace and preferred voices. The lead
also wrote that "the world reads it only when offered, and never writes back
without being asked." A world reading a visitor's Spore changes what happens
to people's data, so whether it may is the founder's question
([P5](../protocols/P5-decisions.md)). The lead asked: "May a world read a
visitor's Spore when the visitor offers it?", with the recommendation "yes,
but only when the visitor offers the Spore, and only for that visit." The
founder's answer covered reading only.

## Options considered

- **A. Yes, when the visitor offers it.** A world reads a Spore only after the
  visitor chooses to give it one.
- **B. Not for now.** Worlds don't read Spores; Living Society stays on its own
  pages.

## Decision

The founder, on 2026-12-23:

> Yes, when the visitor offers it

**A world may read a visitor's Spore when the visitor offers it.**

## How the technical lead applies it

This reading is the technical lead's, put to the founder as an open question
in [STATUS.md](../STATUS.md#open-questions). The founder answered the question
as asked; the second half of the recommendation, "only for that visit", was
not part of the question, so it is applied here as the lead's reading. He may
correct it, through a new record that supersedes this one.

- **Offered means a visitor's act.** The visitor pastes the code or presses a
  button that gives it to the world. A world never reads the layer's stored
  data on its own, even where it could: the project's sites on GitHub Pages
  are served from one domain, `jasonelias144-svg.github.io`, and a browser
  keeps storage by domain, so a world's page published there could reach the
  same browser storage
  ([Living-Society REVIEW-v2.1.md](https://github.com/jasonelias144-svg/Living-Society/blob/main/docs/REVIEW-v2.1.md),
  note 5). Neither Open Worlds nor the project's site (Open-Project-Site) is
  published there yet.
- **For that visit only.** The world uses the Spore while the visitor is
  there, and keeps nothing afterwards: nothing written to storage of its own,
  nothing sent to a server, nothing shown to other visitors or residents, and
  nothing from it entered in the world's log.
- **Worlds the project serves.** The decision covers worlds the project serves
  itself, from code it has reviewed, whoever built the world. A world operated
  by someone else, such as a neighbor joined through Open Worlds'
  [federation protocol](https://github.com/jasonelias144-svg/open-worlds/blob/main/wayfarer/hosted/federation/protocol.md),
  can't be checked to keep nothing, so it isn't covered.
- **Anything more is a new question for the founder.** Sharing a Spore with
  others in a world would make something personal public, which always waits
  for the director's word ([NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md)). Keeping a Spore after
  the visit, sending it to a server, or a world writing a Spore back to the
  visitor's layer are questions of intent under
  [P5](../protocols/P5-decisions.md) and
  [P8](../protocols/P8-access.md#peoples-data). Writing back would change what
  is kept about the visitor, and could switch their layer on, so the lead's
  earlier "never writes back without being asked" is not taken as approved.

## Consequences

- Living Society's rules leave adopting the Spore format to each app's lead.
  For Open Worlds that is the technical lead, who may now build a prototype
  in which a world reads an offered Spore. It goes through its own reviewed
  pull request, in Open Worlds, against this record.
- The visitor's layer itself doesn't change: it stays off until the visitor
  turns it on, and forgets everything with one button.
- The prototype's pull request also records the founder's words in Open
  Worlds' STATUS.md and updates its docs/FUNDAMENTALS.md on privacy. At the
  same time, a pull request in Living Society corrects "No other app reads it
  yet" in its AGENTS.md. Gemini's `src/spore-store.js`, which says "No other
  app reads spore-v1 yet", stays as written, changed only as Living Society's
  rules for Gemini's files allow.
- In the prototype, the world uses the Spore in the visitor's browser only,
  and adapts only the visitor's own view: what a world does differently for
  one visitor would show the Spore's content to anyone else who could see it.
- A world showing the visitor a new code to import goes beyond reading, so the
  prototype doesn't do it. If it is wanted, it is put to the founder with the
  question of writing back.
- The reading above is asked in STATUS.md as an open question.

## Dissent

None recorded.
