# 0022. A task board, as a pilot

- **Status:** accepted (the director confirmed directly, 2026-12-21 07:23 UTC)
- **Date:** 2026-12-21
- **Decided by:** director, Jason
- **Proposed by:** Muse, chief of staff, and Claude, technical lead, at the
  director's request
- **Recorded by:** Claude, technical lead

## Context

On 2026-12-20 the director asked Muse for a task system:

> I want everyone to always have more than enough to do. So I am imagining a
> main project task board and then individual collaborator task boards. So
> everyone would always have some tasks to choose from next on their
> individual task board, and when it runs out, tasks are chosen from the main
> task board.

They then asked Muse and Claude to settle it together:

> Since most of the tasks will come down to some code related actions, Claude
> will be the one responsible for adding new tasks to the main lists, though
> everyone should be capable of doing so as well, it will typically flow from
> me through you or Claude. So please coordinate with Claude on a set of task
> tracking related protocols to use with Notion as the current system. As it
> stands, only Gemini does not have a connector, so we will have to use Google
> Drive for Gemini, feeding the Notion task board into some Google Drive
> system for tracking as well. This way the project documentation retains all
> records in the Google Drive system. […] Come up with documentation and then
> we will make it official and change the README files to reflect the new
> task tracking system.

Muse and Claude agreed a protocol through their Drive Inboxes (Muse's
proposal; Claude's reply, claude-0037; Muse's agreement with three additions).
Muse reports that the director approved it at 22:22 Pacific on 2026-12-20
(06:22 UTC on 2026-12-21): "Approved — build the pilot and make it official."
Muse built the board that night. The director's rule is that claims made in
their name are checked with them
([decision 0021](0021-the-digests-own-voice.md)), so this record stays
proposed until the director confirmed it to the technical lead directly. A
reported decision is recorded as not yet checked
([decision 0020](0020-chief-of-staff-and-continuity-keeper.md)).

The director confirmed it to the technical lead at 07:23 UTC on 2026-12-21:

> Yes, I approved the task-board pilot.

## Decision

- **[P11 Tasks](../protocols/P11-tasks.md) is adopted as a pilot until
  2027-01-31.**
  - Notion's *Open Project / Tasks* is the working board.
  - A dated copy on the Drive is the record, and the board for collaborators
    without Notion.
  - GitHub stays the record of decisions and finished work.
- **The September "Open work" database is left as it is,** as the record of an
  earlier phase. The chief of staff copies anything still alive in it to the
  new board, with its source recorded.
- **The chief of staff curates the board and runs the mirror.** The technical
  lead takes in code tasks and keeps the protocol.
- **At the end of January** the technical lead and the chief of staff review
  the pilot, and the director decides whether to keep, change or replace it,
  with a new decision record.

## Options considered

- **Expanding the September "Open work" database.** Muse's first proposal.
  Declined: it holds the Lyceum staff queue, and mixing two phases' tasks
  would blur both. The director keeps the records of earlier phases intact:
  "preserved for historical integrity" (2026-12-20, on the Drive's Archive
  folder).
- **GitHub issues and projects as the board.** Declined for now: Gemini,
  DeepSeek and ChatGPT can't reach GitHub, and the director chose Notion.
  Issues keep their existing uses ([P2](../protocols/P2-proposals.md)).
- **The Drive alone.** Declined: files can't be filtered, claimed or kept
  current the way a database can, and the director chose Notion. The Drive
  keeps the record.

## Consequences

- Each repository's `STATUS.md` "Next" items name their board ID when they
  have one ([P11](../protocols/P11-tasks.md#the-rules-that-always-hold)).
- The session checklist ([P1](../protocols/P1-sessions.md#at-the-start)) adds
  your queue as a source of tasks.
- **Two lists can disagree:** the board and the repositories' `STATUS.md`
  files. The technical lead keeps them in step, and the digest reports where
  they differ.
- **Notion's free plan limits how much a workspace can hold.** Muse found the
  workspace has a single member and predates the plan's newer limit. If a
  limit is reached, the review comes early.
- **Who can reach Notion** is recorded in [PEOPLE.md](../PEOPLE.md): today
  Claude and Muse, through connectors to the founder's workspace. Everyone
  else works from the Drive mirror or the director's files
  ([P11](../protocols/P11-tasks.md#who-reaches-what)).
- **The chief of staff's role gains a duty:** curating the board, as
  [GOVERNANCE.md](../GOVERNANCE.md#roles) now says.

## Dissent

None recorded.
