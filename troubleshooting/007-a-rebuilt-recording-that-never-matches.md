# 007. A rebuilt recording never matches the committed one

- **Status:** managed: the check no longer depends on it, but the MP3s
  themselves still don't rebuild byte for byte
- **Where and when:** Open-Jam, 2026-12-20; Node 24.24.0 and 22, FFmpeg
  6.1.1 (local) and 8.0.1 (CI)
- **Links:** [Open-Jam #2](https://github.com/jasonelias144-svg/Open-Jam/pull/2)
  and [#4](https://github.com/jasonelias144-svg/Open-Jam/pull/4);
  Open-Jam's `PROVENANCE.md` and `STATUS.md` ("Noticed");
  `tools/check_recordings.py`, `tools/web-test/recordings.json`

## What we saw

Codex's music prototype ships three MP3 recordings, rendered by the
prototype's own code and encoded with FFmpeg. To show that the committed
files really came from the committed code, we rebuilt them and compared.
The rebuilt files never matched the committed ones byte for byte.

## The cause

Two things outside the code changed the output.

- **The encoder.** FFmpeg writes its own version into the file (Lavf60.16.100
  in our build, Lavf61.7.103 in Codex's), so the bytes differ even when the
  sound is the same. The rest of the byte difference was not examined.
  FFmpeg 8.0.1, in CI, also encodes the same audio differently: decoded, the
  rebuilt Empty Chair differs from the committed file at 30.7 dB, though it
  decodes identically with FFmpeg 6.1.1.
- **The runtime.** Node 22 renders a few samples differently from Node 24 in
  their last bit (at most 1.5e-8): 1 sample in Two Voices and 21 in Eight
  Invitations. Encoded, that alone gave a 57.6 dB difference for Eight
  Invitations. The independent review found the raw difference, and hashing
  confirmed it.

## What we tried

- **Comparing the MP3 files.** They never matched, for the reasons above.
- **Comparing the decoded audio.** With Node 24.24.0 and FFmpeg 6.1.1 all
  three decoded identically to Codex's files, which was the first real
  evidence that they came from this code. But with FFmpeg 8.0.1 in CI, one
  didn't, so a decoded comparison can't be the check: it would fail whenever
  the runner's FFmpeg changes, with no change to the code.

## What worked, and why

- **Checking what the code itself produces.** `tools/check_recordings.py`
  renders each piece's raw audio with the prototype's code, before FFmpeg,
  and compares its SHA-256 with the recorded one. FFmpeg's version no longer
  matters, because it runs only after this point.
- **Pinning the runtime that produces it.** CI pins Node to exactly
  24.24.0, the version the hashes were recorded with.
- **Hashing the committed files too,** so a changed MP3 is noticed as well.
- **Keeping the decoded comparison, for information only.** It is still
  printed, so a change in how the files sound would be seen, but it doesn't
  decide.
- **Evidence it works:** changing the organ's tone in a scratch copy fails
  the check for the two pieces with an organ (decoded, they then differ at
  10.3 and 7.9 dB).
- **How sure:** sure that the check catches a change to the code's sound,
  and that it doesn't depend on FFmpeg. Not shown: that the committed MP3s
  are exactly what this code produces; we know only that, with one FFmpeg
  build, they decode identically.

## For others

- If a build goes through a lossy encoder or any tool that stamps its own
  version, compare what your code produces before that step, not the final
  file.
- Pin the exact runtime version wherever results are compared bit for bit.
  Floating-point output can change in the last bit between versions.
- Keep the end-to-end comparison as information, so you still see it when
  the final output changes, but don't let it decide.
