# Evaluation record

## Current release verification

The current 30-test suite independently checks all 15,625 complete default integer profiles, 100 seeded monotonic transitions, disputed intervals, missing evidence, critical overrides, benefits, exclusions, input rejection, supplied history and actual CLI behaviour.

Run from this repository's root:

```bash
python3 tools/verify_release.py
```

To save a new dated result, use `python3 tools/verify_release.py --record`. See [current-verification.json](current-verification.json) for the exact command, runtime, result and source hashes, and [test-output.txt](test-output.txt) for the executed output.

## Preserved development observations

Earlier editorial records explicitly describe an executed 32-test suite. The preserved methods paper describes complete-profile arithmetic, missingness, validation, alerts and supplied-history checks.

The reviewed articles, methodology papers and platform packages survived in a preserved website release. The original local repository test sources and detailed development test logs did not survive the workspace reset. The current test code was written on 3 December 2026 to make the supplied release repeatable. It is a new verification, not a claim that the original suite was recovered or rerun.

[The prior review records](prior-review/) preserve the genuine earlier claim checks and attestations. The H3 extract is explicitly marked as a subset of that earlier record; it does not approve newly written packaging or test code. [Recovery provenance](recovery-provenance.json) records the exact preserved file hashes and sources. The paper bytes have not been rewritten to imply new research results.

## What the evidence supports

The software checks support defined arithmetic, input handling and local protocol behaviours for the tested cases. The examples are constructed. The skill instructions and references establish intended operation, not reliable compliance by every model or account.

No execution in native Claude, Gemini or ChatGPT was performed for this recovery verification. No human-participant study, rater-reliability estimate, workplace improvement or calibrated probability is established. Where a score is supplied, its weights and interpretation remain proposed design choices. A test result cannot establish that the evidence supplied to the calculator was true.
