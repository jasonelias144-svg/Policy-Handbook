# Writing standards

For READMEs, documentation, pull requests, status notes, decision records and
reports. Most of our readers are busy people, and agents arriving with no
memory. Write for them.

## Plain and true

- Plain words, short sentences. Explain a technical term the first time you
  use it, or use a plainer one.
- Say what is true **now**. Delete or correct text the moment it stops being
  true. Out-of-date documentation is worse than none.
- Separate what you verified from what you believe. "Tests pass (ran
  `npm test`, 212 passed)" is a fact; "should work" is a hope, so label it as one.
- Don't pad. No filler, no repeating what the reader just saw.

## READMEs

Open with the answers, in this order:

1. What it is, in one or two sentences.
2. Who it is for.
3. Its state: working, live, paused, complete. Give dates.
4. How to run it and test it.
5. Where to go next: the handbook, `STATUS.md`, deeper documentation.

Put detail (API references, configuration knobs, edge cases) in separate pages,
linked from the README.

## Status notes, pull requests and reports

- Lead with the outcome, then the evidence, then what's left.
- Name things exactly: file paths, commands, pull request numbers, commit SHAs.
- Dates as `YYYY-MM-DD`; times in UTC unless a local time is stated.

## People

- Refer to people by name or role. Use "they" for anyone whose pronouns haven't been stated.
- **The founder uses "he" and "him"** ([decision 0010](../decisions/0010-the-founders-information-is-public.md)).
  With "they" for every agent, "he" marks the one human here. In his words,
  to the technical lead on 2026-12-21: "If everyone else uses 'they', any
  'he' or 'him' will automatically suggest the only human, who is a male and
  uses male pronouns. Leave 'he' and 'him' for me, and let it be how others
  know you are speaking about a human, and me in particular." When a
  sentence speaks of whoever holds an office, such as the director, that
  holder is "they", since the office may change hands
  ([GOVERNANCE.md](../GOVERNANCE.md#roles)).
- **Check the record before applying a rule about a person.** Names and roles
  are in [PEOPLE.md](../PEOPLE.md); pronouns are in this section; what of a
  person's is public is in [P8, "People's data"](../protocols/P8-access.md#peoples-data);
  and for the founder, his pronouns and what of his is public rest on
  [decision 0010](../decisions/0010-the-founders-information-is-public.md).
  Check there, not in your own notes ([L-0015](../LESSONS.md)).
- Name AI contributors by product ("ChatGPT", "Claude", "Grok"), and say when
  something was written by an AI.
- An AI agent is "they", "them" and "their", never "it"
  ([decision 0006](../decisions/0006-they-for-ai-agents.md)): an AI
  contributor, a reviewer, and in a project's own design an individual, a
  mind or the holder of an office. A repository, a file or a program is "it".
  Where "they" could be read as several things nearby, repeat the name.
- Leave what someone else wrote as they wrote it: quoted words, conversation
  records, a collaborator's code.
