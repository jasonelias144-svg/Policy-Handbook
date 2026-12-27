# 0030. The director's approval for GitHub work is delegated to the technical lead

- **Status:** accepted. [Decision 0037](0037-github-delegation-covers-the-technical-team.md) extends it to the GitHub requests of every member of the technical team.
- **Date:** 2026-12-25
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead
- **Builds on:** [decision 0012](0012-claude-technical-lead.md) (the technical
  lead's role), [decision 0020](0020-chief-of-staff-and-continuity-keeper.md)
  (roles described apart from their holders) and
  [decision 0027](0027-conduct-and-governance-wait.md) (what always waits for
  the director)

## Context

On 2026-12-25 the founder brought in Antigravity, Google's agent platform,
with access to the project's GitHub repositories and Drive. (By Antigravity's
own report the same day, they can read and clone the public repositories,
but can't yet push to any.) He then told
Antigravity where their GitHub requests go, and told the technical lead, at
14:16 UTC:

> I have informed Antigravity that I have delegated my approval authority to
> the technical lead role, and with you in that role now, they should direct
> all GitHub related activities or requests directly to you, as technical
> lead, who is authorized to operate under my authority by delegation.

The technical lead set out how the delegation would be read:

- **Covered:** reviews, merges, branches and pull requests, and the
  repository work around them.
- **Still the director's:** purpose, people, money, accounts, and anything
  decision 0027 keeps for him. A request from Antigravity that touches one of
  those is held for him.

## Options considered

- **A. Record the delegation as confirmed,** so the split is written down
  where a later session or a new collaborator will find it.
- **B. Leave it in the conversation,** where they wouldn't.

## Decision

The founder, on 2026-12-25 at 14:19 UTC:

> Yes, I confirm the GitHub work description. That is a clean split. Make it
> official.

**The director's approval authority for GitHub work is delegated to the
technical lead role, for Antigravity's GitHub requests** (whether it reaches
every collaborator's is an open question, below). Antigravity's GitHub
requests and activities (reviews, merges, branches, pull requests and the
repository work around them) go to the technical lead, who approves or
refuses them under the director's authority. Purpose, people, money,
accounts, and anything decision 0027 keeps for the director stay his; a request that touches one of them is held for
him, in the way [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md#three-kinds-of-waiting)
sorts it: a step that always waits for him waits for his word, and a
question of intent is put to him with a recommendation
([P5](../protocols/P5-decisions.md)), and the technical lead decides it only
if it goes unanswered, as decision 0019 describes.

## How the technical lead applies it

- **To the role, not the person.** The founder delegated "to the technical
  lead role", so the delegation passes with the role, as decision 0020
  describes roles.
- **Whether it covers every collaborator's GitHub requests** is the technical
  lead's reading, not yet the founder's: his words told Antigravity where to
  send theirs. It is put to him as an open question in
  [STATUS.md](../STATUS.md#open-questions), and it waits for his word
  ([decision 0027](0027-conduct-and-governance-wait.md)): a yes would widen a
  delegation of his authority and change GOVERNANCE.md's table of decision
  rights, which is a change to governance. Meanwhile, the delegation covers
  Antigravity's requests. Every other collaborator's changes already go
  through the technical lead's review, approval and merge (GOVERNANCE.md).
- **What stays with the director.** Nothing here moves anything GOVERNANCE.md or
  [P11](../protocols/P11-tasks.md#steps-only-the-director-can-take) keeps for
  the director, or anything [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md) lists as
  always waiting for his word, even when it arrives as GitHub work. Among them:
  - starting or retiring a repository ([P9](../protocols/P9-repositories.md));
  - who has access to a repository ([P8](../protocols/P8-access.md));
  - making a private repository public, or the reverse
    ([decision 0016](0016-public-by-default.md), P9);
  - a formal submission, except Involute's Kaggle submissions, which
    [decision 0009](0009-kaggle-account-for-involute.md) delegates
    ([decision 0005](0005-decide-and-what-stays.md), P11);
  - the steps decision 0019 and P11 list as always waiting for his word, such
    as spending money, publishing anything that might be private, and
    deleting data that can't be recovered;
  - accounts, money and legal terms, which GOVERNANCE.md's table of decision
    rights gives the director, and accepting a licence or terms, which
    decision 0005 keeps as his own act.
- **Who made a change.** All agents push through the founder's GitHub
  account, so GitHub's author field can't tell who did the work
  ([P3](../protocols/P3-changes.md#saying-who-made-it)). It shows in each
  commit's `Made-by` line and each pull request's "Made by" field, which
  review checks. The founder, on 2026-12-25 at 13:28 UTC, about Antigravity:

  > And if they do not follow the GitHub guidelines for the repo that you
  > defined, they would just lose access with one button press from my side.
  > Ant pushes would be marked by their source, and we would know where it
  > came from. An accident is understandable. Deliberately disregarding your
  > position at technical lead and trying to by pass would result in
  > immediate redoing of permission for GitHub. Simple as that.

  Withdrawing access is his own act (P8). Whether Antigravity's pushes carry
  any mark of their source hasn't been checked yet.

## Consequences

- GOVERNANCE.md's table of decision rights gains a row for Antigravity's
  GitHub requests, and NEEDS-DIRECTOR.md's "Delegated by the director" lists
  this delegation.
- STATUS.md has the open question on whether it covers every collaborator.
- Antigravity's orientation on the Drive tells them to bring GitHub work to
  the technical lead.

## Dissent

None recorded.
