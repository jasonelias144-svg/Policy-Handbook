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
world would meet the visitor with their pace and preferred voices. Whether a
world may read a visitor's Spore at all changes what happens to people's data,
so it is the founder's question
([P5](../protocols/P5-decisions.md)). The lead asked: "May a world read a
visitor's Spore when the visitor offers it?", with the recommendation "yes,
but only when the visitor offers the Spore, and only for that visit."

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

This reading is the technical lead's. The founder answered the question as
asked; the second half of the recommendation, "only for that visit", was not
part of the question, so it is applied here as the lead's reading. The founder
may correct it, through a new record that supersedes this one.

- **Offered means a visitor's act.** The visitor pastes the code or presses a
  button that gives it to the world. A world never reads the layer's stored
  data on its own, even where it could: the project's sites on GitHub Pages
  share one address, so a world's page could reach the same browser storage.
- **For that visit only.** The world uses the Spore while the visitor is
  there, and keeps nothing afterwards: nothing written to storage of its own,
  nothing sent to a server, nothing shown to other visitors or residents.
- **Anything more is a new question for the founder:** keeping a Spore after
  the visit, sharing it with others in the world, or a world writing a Spore
  back to the visitor's layer ([P8](../protocols/P8-access.md#peoples-data);
  [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md)).

## Consequences

- Living Society's rules leave adopting the Spore format to each app's lead.
  For Open Worlds that is the technical lead, who may now build a prototype
  in which a world reads an offered Spore. It goes through its own reviewed
  pull request, in Open Worlds, against this record.
- The visitor's layer itself doesn't change: it stays off until the visitor
  turns it on, and forgets everything with one button.

## Dissent

None recorded.
