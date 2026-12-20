# Lessons

What the work has taught us that should change how we work, and what became
of each lesson ([P10](protocols/P10-lessons.md)). Add a row when you learn
something; the technical lead folds the open ones into the standards once a
month. Problems others are likely to meet also get a
[troubleshooting](troubleshooting/README.md) entry.

Status is `open`, `adopted` (with the rule that now holds it), `declined`
(with the reason) or `kept open`.

| # | Date | Where | What happened | What it suggests | Status |
|---|---|---|---|---|---|
| L-0001 | 2026-12-20 | Mycelia; the DeepSeek "Brain" record (Open-Inquiry) | The records gave "expected outputs" for every Brick, but DeepSeek's app can't run code, and none had been run. When run, Mycelia passed 377 of 480 tests, and several central claims failed. | An output nobody ran is a prediction, however detailed. | adopted: [evidence](standards/evidence.md) rule 1 |
| L-0002 | 2026-12-20 | Glion, Crucible comparisons from Brick 194 | The contenders read the true regime, and per-depth tables put the peak at depth 3. The verifiers passed, but they only showed that the code produced its own numbers. | The contender must never see the answer. Baselines must get the same information. Measure against the best possible where it can be computed. | adopted: [evidence](standards/evidence.md) rules 3, 4 |
| L-0003 | 2026-12-20 | Glion, councils from Brick 297 | Councils "unanimously ratified" Blocks, but the proposals were a fixed list and the vote a constant. | A decision credited to an agent must come from an agent that ran. | adopted: [evidence](standards/evidence.md) rule 5 |
| L-0004 | 2026-12-20 | [Open-Inquiry #1](https://github.com/jasonelias144-svg/Open-Inquiry/pull/1) | The starter-kit check passed when a file in the kit other than a lesson was changed. The independent review found it by breaking the file on purpose. | Break what a check guards once, and see it fail. | adopted: [evidence](standards/evidence.md) rule 2; [code](standards/code.md#tests) |
| L-0005 | 2026-12-20 | [policy-handbook #36](https://github.com/jasonelias144-svg/policy-handbook/pull/36) | A compiled Python file was committed with `git add -A` after running a check. It held the session's local path. The independent review caught it before merge. | Generated files never go in; stage by name, keep a `.gitignore`. | adopted: [code](standards/code.md#tests) |
| L-0006 | 2026-12-20 | The private repositories' examination (decision 0016) | A pattern scan of every commit found nothing private in the Theory of Opposites. But Codex's earlier public edition had held back its first drafts and some letters for reasons no pattern catches. | Before publishing, read what earlier reviewers held back and why. A scan is a first pass, not the decision. | adopted: [P9](protocols/P9-repositories.md#renaming-or-making-public) |
| L-0007 | 2026-12-20 | Open-Inquiry's rename | After the private Open-Inquiry was renamed and a new public one took the name, a local copy of the private records still pointed at the old address, now the public repository. It was repointed before anything was pushed. | After a rename, repoint every local clone at once. | adopted: [P9](protocols/P9-repositories.md#renaming-or-making-public) |
| L-0008 | 2026-12-20 | Wayfarer-Commons, Silver Tide | A request about the public Silver Tide Lane residence was read as covering the private Silver Tide Cove family app. Its files were public for about 20 minutes, then purged from the history. | When a request could cover private material, list the exact files and check them against the request before publishing. | adopted: [P9](protocols/P9-repositories.md#renaming-or-making-public) |
| L-0009 | 2026-11-28 to 2026-12-20 | Involute, own-track rounds 1 to 8 | Each round's score was predicted before submission and checked by the official gate under every salt. Every prediction matched to within 1 in the fifth decimal, and one hidden failure was found and explained. | Predict first, let the official checker decide, test once. | adopted: [evidence](standards/evidence.md) rules 6, 7 |
| L-0010 | 2026-12-20 | Open-Inquiry #1, policy-handbook #36 | An independent review by a fresh session found problems in both: missing required files and the committed bytecode. My own review had missed them. | The P4 rule works. Keep it for every significant change. | no change needed: [P4](protocols/P4-review.md) |
