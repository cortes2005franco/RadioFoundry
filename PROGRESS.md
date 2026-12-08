<!-- SPDX-License-Identifier: MIT -->
<!-- Copyright (c) 2026 The RadioFoundry Authors -->
<!-- Copyright (c) 2026 Franco Cortés -->

# PROGRESS

## D0 — Baseline and laboratory scope (2026-12-08)

Status: documentation only; implementation not started.

Repository access and write permissions confirmed. AGENTS.md, CLAUDE.md, FORKING.md, docs/CLEANROOM.md and docs/dev/building.md reviewed. Preserve upstream license and attribution notices. All development and documentation must follow the clean-room rules.

## Scope

- Prevent accidental transmissions during controlled laboratory tests.
- Validate the display and diagnostics against synthetic, non-personal test data.
- Assess protocol compatibility using synthetic fixtures in an offline host test environment; do not collect third-party communications.
- Use published cryptographic test vectors with known test keys only, independently of radio reception.
- Do not implement access-control bypass, recovery of unknown keys, or covert interception.

## Acceptance and evidence

- Record the exact source revision, build configuration, test command and output for each verified result.
- Keep firmware changes disabled until reviewed and tested. Do not treat a compilation as hardware validation.
- Do not connect, flash or operate a physical radio as part of automated work.
- Maintain separate HOST-VERIFIED and BENCH-REQUIRED labels; neither is currently a pass.

## Blockers

- Local repository checkout is unavailable in the execution environment; ARM toolchain not present. Baseline build, host tests and CI have not been run.
- The supplied work order ends during section 16; the referenced section 17 is missing.
- This branch is documentation only, unverified by CI and not approved for merge or release.

## CI baseline observation (2026-12-08)

- GitHub Actions was enabled by the repository owner.
- Manual CI run 47977152463 on main: completed, skipped. Firmware, unit tests, and checks were all skipped. This is not a successful test result.
- The upstream workflow uses a repository-level opt-in for GitHub CI. Its configuration has not been changed.
- Pull request #1 is open as a documentation-only draft; no pull request workflow run was returned for commit 098bd396abdf9f0963d4989eb083435f9c8ed31c at the time of review.

## Offline test acceptance criteria

Use synthetic display fixtures and mocked device interfaces only. Tests must run without radio hardware or external signals. Verify that missing data is displayed as unknown, that synthetic fixture state resets between cases, and that no network or physical-device interface is invoked. Use known expected values, record failures, and keep test outputs distinct from any hardware validation. No such tests have been executed yet.
