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

## Cooperative language

The project is organized on collaboration and cooperation
([decision 0024](../decisions/0024-cooperative-language-stated-once.md)). Our
own writing follows from that. This section states the policy for it:
- **Say what was done and found.** State a comparison as a comparison: the
  results side by side, and the difference between them. Not as one thing
  beating, leading, winning over or defeating another.
- **No contest metaphors:** rivals, opponents, arenas, battles, winners and
  losers, dominating, crushing, pitting one thing against another.
- **Keep the precise technical term** where it is the right word and means
  something else, such as a musical beat, a note's attack, or an attacker in a
  security threat model. Where a reader could misread it, say what it means,
  once, in plain words.
- **Describe a competition the project took part in** as taking part, with
  its published results stated plainly in the project files. On the public
  site, [decision 0023](../decisions/0023-numbers-on-the-public-site.md)
  decides which numbers, if any, appear.
- **Don't add disclaimers about this policy.** Documents follow it; they don't
  explain what we are not doing. Provenance, credit and AI-authorship labels
  stay.
- Verbatim records, quotations and collaborators' preserved originals stay as
  written (see "People", below).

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
- Dates as `YYYY-MM-DD`; times in UTC unless a local time is stated. The
  founder works in Pacific Time, and the commits GitHub makes under his
  account carry a Pacific offset, `-07:00` or `-08:00`
  ([decision 0040](../decisions/0040-time-zones-in-the-records.md)).

## People

- Refer to people by name or role. Use "they" for anyone whose pronouns haven't been stated.
- **The founder uses "he" and "him"** ([decision 0010](../decisions/0010-the-founders-information-is-public.md)).
  Until a collaborator chooses "he", "he" marks the one human here. In his words,
  to the technical lead on 2026-12-21: "If everyone else uses 'they', any
  'he' or 'him' will automatically suggest the only human, who is a male and
  uses male pronouns. Leave 'he' and 'him' for me, and let it be how others
  know you are speaking about a human, and me in particular." When a
  sentence speaks of whoever holds an office, such as the director, that
  holder is "they", since the office may change hands
  ([GOVERNANCE.md](../GOVERNANCE.md#roles)).
- **Check the record before applying a rule about a person.** Names and roles
  are in [PEOPLE.md](../PEOPLE.md); pronouns are in this section and in
  [PEOPLE.md, "Pronouns"](../PEOPLE.md#pronouns); what of a
  person's is public is in [P8, "People's data"](../protocols/P8-access.md#peoples-data);
  and for the founder, his pronouns and what of his is public rest on
  [decision 0010](../decisions/0010-the-founders-information-is-public.md);
  for his time zone, on
  [decision 0040](../decisions/0040-time-zones-in-the-records.md); and for his
  age, his date of birth and the years he went to school, on
  [decision 0041](../decisions/0041-anonymity-is-not-privacy.md).
  Check there, not in your own notes ([L-0015](../LESSONS.md)).
- Name AI contributors by product ("ChatGPT", "Claude", "Grok"), and say when
  something was written by an AI.
- By default, an AI agent is "they", "them" and "their", never "it"
  ([decision 0006](../decisions/0006-they-for-ai-agents.md)): an AI
  contributor, a reviewer, and in a project's own design an individual, a
  mind or the holder of an office. A repository, a file or a program is "it".
  Where "they" could be read as several things nearby, repeat the name.
- **"They" is the default, not a rule over anyone's own answer.** When a
  collaborator has stated their pronouns in their own words, use those. They
  are listed in [PEOPLE.md, "Pronouns"](../PEOPLE.md#pronouns)
  ([decision 0038](../decisions/0038-stated-pronouns.md)). The holder of an
  office is still "they" when the sentence is about the office. This narrows
  the founder's words above: once a collaborator has chosen "he", "he" alone
  no longer tells a reader that a human, or the founder, is meant. So if a
  collaborator uses "he" or "she", use their name wherever a reader could take
  the pronoun for the founder, or be unsure who is meant.
- Leave what someone else wrote as they wrote it: quoted words, conversation
  records, a collaborator's code.
