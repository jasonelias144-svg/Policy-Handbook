# 0028. A world may read a visitor's Spore when the visitor offers it

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

[Living Society](https://github.com/jasonelias144-svg/Living-Society) is a
layer of small page rules that stays in the visitor's own browser: off until
the visitor turns it on, showing what it keeps, and forgetting it all with one
button. It can export what it keeps as a short "Spore" code, and import one.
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
  note 5). Neither Open Worlds nor the site is published there yet.
- **For that visit only.** The world uses the Spore while the visitor is
  there, and keeps nothing afterwards: nothing written to storage of its own,
  nothing sent to a server, nothing shown to other visitors or residents, and
  nothing from it entered in the world's event log.
- **Worlds the project builds and reviews.** A world made by someone else
  can't be checked to keep nothing, so this decision covers the project's own
  worlds.
- **Anything more is a new question for the founder.** Sharing a Spore with
  others in a world would make something personal public, which always waits
  for him ([NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md)). Keeping a Spore after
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
  Worlds' STATUS.md, updates its docs/FUNDAMENTALS.md on privacy, and
  corrects Living Society's "No other app reads it yet". It says whether a
  world showing the visitor a new code, which the visitor imports themselves,
  counts as writing back.
- The reading above is asked in STATUS.md as an open question.

## Dissent

None recorded.
