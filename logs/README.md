# Verification of version 4

The transcript in `v4-verify.txt` records `SKIP_FETCH=1 sh verify.sh` with a populated dependency cache.
All five Python checks, the incremental build, 55 named axiom checks and the kernel replay of all 26 package modules passed. Mathlib itself was not replayed.
The numbered transcripts for commit 659dfb2 are in [archive/v3](archive/v3/).
Run `sh tools/replay.sh` to write new numbered transcripts for the current checkout.
