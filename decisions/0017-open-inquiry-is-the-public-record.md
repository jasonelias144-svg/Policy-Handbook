# 0017. Open Inquiry is the project's public record

- **Status:** accepted
- **Date:** 2026-12-20
- **Decided by:** founder, Jason
- **Recorded by:** Claude, technical lead

## Context

Open Inquiry began on 2026-11-28 as a private repository that documents how
the project works: its method, its history and the conversations it came
from. On 2026-12-16 Codex built a public edition of it, and of five other
private repositories, inside this handbook (`open-inquiry/`, 1,800 files).
On 2026-12-20 the project became public by default
([decision 0016](0016-public-by-default.md)), and the same day the founder
set out Open Inquiry's place:

> And keep in mind we want Open-Inquiry or an associated repo to store all
> our methodology studies for the whole project. This should be the most
> public, so once all the private date is removed or redacted officially,
> somehow, that should be most public. It is where we say how we have done
> what we have done and present it for others to reproduce. So Open-Inquiry
> may be the most important repo, as the knowledge from all other repos
> should feed into that repo, as our whole project paper work and logistics
> and history and goals and everything should be public, once the private
> information has been removed or redacted.

## Options considered

Where the public record lives is a technical choice (the founder asked for
"Open-Inquiry or an associated repo"):

1. **Leave it in the handbook**, where Codex's edition is now. It works
   today, but it puts a 249 MB library inside the project's rules, and the
   name Open-Inquiry still points to the private repository.
2. **A new public repository named Open-Inquiry**, started from Codex's
   edition with its history, so their authorship stays. The private
   repository is renamed `open-inquiry-private`, the pattern Open Worlds
   already uses. *Recommended.*
3. **Clean the private repository and make it public.** Not possible: its
   history holds the full conversation records, and GitHub keeps every past
   commit, including those of closed pull requests.

## Decision

**Open Inquiry is the project's public record of how its work is done, and
the most public part of the project.** It holds the methodology studies for
the whole project. Every repository's knowledge feeds into it, and the
project's paperwork, logistics, history and goals go there once private
information has been removed or redacted.

It lives in its own public repository (option 2). Creating that repository
and renaming the private one need the founder's account; until then the
edition stays in this handbook.

## Consequences

- **What goes in:** each repository's account of how its work was done and
  how to reproduce it, its results with the commands that produce them, the
  methodology studies, the project's history, goals and paperwork, and
  public editions of the conversation records.
- **Redaction made official.** Each public edition of a private record is
  built by a script from the original, under written rules: the three
  exceptions of [decision 0016](0016-public-by-default.md) and the check on
  other people's rights. A change log names what kind of thing was removed
  at each place without repeating it, and anyone holding the original can
  rebuild the edition byte for byte. The originals, and the ledger linking
  them to the public files, stay in `open-inquiry-private` and in the
  Drive's `Private-Records/`.
- **How the other repositories feed it.** Each keeps its own code and
  records, and adds a method page that Open Inquiry's portfolio map links
  to. A check lists the repositories that have none.
- **Codex's edition is the starting point.** Nothing in it is redone without
  a reason, and its guides keep their authors. Once it moves, the handbook
  keeps a pointer.
- **The handbook stays the rules.** Decisions, protocols and standards stay
  here; Open Inquiry links to them rather than copying them.

## Dissent

None recorded.
