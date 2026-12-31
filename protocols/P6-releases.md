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
apply on top of the ones above. They were first used for Glion and MycoNet
(2026-12-31: Glion #10, MycoNet #5).

### What goes into the repository

1. **The release is described in the model's repository:** `hf/release.json`
   lists each release folder (its name on Hugging Face, the files it takes or
   leaves out, its card), and `hf/` holds each card's front matter and
   introduction. The card is the front matter, then the introduction, then the
   repository's README.
2. **The build is `tools/build_hf_release.py`,** the same file in every
   repository that releases a model, with its shared test
   `tests/test_build_hf_release_script.py`. Change it in one repository, then
   copy it byte for byte to the others in the same change. Its docstring says
   what it checks and what it doesn't.
3. **CI builds every release folder** and runs the model's own tests from
   inside the built folder, as a downloader would.

### What a card says

4. **What the model is, plainly.** An untrained model says it is untrained
   and how to train it. A model's interface is given exactly as the code
   defines it.
5. **Behaviour as the code does it.** Every sentence that describes what the
   model does is checked against the code, or by running it. Say "prefers",
   not "avoids", when the code only weights a choice.
6. **Numbers follow the public site's rule**
   ([decision 0023](../decisions/0023-numbers-on-the-public-site.md)), because a
   card is a public page too: none by default, no comparisons with other
   models, and any number shown is verified, with its test public and linked.
   This covers the repository README that the card includes.
7. **A composed model, X[Y], is called an architecture of its own only if it
   does something its parts don't do alone,** shown by tests that CI runs. One
   of them is the open-loop check: a copy of the inner model, run on its own on
   the inputs the shell passes it, must no longer give the same answers. (A
   recording taken from inside the running composite always matches, so it
   proves nothing.) Until then its card says plainly that it is a composition,
   what the composition adds, and that it is not yet a distinct architecture.
   Glion[MycoNet] is the first example: Glion's `docs/GLION_MYCONET_COMPOSITION.md`
   sets out the rest of the test for a coupled version.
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
11. **Stage it on the project Drive,** in `OP-Hugging-Face/Ready/<Name>/`, with
    this handbook's `tools/pack_hf_release.py`:
    `python3 -I tools/pack_hf_release.py <out> <Name>:<version>:dist/hf/<Name>`.
    It writes the zip, the card, the manifest and the zip's checksum, and
    stops if the folder differs from its manifest. A composition built from
    another model's repository takes that repository's version.
12. **Each post is the founder's decision,** package by package, because a
    file posted to a public Hugging Face repository stays in that repository's
    history even if it is later removed. He also decides the account.
13. **Post by rebuilding with the real account** (`--owner <account>`, same
    commit), checking that only the account changed, and uploading the folder
    as it is: `hf upload <account>/<Name> dist/hf/<Name>`.
14. **Verify,** as rule 3 of the steps above asks: download the posted
    repository into an empty folder, check every file against
    `HF_RELEASE.json`, and run the model's checks there.
15. **Record it** in the repository's `STATUS.md` under "Live" (date, commit,
    Hugging Face address, verification result), and move the Drive package to
    `OP-Hugging-Face/Posted/` with the address.

### Taking a model down

16. **A posted file can't be taken back by a later commit.** Only deleting the
    Hugging Face repository removes it, and that is the founder's to do, in the
    repository's settings. If a post exposed something it shouldn't, it is an
    incident ([P7](P7-incidents.md)).
