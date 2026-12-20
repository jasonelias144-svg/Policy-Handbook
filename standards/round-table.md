# The round table

**When the team keeps improving one answer, who is still asking the original
question?** An Independent Explorer takes that question away while a Critic
and a Philosophical Partner work on the current answer. Bring the attempts
together once each has something concrete to show.

This is an optional engineering method for people and AI collaborators. Try
it when a design stalls, a disagreement persists, or the next change would
be expensive to undo. A routine fix can go straight to ordinary review.

## Three roles, as many seats as needed

| Role | Question to ask | Bring back |
| --- | --- | --- |
| **Critic** | If someone else proposed my idea, what would I challenge? | The strongest fair statement of the claim, a counterexample to try and the result that would change my mind. |
| **Philosophical Partner** | What one idea in someone else's contribution could I build on, even if I disagree? | Credit for the idea, one concrete extension and a way to test it. |
| **Independent Explorer** | Given the original need, where would I start? | A first sketch or experiment, what I knew going in and the assumption I chose to vary. |

The roles describe ways of working, independent of who occupies them.
Anyone can pass, change roles or offer another view. One contributor can try all three in turn. If they already know
the favored design, call their attempt an **informed alternative**. A new
session can still inherit the old answer through a worked example or a
summary. Describe what the contributor actually saw.

## Map of a round

```mermaid
flowchart TD
    Q["Write the shared question, limits and test"]
    Q --> D["Current design"]
    D --> C["Critic challenges a claim"]
    D --> P["Partner develops one idea"]
    Q --> E["Explorer drafts separately"]
    C --> R["Reveal drafts and compare assumptions"]
    P --> R
    E --> R
    R --> T["Run the same test on each viable option"]
    T --> K["Record the choice, dissent and reason to return"]
    K -->|New evidence| Q
```

1. **Write two short notes.** Give everyone the same problem, success
   measure, baseline, resource limit and stopping rule. Include known failures,
   safety and privacy limits, permissions and relevant prior art. Keep the
   preferred solution, persuasive arguments and predicted winner in a second
   note for the Critic and Partner. Keep the full project history intact.
2. **Work in parallel.** Invite the Critic to narrow a claim and the Partner
   to expand one possibility. They can trade places. Send the Explorer a standalone
   brief. Let them save a dated first draft before sharing the second note. If working
   alone, try the fresh sketch first. Reaching the same answer is useful.
3. **Compare before combining.** Share the notes and drafts within their
   access limits. Ask which assumptions each path kept, which it changed
   and what each noticed that the others missed. Give everyone a chance to
   correct the account of their position. Preserve the first drafts.
4. **Test the difference.** Apply the agreed checks to the baseline and each
   candidate with comparable inputs and budgets. If the questions diverged,
   record that and design a test for each. Test a hybrid separately. Keep
   failures, ties, costs and untested claims visible. Stop at the agreed limit.
5. **Decide and return.** The person responsible under [P5](../protocols/P5-decisions.md)
   can choose, revise, keep parallel lines open or stop. Record the strongest
   remaining objection and the evidence that would justify another round.
   When it arrives, link back and say what changed. This is a spiral return.

An Explorer gives the question another hearing. Approval still follows
[P4 technical review](../protocols/P4-review.md), including independent
review where required. The table needs neither a vote nor unanimity.

## From NeuroMod to Glion

The founder returned to a question with Gemini (AI). Could several small
specialists work together as one model? Many prompts carried over. An early
follow-up in NeuroMod asked for a comparison of network structures. In the
fresh conversation, the invitation to explore an earlier idea led toward
chemical signaling and eventually Glion. The two paths drew attention to
different engineering questions. This history cannot isolate what caused the
difference or establish which design works better.

NeuroMod’s [engineering register, entry L09](https://github.com/jasonelias144-svg/NeuroMod/blob/c9ae16fb0e6b7c5eda6c57eb9efc9a81f58f59db/study/design/README.md#learning-development-and-agency)
records two ways to revisit a position. The restart itself suggests a third.
A collaborator can return to the problem without inheriting the earlier
answer. Keep the experience of the project available for comparison afterward.

Consider an **Order-1 role**, a job performed by a replaceable model.

- The [NeuroMod role study](https://github.com/jasonelias144-svg/NeuroMod/blob/c9ae16fb0e6b7c5eda6c57eb9efc9a81f58f59db/study/models/README.md#starting-an-order-1-role)
  distinguishes the job's interface from the occupant's learned state. What
  should survive a change of occupant?
- [Glion's swap check](https://github.com/jasonelias144-svg/Glion/blob/442c22ff1545a833950ee5d76534fde91a3596dd/verify_universal_order1_socket.py)
  adds a question about what the replacement costs the surrounding system.
  Scripted functions and assigned costs change a simulated fatigue signal.
  The check leaves real model performance open.
- [Glion's Brick 99](https://github.com/jasonelias144-svg/Glion/blob/442c22ff1545a833950ee5d76534fde91a3596dd/model_avatar/dialectical_philosophy_engine.py)
  models the founder's two practices of self-criticism and developing one
  useful idea from a partner. Its [six-turn check](https://github.com/jasonelias144-svg/Glion/blob/442c22ff1545a833950ee5d76534fde91a3596dd/verify_dialectical_philosophy_engine.py)
  exercises those two roles. The Independent Explorer describes how we can
  organize a fresh attempt outside that simulation.

### A proposed next experiment

**Can a replacement finish an interrupted task without copying the first
model's private state?** This is a worked example. The outcomes are open.

- **Critic.** A successful swap might only show that the second model can
  answer a new request. Interrupt a two-step task after the first step.
- **Partner.** Extend the stable role interface with a short record of
  completed work that the next occupant is authorized to read.
- **Explorer.** Try a different starting point. Can the replacement infer
  what remains by inspecting the shared work product alone?

Use synthetic tasks with known answers. Freeze the tasks, models and budget.
Save the same first-step result for each condition. Check permissions before
sharing any input. Mark an unauthorized path **blocked** and skip it.

Start three fresh sessions of the same replacement model with the same task.
One gets no handoff, one gets the progress record, one gets the shared work
product. Keep the original model’s uninterrupted run for reference. A
successful continuation finishes correctly without repeating step one.
Count restarts separately. Charge preparation and reading to each condition’s
budget. If neither handoff improves continuations over no handoff, keep the
baseline. Break ties between better options by lower cost.

**Dissent to keep.** The work product can hide failed attempts. Reopen with
tasks where that omission might matter.

## What the Explorer added

On 2026-12-16 UTC, after the [first draft of this method](https://github.com/jasonelias144-svg/policy-handbook/pull/29)
was merged, a fresh Codex (AI) participant received only the task, known
limits, baseline, budget and success measure. They had no access to the
three proposed solutions. They independently suggested a progress receipt
kept by the task itself. Their most useful contribution was a way to catch
a misleading success. **If both routes have the same next stop, how do we
know the replacement used the handoff?**

Give the replacement the same request each time. “Choose the next stop on
the posted route.” The map shows two routes. The first stop has already
been chosen. The only extra input allowed is a receipt naming that stop.

| Actual first stop | Required next stop | If both receipts are swapped |
| --- | --- | --- |
| Alder | Bay | The receipt says Birch, suggesting Cove |
| Birch | Cove | The receipt says Alder, suggesting Bay |

A fixed guess can be right in one of the two cases. A rule that consults
the correct receipt can get both right. Swap the labels **only in this
synthetic test** to check that the rule actually uses them. In operation,
a mismatched receipt should stop the handoff.

```python
routes = {"Alder": "Bay", "Birch": "Cove"}
truth = ["Bay", "Cove"]


def hits(answers):
    return sum(a == b for a, b in zip(answers, truth, strict=True))


assert max(hits([guess, guess]) for guess in truth) == 1
assert hits([routes[s] for s in ("Alder", "Birch")]) == 2
assert hits([routes[s] for s in ("Birch", "Alder")]) == 0
```

**Decision for this example.** Keep the paired routes and the swapped
labels as a check on the test design. The Python check counts correct
next stops for explicit rules. It leaves model performance, the cost of a
handoff and full task completion unmeasured. A reasonable objection is that
a shared map showing the current location could make the receipt redundant.
Try that condition before choosing a handoff design.

## Keep a short record

Copy the [round worksheet](../templates/round-table.md) into the proposal
or experiment notes. Summarize only material cleared for that audience.
Use the existing [decision record](../templates/decision-record.md) for a
lasting decision and link the worksheet as evidence. A later round gets its
own note. An earlier record can remain useful even after a choice changes.

## Teach the method

[Open Inquiry](https://github.com/jasonelias144-svg/Open-Inquiry) keeps the wider method and the
[teaching exercise](https://github.com/jasonelias144-svg/Open-Inquiry/blob/main/relay/README.md). Give a new participant
only the first question. A useful return includes a changed condition and
an explanation of why the original result still holds or fails.

## Related methods

[1-2-4-All](https://www.liberatingstructures.com/1-2-4-all) gives people
time to think alone before comparing in groups. Here we also vary which
design assumptions each participant sees. The handbook already follows
[Michael Nygard's architecture decision records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
to preserve a choice and its consequences. The worksheet captures the
alternative paths while the choice is still open.
