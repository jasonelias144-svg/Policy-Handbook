# Evidence: what counts as a result

What the technical lead checks before a claim about how something performs
(a result) goes into a pull request, a `STATUS.md`, a README, a report or the
public record ([P4](../protocols/P4-review.md)). It applies to code, models, circuits and
methods alike, whoever made them, a person or an AI. Each rule names the
lessons it came from ([LESSONS.md](../LESSONS.md)), so anyone can see why it
exists.

## Say what kind of claim it is

Every claimed result is one of four kinds, and says which:

| Kind | What it means |
|---|---|
| **Measured** | Produced by running code at a named commit, with the command and the output kept. |
| **Set by the code** | The code fixes the outcome: a table, a constant, a contender that reads the answer. It shows the harness works, nothing more. |
| **Predicted** | Expected, not run. Never reported as a result. |
| **Not checked** | Stated by someone, and not yet verified here. |

## What this does not cover

- **Exploration and brainstorms** are welcome as they are. The rules apply
  when a result is claimed from them.
- **Records kept as written** ([decision 0015](../decisions/0015-from-brainstorm-to-repository.md))
  stay as written. A claim drawn from one is labelled like any other.
- **Studies meant for publication** also follow the
  [research standard](research.md).
- **Which numbers appear on the public site** is decided separately, by
  [decision 0023](../decisions/0023-numbers-on-the-public-site.md): none by
  default. This standard still governs every number the site does post.

## Rules

1. **Run it before reporting it.** A result names the commit, the command, the
   environment (versions, seeds, and threads where they matter) and the
   output or its SHA-256. An output nobody ran is a prediction, however
   detailed. *(L-0001)*
2. **A check must be able to fail.** When you add a test or a check, break the
   thing it guards once, on purpose, and see the check fail. Say so in the
   pull request. A check that has never failed may be checking nothing.
   *([troubleshooting 002](../troubleshooting/002-a-test-that-could-not-fail.md); L-0004)*
3. **The contender never sees the answer.** Nothing under test may read the
   label, the hidden state or the scorer's key. Check this by searching the
   code, and by a test that changes the hidden answer while leaving everything
   the contender observes alone. *(L-0002)*
   - Score a trivial baseline too, one that can't know the answer. If it does
     well, the benchmark has a shortcut. *([troubleshooting 001](../troubleshooting/001-a-benchmark-with-a-shortcut.md))*
   - Test the scorer itself on cases whose answers you know. *([troubleshooting 005](../troubleshooting/005-scoring-one-character-early.md))*
4. **Compare fairly.** A baseline gets the same information, budget and tuning
   effort as the contender, and isn't written to lose. Where the best possible
   result can be computed, report results against it. *(L-0002)*
5. **A decision credited to an agent comes from an agent.** Whatever is
   credited to participants, residents or a model must come from a model or
   learner that actually ran, with its source recorded. A fixed list or a
   constant is not a decision. *(L-0003)*
6. **Predict first, test once.** For a comparison, a benchmark or a
   competition entry:
   - write the prediction before the final run;
   - develop on one set of seeds or data, and test on held-out ones, used once;
   - report intervals where results vary, and the number of attempts;
   - report a result that shows no difference like any other.

   *(L-0009)*
7. **The official checker decides.** Where an official verifier or gate exists,
   it decides whether a result counts, not our own version of it. Run it the
   way the official process does, every salt or seed included. *(L-0009)*
8. **Reproduce from a clean copy.** Pin versions and keep one documented
   command. Where a run is cheap, the reviewer reruns it from a fresh clone,
   not from the author's working copy. For paid, long or one-time runs, keep
   the logs and outputs so they can be checked instead. Name any known source
   of variation between runs.
   *([troubleshooting 004](../troubleshooting/004-library-versions.md), [006](../troubleshooting/006-results-change-with-thread-count.md))*
9. **Copied work keeps its provenance:** where it came from, its SHA-256, and
   what was changed and why. In a repository that copies many files, a check
   script verifies the record, as Melopoetics and MycoNet do with their
   `PROVENANCE.json`. For a single small copy, the commit message is enough.

## In reports

- A results table says which kind each figure is.
- Keep failed attempts, and say how many attempts there were.
- When a result changes, correct the record where the old one was stated,
  with the date. Don't leave the old figure standing elsewhere.
