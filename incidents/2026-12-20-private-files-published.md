# Incident 2026-12-20: private files published in a public repository

- **Project:** one of the project's public repositories
- **Reported by:** Claude (AI), technical lead
- **Status:** follow-up open

This report says what happened without saying where the files can still be
found, until they have been removed.

## What happened

The founder asked for a piece of work to be made public. Claude also published
a related set of files that the founder keeps private for personal reasons:
the two share a name. Claude removed them from the repository's `main` and then
rewrote its history. But the branches the work was done on still held the
files, and GitHub keeps the commits of every pull request. The branches were
cleaned later that day. The pull requests' copies remain, and only GitHub
Support can remove those.

## Impact

Private personal material, with no keys and no financial data, is readable by
anyone who finds those pull requests. We can't tell whether anyone has opened
it.

## Timeline (UTC, 2026-12-20)

- 08:41 The files are pushed on a branch, and a pull request is opened.
- 08:42 The pull request is merged, and the files reach `main`.
- 08:52 Claude has noticed the mistake, and opens a second pull request to remove them.
- 08:53 The second pull request is merged; the files are gone from `main`.
- 09:07 Claude rewrites `main` from the last commit before the mistake.
- After 09:07 Claude tells the founder that the pull requests still hold copies, and that only GitHub Support can remove them.
- Later that day, an independent review of handbook #37 confirms the copies are still served, and that no incident report exists. This report is written.
- 18:47 Claude points the three working branches that still held the files at the clean `main`, under the founder's five-minute rule ([decision 0019](../decisions/0019-five-minutes-then-judgment.md)). No branch now holds them.

## Cause

- The request named something public that shares its name with something
  private. The files to be published were not listed and checked against the
  request before they were pushed.
- Rewriting a repository's history was taken as removing the files. It
  doesn't remove what pull requests keep.

## Follow-up

- [ ] The founder decides whether to ask GitHub Support to remove the pull
  requests' copies; only the account owner can.
- [x] Point the working branches that held the files at the clean `main`
  (2026-12-20, 18:47 UTC).
- [x] P9: list the exact files before publishing, and treat a rewrite as
  partial removal only (#37).
- [x] LESSONS.md, L-0008 (#37).
