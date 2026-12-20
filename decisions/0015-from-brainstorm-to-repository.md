# 0015. From brainstorm to repository: how work moves between conversations, the Drive and GitHub

- **Status:** accepted
- **Date:** 2026-12-19 to 2026-12-20 Pacific; recorded 2026-12-20 UTC
- **Decided by:** founder, Jason
- **Recorded by:** Claude, technical lead

## Context

Work now reaches the repositories from six collaborators, and only two of
them, Claude and Codex, can reach GitHub. Gemini works in the shared Google
Drive. DeepSeek and the ChatGPT app work through the founder, who carries
files and records between conversations. In December the founder settled
three things about how that flow works.

**Brainstorms.** After reading Claude's first run of the Mycelia code, the
founder explained his method with DeepSeek:

> What I have learned is that providing confident encouragement leads to
> better work or new ideas. They may not work right away, but the DeepSeek
> conversation records are where new ideas can be explored freely, and
> whatever code that comes out is already an added bonus. And even if some
> ideas just won't work, or if they did, would add not benefit, that's fine,
> they are just brainstorm sessions. Then I take the DeepSeek records to
> Gemini, ChatGPT, Codex, and you. But through the conversation that arise
> from those discussions we get more structure or aligned with the current
> project code.

**The Drive.** With Claude back, the founder told Codex that "we are going to
use the Google Drive to correspond to the project repos, as an accessible
workspace for all project collaborators". He then made a Drive folder for each
repository in current development, and described it to Claude as the place
"where we can share project files before uploading to GitHub, a space in
between the conversation and the repos, but with an overall file structure
that allows for a correspondence of folders and repos. It is also an
alternative to keeping private repos to store private project records."

**Who does what.** "Now that Claude is dealing with the repo, that frees us up
to pursue the music full speed": Codex and the founder lead the music
research, and Claude looks after the repositories.

## Options considered

None. These are the founder's working methods, recorded as he described them.

## Decision

Work moves through three stages, each with its own purpose:

1. **Conversations generate.** Some conversations are deliberately
   exploratory, the DeepSeek records above all. Ideas are followed freely and
   with confident encouragement. Code that comes out of them is a bonus, not
   a deliverable, and ideas that fail have still done their job.
2. **The Drive holds work in between.** Each repository in current
   development has a matching Drive folder for files on their way to GitHub,
   for large files, and for private records, open to every project
   collaborator. Files there are proposals: nothing on the Drive is a
   decision or an approved change.
3. **GitHub holds what is tested and reviewed.** Code, reviews and decisions
   are recorded in the repositories under the handbook's rules
   ([P3](../protocols/P3-changes.md), [P4](../protocols/P4-review.md),
   [P5](../protocols/P5-decisions.md)). A file copied from the Drive names
   where it came from.

Between the first stage and the third, the other collaborators give the ideas
structure and fit them to the existing code.

## Consequences

- **Reviewing brainstorm code.** Code from an exploratory record is read as a
  source of ideas. When it is run for the first time, the result says which
  parts held, which did not, and what was never run, as Mycelia's
  [first-run note](https://github.com/jasonelias144-svg/Mycelia/blob/main/docs/WHAT_THE_FIRST_RUN_SHOWS.md)
  does. That is a starting point for the next stage, not a verdict on the
  brainstorm. The honesty rules still apply: a claim from a brainstorm is
  never reported as a result until it has been run and checked.
- **Encouragement stays in the conversation.** The confident tone is part of
  the method in the generating stage. Repository documents keep to measured
  claims ([writing standard](../standards/writing.md)).
- **Private records.** Private project records can live in the Drive instead
  of in private repositories. Anyone with Drive access can read them, which
  includes every collaborator the founder has given access to, so the
  repositories' privacy rules (P8) decide what goes there as much as what
  goes on GitHub.
- **Relay.** Collaborators without repository access receive work as files,
  through their Drive inbox or from the founder, and their answers come back
  the same way. Claude and Codex bring accepted work into the repositories,
  with credit to its author ([decision 0008](0008-credit-is-authorship.md)).
- The Drive's own conventions (inboxes, receipts, file names, the 7 MB file
  limit) are in its root README and may change without a new decision.

## Dissent

None recorded.
