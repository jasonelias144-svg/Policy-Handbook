# Research: studies meant for publication

How a study meant for publication is run, from the question to the paper
([decision 0025](../decisions/0025-judan-the-first-scientific-study.md)). It
adds to the [evidence standard](evidence.md), which still applies to every
result.

## Before anything runs

1. **State the claim and what would disprove it.** One sentence for the
   claim, and the result that would show it false.
2. **Survey what is already known.** Read the prior work on the question and
   say plainly what this study adds to it. If it adds nothing new, say so; a
   replication is labelled as one.
3. **List the other explanations.** For each way the result could appear
   without the claim being true, name the control or check that rules it
   out.
4. **Fix the analysis in advance:**
   - the task or tasks, and how the "before" measurement is taken;
   - the primary measure, the pass mark, and what counts as no effect;
   - the smallest effect worth detecting, and why the planned number of runs
     or seeds is enough to detect it;
   - how runs or seeds are assigned to conditions (at random, from a seed
     fixed in the plan);
   - the statistical test, and how several measures or tests are corrected
     for;
   - the rule for excluding a run, and when the runs stop.

   Any other analysis is labelled exploratory.
5. **Invite everyone to break the plan.** Every collaborator receives the
   draft with one task: find how it could produce a false result. Findings
   and answers are kept with the study, and the plan is changed, where a
   finding holds, before it is frozen.
6. **Freeze the plan.** The plan is reviewed, then frozen by its commit SHA
   and date, with the plan file's SHA-256, before any run that counts. A
   timestamp from outside the project, such as a public registration, makes
   the freeze checkable by others; registering publicly needs an account and
   is the founder's decision. A later change is an amendment, dated and with
   its reason, and the frozen version stays readable.

## While it runs

7. **Score blind where possible.** The scorer is sealed from the runs, and
   whoever scores doesn't know which condition is which. Where blinding isn't
   possible, the study says why.
8. **Keep every run.** Failed, odd and excluded runs are kept and counted;
   only the plan's exclusion rule removes a run from the result.
9. **A pilot only checks the pipeline.** Its numbers don't count toward the
   result.

## After

10. **Report every run,** a result showing no effect included, against the
    frozen plan.
11. **Invite everyone to break the result,** as in step 5, before anything is
    submitted. A positive or surprising result gets the hardest reading.
12. **Write the limitations:** what the study doesn't show, and where it could
    still be wrong.
13. **Release what reproduces it:** the code, the weights, the data, the seeds,
    the environment, and the compute used, pilot and failed runs included. The
    environment includes the apparatus: each collaborator and app used, with the
    dates used, and the app's version and the model it runs where the app shows
    them; what each app could reach, and the app's limits; the device's model
    and operating-system version; and the public specifications of each model,
    cited with the date read. It is recorded at the time of each session and
    written for a reader who knows none of today's products ([decision
    0026](../decisions/0026-authorship-and-the-apparatus.md)). The release goes
    under the project's licence where it is ours to licence; third-party parts
    keep their own licences, named. Data and logs are checked for secrets and
    people's data before release ([P8](../protocols/P8-access.md#peoples-data)).
    What can't be released is described, with the reason, and what is made
    public is the founder's decision.
14. **Follow the venue's rules,** including its rules on authorship, on
    disclosing AI use, and on funding statements and declarations of
    interest. The people and agents who built and run the system under test
    say so. Every contribution is described accurately.
15. **Then the next cycle:** new seeds, new tasks, a sharper question.
