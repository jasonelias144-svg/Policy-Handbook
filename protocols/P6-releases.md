# P6 Releases: deploys, verification, rollback

A release is anything that changes what users get: a site deploy, an app build,
a published package, a public announcement.

## Rules

1. **Release only from `main`**, and only reviewed changes ([P4](P4-review.md)).
   There are no hotfixes from branches, however small. The one exception is
   stopping harm ([P7](P7-incidents.md)).
2. **The technical lead decides when to release**, within the founder's intent.
   The founder may halt any release.
3. **Nothing that may cost money is switched on without the founder's decision.**
   That includes paid tiers, usage beyond a free allowance, and new paid services.
4. **Each repository's `AGENTS.md` says how it is released:** the command or
   button, where it goes, and the check that shows it worked.

## Steps

1. **Before:** `main` is green; the changes going out are known (list them in the log line).
2. **Release** using the documented method.
3. **Verify** with the documented check: the site answers, the main path works,
   and the logs show no new errors. A release isn't done until it is verified.
4. **Record it** in the repository's `STATUS.md` under "Live": date, commit,
   where it went, the verification result.

## Rollback

If a release breaks something:

1. **Roll back first:** redeploy the last good commit, or revert the change by
   pull request and release that.
2. **Then fix forward** on a branch, through P3 and P4.
3. If people were affected, or data was put at risk, it is an incident: write
   it up ([P7](P7-incidents.md)).

## Environments

Use the free tiers the founder has approved. Keep production and test data
apart. Never test against real people's data when made-up data will do.

## Model releases on Hugging Face

A model posted to Hugging Face is a release like any other, and these rules
apply on top of the ones above. They come from preparing the first release,
of Glion and MycoNet (2026-12-31: Glion #10, MycoNet #5), and are recorded in
[decision 0042](../decisions/0042-model-releases-on-hugging-face.md).

### What goes into the repository

1. **The release is described in the model's repository:** `hf/release.json`
   lists each release folder (its name on Hugging Face, the files it takes or
   leaves out, its card), and `hf/` holds each card's front matter and
   introduction. The card is the front matter, then the introduction, then
   the repository's README if the release names one.
2. **The build is `tools/build_hf_release.py`,** the same file in every
   repository that releases a model, with its shared test
   `tests/test_build_hf_release_script.py`. Change it in one repository, then
   copy it byte for byte to the others in the same change. Its docstring says
   what it checks and what it doesn't.
3. **CI builds every release folder** and runs the model's own tests or
   release check from inside the built folder, as a downloader would.

### What a card says

4. **What the model is, plainly.** An untrained model says it is untrained
   and how to train it. A model's interface is given exactly as the code
   defines it.
5. **Behaviour as the code does it.** Every sentence that describes what the
   model does is checked against the code, or by running it. Say "prefers",
   not "avoids", when the code only weights a choice.
6. **Numbers follow the public site's rule**
   ([decision 0023](../decisions/0023-numbers-on-the-public-site.md)): none
   by default, no comparisons with other models, and any result shown is
   verified, listed in the handbook's STATUS, with its test public and
   linked. This covers the repository README that the card includes. Numbers
   that describe the code itself (an interface's limits, a file or test
   count, a command's options) are specifications, as numbers inside an app
   are in 0023's readings, and may stay where the code shows them. Applying
   0023 to cards, and this line between results and specifications, are the
   technical lead's reading, open for the founder in STATUS.
7. **A composed model, X[Y], is a composite architecture, and its card gives
   two labels,** because a one-way composite can show a new ability and a
   coupled one can fail to:
   - **Wiring:** one-way until a channel back is found and named: something
     the shell passes to, or writes into, the inner model that depends on
     the inner model's earlier answers. Then coupled, which here always means
     influence running both ways. Other fields call one-way influence
     coupling too, so a card that says "coupled" says what it means.
   - **Ability:** "no new ability measured" until a measurement planned in
     advance, on held-out tasks, shows an ability neither part has alone;
     then the ability, with its evidence.

   For Glion[MycoNet] the founder approved the wording "a one-way composite
   architecture, not yet a coupled one"
   ([decision 0042](../decisions/0042-model-releases-on-hugging-face.md)). A
   composite is called a new architecture of its own only when it is coupled
   and meets the further conditions in Glion's composition note, a measured
   new ability among them: the technical lead's proposal, open for the
   founder in STATUS. Two checks look for a channel back:
   - **The feedback check:** run the shell twice over the same inputs, once
     with the inner model's own answers and once with changed ones. The
     changes reach every part of an answer the shell reads, refusals
     included, across its range (confidence at both extremes, for example).
     If what the shell passes the inner model differs, that is a channel
     back: name it. If it is the same, no feedback was found under those
     changes. Read that together with the shell's code, since a fixed set of
     changes can miss a loop, and a write into the inner model's state
     doesn't pass through the interface at all.
   - **The replay test:** a separate copy of the inner model, fed the prompts
     and contexts the composite itself received, for the calls the shell
     forwards, gives the same answers as the inner model inside. It matches
     whenever the inner model is reached only through its interface and gets
     its inputs unchanged. A failure is a channel back only when it is traced
     to something that depends on the inner model's earlier answers, such as
     a write into its state scaled by them. A fixed change to its inputs,
     such as a prompt template, fails the replay test but stays one-way, and
     the card says what the shell changes. A pass does not show one-way
     wiring, since a loop that closes through the shell's gate alone passes
     it. A recording taken from inside always matches, and shows nothing.

   Each check has a negative control that it must catch. Glion[MycoNet] is the
   first example. Glion's `docs/GLION_MYCONET_COMPOSITION.md` sets out the
   conditions for a new architecture of its own in full (a channel back; the
   inner model's answers changing the shell's decisions; a shell that
   depends on what is inside it; a measured new ability, planned in advance,
   with each channel cut and each side replaced by a stub; training as one
   unit; a stable loop) and the terms other fields use. They apply to every
   composite. An ability that needs training can be shown by a recorded,
   reproducible run as well as by a test CI runs.
8. **The licence is CC0-1.0,** as in the source repositories, and the card
   credits who designed and built the model.

### Building, staging and posting

9. **Build from a merged, reviewed commit on `main`,** never from a branch:
   `python3 -I tools/build_hf_release.py --out dist/hf --owner <account> --commit origin/main`.
   Until the account is decided, `--owner OWNER` leaves a placeholder in the
   card's links.
10. **Check the built folder:** run the model's tests and checks from inside
    it, and scan it for personal data, keys and private records
    ([P8](P8-access.md)), with a positive control so that a scan that sees
    nothing can't pass.
11. **Stage it on the project Drive,** in `OP-Hugging-Face/Ready/<Name>/`,
    with this handbook's `tools/pack_hf_release.py`, run from the model's
    repository:
    `python3 -I <handbook>/tools/pack_hf_release.py <out> <Name>:<version>:dist/hf/<Name>`.
    It writes the zip, the card, the manifest and the zip's checksum into a
    new or empty `<out>/<Name>/`, and stops if the folder differs from its
    manifest.
    The version is the one the model's repository states (its README or
    package metadata). A composition built from another model's repository
    takes that repository's version, and its card names the commit of each
    inner model it was tested with; a coupled version gets a new version or
    name of its own. When a package is rebuilt, its `Ready/<Name>/` folder is
    emptied or moved aside first (on a Drive mount that can't rename onto an
    empty folder, removed), so its contents are replaced, not added to. A run that was
    stopped can leave a hidden `.<Name>.partial-…` folder in `Ready/`: it is
    not a release, the next run for that `<Name>` names it, and it can be
    deleted once no other run is going.
12. **Each post is the founder's decision,** package by package, because a
    file posted to a public Hugging Face repository stays in that
    repository's history even if it is later removed. Making something
    public is his ([NEEDS-DIRECTOR](../NEEDS-DIRECTOR.md)), and so is the
    account, and the write access that posting needs: a token kept as P8
    says, or a connection he has authorised.
13. **Post by rebuilding with the real account,** from the commit the staged
    package names: `--owner <account> --commit <commit in HF_RELEASE.json>`.
    Compare the two manifests: only `README.md` may differ. Create the
    Hugging Face repository first, on purpose, and check that it is public
    (`hf upload` creates a missing repository with the account's default
    visibility). `hf upload` skips files that match the folder's
    `.gitignore`, so check that no listed file matches it. Then upload the
    folder as it is: `hf upload <account>/<Name> dist/hf/<Name>`.
14. **Verify,** as rule 3 of the steps above asks: download the posted
    repository into an empty folder, check every file against
    `HF_RELEASE.json` (Hugging Face adds its own `.gitattributes`; no other
    file may be there), confirm the repository is public, and run the
    model's checks there. A composition is verified against its posted parts.
15. **Record it** in the repository's `STATUS.md` under "Live" (date, commit,
    Hugging Face address, verification result), and move the Drive package to
    `OP-Hugging-Face/Posted/` with the address.

### Taking a model down

16. **A posted file can't be taken back by a later commit.** Only deleting the
    Hugging Face repository removes it, and that is the founder's to do, in the
    repository's settings. If a post exposed something it shouldn't, it is an
    incident ([P7](P7-incidents.md)).
