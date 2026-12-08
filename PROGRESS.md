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
