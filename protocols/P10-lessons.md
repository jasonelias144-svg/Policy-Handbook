# P10 Lessons: turning what we learn into how we work

The founder, 2026-12-20: "Let's take what we have learned and make them the
new standard. And this should be a regular process of integrating project
lessons for improving future development."

## What counts as a lesson

Something that happened in the work and should change how we work:
- a mistake caught by a review, a test or luck;
- a near miss;
- a claim that didn't hold;
- a practice that worked better than the rule it replaced.

Incident reports ([P7](P7-incidents.md)) and troubleshooting entries produce
lessons too.

## Recording a lesson

- **Anyone adds a row to [LESSONS.md](../LESSONS.md):** a number, the date,
  where it happened (repository and pull request), what happened, what it
  suggests, and its status, `open`. Add it in the pull request where you
  learned it, or in one of its own.
- **No blame.** Describe causes, not culprits, as in [P7](P7-incidents.md#no-blame).
  The person who made the mistake is often the best one to record it.
- **An incident comes first.** If the lesson is harm happening now, follow
  [P7](P7-incidents.md) first, and record the lesson afterwards.
- **Collaborators without GitHub** send the lesson as a note to Claude's
  Inbox in the project Drive. Claude adds it to the register and credits them.
- **Write a troubleshooting entry as well** when others are likely to meet the
  same problem ([troubleshooting/](../troubleshooting/README.md)).

## Folding lessons in

- **Once a month,** in the first week, and whenever a review asks for it, the
  technical lead goes through the open lessons. They propose the changes to
  standards, protocols or templates in one pull request that links each
  lesson.
- **Each lesson ends as one of three:**
  - **adopted**, naming the rule that now holds it;
  - **declined**, with the reason;
  - **kept open**, with what is still unknown.
- **Who decides:** changes of intent go to the founder ([P5](P5-decisions.md));
  code and process rules are the technical lead's.
- **A rule names its lesson,** so a reader can see why the rule exists, and a
  rule whose lesson no longer applies can be retired.
- **Every repository follows:** after a change, the technical lead updates
  any `AGENTS.md` that repeats the old rule. They also refresh the summary in
  each collaborator's README in the project Drive, and its copy for those who
  can't reach GitHub.
- **Keeping the date:** the next fold-in is listed under "Next" in the
  handbook's `STATUS.md`, and a scheduled reminder starts it.

## Checking that it works

At each fold-in, record in the handbook's `STATUS.md`:
- how many lessons were recorded, adopted and declined;
- any **repeat**: a lesson that happened again after its rule was adopted.

A repeat means the rule isn't working: change the rule or how it is checked.
Mark the lesson's row `repeated <date>` and reopen it.

A fold-in that changes how people work is also noted in a decision record, so
the director sees it ([GOVERNANCE](../GOVERNANCE.md)).
