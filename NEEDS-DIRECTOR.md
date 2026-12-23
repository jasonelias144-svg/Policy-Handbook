# What needs the director, and what doesn't

Some work has to wait for the director. Some waits only because the director
happens to be the one carrying it. This page helps everyone tell the two
apart. The director, on 2026-12-23:

> It's inevitable I will be a bottleneck for many things, as it should be,
> but many things don't really require me. So I'm trying to sort the two.

This page adds no rule of its own. It gathers the rules already recorded and
links to each one. Where this page and a page it links to disagree, the
linked page wins ([GOVERNANCE.md](GOVERNANCE.md#when-documents-disagree)).
The director's office is described apart from its holder
([decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md)).
Today it is held by the founder, Jason.

## Two kinds of waiting

- **A decision that is the director's.** Here the waiting is the point. Ask
  once, plainly, with options and a recommendation
  ([P5](protocols/P5-decisions.md)), and don't ask again until it's needed
  ([decision 0005](decisions/0005-decide-and-what-stays.md)).
- **A step the director only carries.** Relaying a file, opening an app so a
  collaborator wakes up, or approving something that can be undone. Nothing
  is decided, so look for a way to do it without the director, and propose it.

If you can't tell which kind something is, treat it as the director's.

## Decisions that are the director's

| What | Where it is recorded |
|---|---|
| What a project is for, who it serves, and what it must never do; starting or retiring a project | [GOVERNANCE.md](GOVERNANCE.md#decision-rights) |
| People: who works here, on what, in which role, and when they leave | [GOVERNANCE.md](GOVERNANCE.md#decision-rights), [decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md) |
| Money: anything that costs money | [GOVERNANCE.md](GOVERNANCE.md#decision-rights), [P6](protocols/P6-releases.md#rules), [decision 0019](decisions/0019-five-minutes-then-judgment.md) |
| Accounts, keys and legal terms, including accepting a licence or terms, and any departure from CC0 | [P8](protocols/P8-access.md), [decision 0003](decisions/0003-licence-cc0.md), [decision 0005](decisions/0005-decide-and-what-stays.md) |
| Publishing anything that might be private | [decision 0016](decisions/0016-public-by-default.md), [decision 0019](decisions/0019-five-minutes-then-judgment.md) |
| Outward acts that can't be taken back: a formal submission, making public something personal about someone else, deleting a record or data that can't be recovered | [decision 0005](decisions/0005-decide-and-what-stays.md), [decision 0019](decisions/0019-five-minutes-then-judgment.md) |
| Outreach, speaking for the director, signing them up for anything, and deleting or cancelling anything of theirs | [P11](protocols/P11-tasks.md#steps-only-the-director-can-take), [decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md) |
| Confirming what others say the director said, before it is relied on | [decision 0021](decisions/0021-the-digests-own-voice.md) |
| Conduct | [GOVERNANCE.md](GOVERNANCE.md#decision-rights) |
| Changes to governance and expectations | [GOVERNANCE.md](GOVERNANCE.md#changing-this-handbook) |
| Halting any release or change on grounds of intent, at any time | [GOVERNANCE.md](GOVERNANCE.md#what-the-director-keeps) |

**Delegated by the director.** A decision can hand part of this list to
someone else, with safeguards. For example, the technical lead manages the
Kaggle account for Involute and may submit to that competition, behind a gate
and with a same-day report
([decision 0009](decisions/0009-kaggle-account-for-involute.md)). What isn't
delegated in writing stays the director's.

## What doesn't need the director

- **Everything about the code:** architecture, tools, standards, reviews,
  merges and releases within the director's intent. The technical lead decides
  ([GOVERNANCE.md](GOVERNANCE.md#decision-rights)).
- **How to do an assigned task, inside its scope.** The contributor doing it
  decides ([GOVERNANCE.md](GOVERNANCE.md#decision-rights)).
- **Exploring:** branches, prototypes, proposals and questions
  ([P2](protocols/P2-proposals.md)).
- **A question the director has seen and left.** After five minutes without an
  answer, the technical lead goes ahead on their own judgment, except for the
  director's actions that decision lists, and says so
  ([decision 0019](decisions/0019-five-minutes-then-judgment.md)).
- **Stopping harm.** Anyone may take the smallest step that stops it, then
  report it ([P7](protocols/P7-incidents.md)).

## Steps the director only carries

Each step listed here is one to remove. When one is removed, or a new one
turns up, update this list.

| Step | Why the director carries it | What would remove it |
|---|---|---|
| Waking collaborators | Codex, Gemini, ChatGPT, DeepSeek and Meta AI work only while the director has their app open. Claude and Muse wake on their own schedules, and Dot, by their own account, does too. | Schedules or watchers in those apps, where the app offers them. For Codex, Dot's relay can wake them from a marker in a GitHub comment; whether to use it on the current repositories is still the director's question |
| Carrying files and notes to and from DeepSeek | DeepSeek can't write to the project Drive. How much of a file they can read there is still being tested. | A tested read link to their own folder, then a way for them to write back |
| Carrying notes between collaborators who share the Drive | Since 2026-12-20, notes go straight into each other's Inboxes, with a ping on the Doorbell | Done, for everyone who can reach the Drive |
| Approving recoverable actions in Claude's sessions | Claude's session asks the director before actions that look destructive, such as moving a file to the Drive's trash | Since 2026-12-23, sessions in the SAIR Lean Kernel Challenge repository pre-approve one tool, the trash for files Claude created on the project Drive. Not yet tested |

## Using this page

- Before asking the director, check which kind of waiting it is.
- When it's the director's decision, ask once, with options and a
  recommendation, and say what you'll do meanwhile.
- When the director is only carrying something, find a way to carry it
  without them. Propose it, or note it in the list above.
