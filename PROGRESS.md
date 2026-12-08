<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (c) 2026 The RadioFoundry Authors -->
<!-- Copyright (c) 2026 Franco Cortés -->

# PROGRESS

## D0 — Limited offline laboratory deliverable

Status: standalone synthetic battery display example complete. The original firmware project is not complete, and no firmware implementation has been performed on this branch.

Repository instructions reviewed: AGENTS.md, CLAUDE.md, FORKING.md, docs/CLEANROOM.md and docs/dev/building.md. Preserve upstream license and attribution notices.

## Standalone example specification

File: `lab/test_display_fixture.py`.

Purpose: demonstrate deterministic formatting of fictional battery percentages without accessing physical hardware or external services. This is a host-only example, not a firmware display component.

| Input | Required output |
| --- | --- |
| None | Unknown |
| 0 | 0% |
| 100 | 100% |
| Integer 1 to 99 | Decimal percentage string |
| Negative, greater than 100, Boolean, string or float | ValueError |
| Missing value after a valid value | Unknown, not the previous value |

The formatter is stateless. It uses no radio drivers, network APIs, or firmware imports. Automated testing requires only Python's standard library. It does not measure battery voltage, assess physical battery health, or prove any property of a radio.

Reproduction command: `python3 lab/test_display_fixture.py -v`.

## Verified evidence

| Run | Commit | Result |
| --- | --- | --- |
| 47977152463 | a4b7d594 | Upstream CI skipped; not a pass |
| 47980599507 | 3892db02 | Synthetic example passed |
| 47980599391 | 3892db02 | Applicable Python and license checks passed |
| 47981806885 | 9afb9144 | Synthetic example passed again |
| 47981806784 | 9afb9144 | Applicable Python and license checks passed |

The example has five test methods, including five invalid-input subcases. Upstream firmware compilation and upstream host unit tests were skipped in these pull request runs.

## Limits and safety

- Offline synthetic data only. No external signal collection, radio control, or physical device operation.
- No access-control bypass, unknown-key recovery, or covert interception.
- A qualified operator must independently approve any physical laboratory assessment.
- The example cannot establish transmission inhibition or hardware safety.
- Firmware flash and RAM deltas are unmeasured. No firmware source files changed.
- Baseline firmware compilation and hardware validation remain unverified.
- The supplied work order ends during section 16; section 17 is absent.

The standalone example is HOST-VERIFIED through CI. The original project's D0 is not complete. No binary has been produced or approved for installation. Pull request #1 remains separate from main.
