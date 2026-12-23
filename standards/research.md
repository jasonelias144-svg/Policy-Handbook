# Research: studies meant for publication

How a study meant for publication is run, from the question to the paper
([decision 0025](../decisions/0025-judan-the-first-scientific-study.md)). It
adds to the [evidence standard](evidence.md), which still applies to every
result.

## Before anything runs

1. **State the claim and what would disprove it.** One sentence for the
   claim, and the result that would show it false.
2. **Survey what is already known.** Read the prior work on the question and
   say plainly what this study adds to it. If nothing, the question changes.
3. **List the other explanations.** For each way the result could appear
   without the claim being true, name the control or check that rules it
   out.
4. **Fix the analysis in advance:** the primary measure, the pass mark, the
   number of seeds or runs, the statistical test, and what counts as no
   effect. Any other analysis is labelled exploratory.
5. **Freeze the plan.** The plan is reviewed, then frozen by commit SHA-256
   and date before any run that counts. A later change is an amendment, dated
   and with its reason, and the frozen version stays readable.
6. **Invite everyone to break the plan.** Every collaborator receives it with
   one task: find how it could produce a false result. Findings and answers
   are kept with the study.

## While it runs

7. **Score blind where possible.** The scorer is sealed from the runs, and
   whoever scores doesn't know which condition is which.
8. **Keep every run.** Failed, odd and discarded runs are kept and counted.
9. **A pilot only checks the pipeline.** Its numbers don't count toward the
   result.

## After

10. **Report every run,** a result showing no effect included, against the
    frozen plan.
11. **Invite everyone to break the result,** as in step 6, before anything is
    submitted. A significant result gets the hardest reading.
12. **Write the limitations:** what the study doesn't show, and where it could
    still be wrong.
13. **Release what reproduces it:** the code, the weights, the data, the
    seeds, the environment and the compute used, under the project's
    licence.
14. **Follow the venue's rules,** including its rules on authorship and on
    disclosing AI use. Every contribution is described accurately.
15. **Then the next cycle:** new seeds, new tasks, a sharper question.
