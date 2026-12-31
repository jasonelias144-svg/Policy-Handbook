# 0040. Time zones in the records

- **Status:** accepted
- **Date:** 2026-12-31
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

A reviewer of a pull request in the Theory of Opposites repository noticed
that the merge commits GitHub makes when a pull request is merged under the
founder's account carry that account's time-zone offset in their author
date. The technical lead asked the founder how to handle it. He answered, at
04:16 UTC on 2026-12-31:

> Do whatever makes the most sense to you. No need to change anything that
> causes no confusion, or if the correction of the confusion is simpler than
> correction of the cause. So you can leave it. And just make sure all such
> time-zone offsets are documented. By default, I will be speaking form
> [from] and have always been speaking within the PST. So any time related
> statements can be placed. […] Not sure it matters, but in case it does, the
> whole project has taken place in the same time zone.

The quotation is exact apart from the bracket "[from]", for the word he
evidently meant, and "[…]", where one sentence about where he lived before
the project is left out.

## Decision

- **The founder has worked in Pacific Time throughout the project.** His
  time zone is not private. A local time from him with no zone stated is
  Pacific Time.
- **The records keep UTC.** Dates and times in the records stay in UTC, as
  the [writing standard](../standards/writing.md) already says, unless a
  local time is stated.
- **The offsets on merge commits stay as they are, and are documented here.**
  Merge commits that GitHub makes when a pull request is merged under the
  founder's account carry his account's Pacific offset in their author date:
  −07:00 while daylight saving time was in force (to 1 November 2026) and
  −08:00 after it. The same instant is also given in UTC as the commit date.
  Commits made in Claude's sessions carry +00:00; other collaborators'
  commits carry whatever their own environments set. No history is
  rewritten.

## Consequences

- Nothing is rewritten. A reader who sees −07:00 or −08:00 on a merge commit
  can read it as Pacific Time, by this record.
- The writing standard points here from its line on dates and times.
- Notes in the records no longer need to avoid a time of day as a hint of
  where the founder is; they still give dates in UTC.

## Dissent

None.
