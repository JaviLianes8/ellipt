# ellipt 1.0.0 certification report

Reviewed revision: `d9d9956cabea5066e4cff3a3ee9b46e89c88a7a0`. Neither release archive contains this report.

## Final scorecard

| Item | Result | Evidence |
| --- | --- | --- |
| 1 | PASS | Eleven exports, callable signatures and result fields compared with PyPI 0.2.1. The changelog records the sole public parameter rename and other intentional behavior changes. |
| 2 | PASS | All 11 exports resolve from `ellipt`; public examples use package imports. |
| 3 | PASS | Twenty README examples, 13 guide examples and 30 doctests ran against the candidate and unchanged contracts. |
| 4 | PASS | Strict mypy passed for source and tests; the wheel ships `py.typed`. |
| 5 | PASS | Argument diagnostics are bounded; usage returns 2, I/O errors return 1, and a closed output reader exits quietly. |
| 6 | PASS | Contracts cover result fields, each unit and cut position, marker fitting, file order, line endings and tab stops. The review compared 2,808 ordinary outputs with 0.2.1. |
| 7 | PASS | Seven pinned Unicode reference files, regenerated embedded tables, 853 segmentation cases and 5,244 standard emoji sequences. The guide explains intentional width-policy differences. |
| 8 | PASS | Independent clean-wheel install and actual PyPI 0.2.1 upgrade in separate Windows 3.14.2 venvs; console script, module launcher, restored 0.2.1 pickle and pip check. Author repeated the upgrade on Windows 3.13.17. |
| 9 | PASS | Windows and Ubuntu tested genuine closed readers, full output, intact stderr and unrelated descriptors, tab boundaries and interspersed files. |
| 10 | PASS | Eight Windows interpreters and Ubuntu 3.14.4 passed the exact installed-wheel suite without skips. |
| 11 | PASS | Both native archives passed strict Twine; README and guide document limits, input handling and exit codes. |
| 12 | PASS | Dated 1.0.0 changelog records the stable API and deliberate compatibility changes. |
| 13 | PASS | Version 1.0.0, Production/Stable, Python 3.10 through 3.14, MIT/Unicode terms and no runtime dependencies. |
| 14 | PASS | All 24 wheel and 50 sdist entries inspected. RECORD hashes, licenses, typing marker and distribution exclusions verified. |
| 15 | PASS | Unicode table generation check, Ruff format and lint, strict mypy and pytest passed. |
| 16 | PASS | Independent reviewer verified the exact tree, both archives against Git, installed and upgrade results, all interpreter logs, and both mutation rounds. No open findings. |
| 17 | Ready | Release branch derives from main; the merge and registry verification are recorded separately. |
| 18 | PASS | Seventeen isolated author mutations and 16 separate independent mutations were detected by named behavioral tests. |
| 19 | PASS | Five distinct independent reviewers converged on the reviewed release. |

## Interpreter results

| Windows CPython | Passed | Skipped |
| --- | ---: | ---: |
| 3.10.19 | 2,004 | 0 |
| 3.11.9 | 2,004 | 0 |
| 3.11.11 (Blender) | 2,004 | 0 |
| 3.12.12 | 2,004 | 0 |
| 3.13.2 | 2,004 | 0 |
| 3.13.17 | 2,004 | 0 |
| 3.14.2 | 2,004 | 0 |
| 3.14.2t (free-threaded build) | 2,004 | 0 |

Ubuntu 3.14.4 passed the complete source suite and the installed-wheel suite independently, 2,004 tests each without skips.

## Distribution and upgrade

The baseline wheel from public PyPI (0.2.1) had SHA-256 `72fdbaf9c5b2b7af9de2a9ecb320a63d84b8ff4eab425fc507b9f6a49325851d`. The audited 1.0.0 wheel had SHA-256 `8f324f274a8c1517340365301144ac6551e922672a965a5a2e674cc0c5366522`; the sdist SHA-256 was `19bf397ac12621281d9b0524069f37099a64ad953eff3426609eaf07fcf53958`.

## Independent reviews

- A, Public API and docs: 11 exports, documented compatibility, help and guide exit codes, and 43 CLI cases run from a clean source checkout.
- B, References: all seven local source hashes, 853 segmentation cases, 5,244 standard emoji sequences, and exact widths for 3,963 fully qualified examples.
- C, CLI and portability: six genuine closed-reader cases and 36 controlled failure cases per platform. All six full-output cases on Ubuntu returned 1 once without a traceback.
- D, Distribution: verified all archive members, a clean installation, actual public 0.2.1 upgrade, both launchers and compatibility with an old serialized result.
- E, Mutation: 93 passing baseline tests and 16 distinct failures from isolated mutations, with the original bytes restored after every trial.
