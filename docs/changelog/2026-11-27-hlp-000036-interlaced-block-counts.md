# Interlaced block counts

| Field | Value |
|---|---|
| Change ID | `HLP-000036` |
| Record kind | `MATHEMATICAL_WORKED_EXAMPLE` |
| Recorded date | 2026-11-27 |
| Predecessor | `HLP-000035` |
| Frozen predecessor SHA-256 | `195fdb7b74772a02c7901f9998e1a3edd04e31c665a927a59e043c56cfc809b9` |
| Predecessor hash domain | Git object content bytes |
| Branch base | `f8f29763606e6bf074ce743152177b44b22d19a8` |
| Scope | Worked mathematics and an interactive board |
| Record authority | `NONE` |
| Record effect | `REPOSITORY_HISTORY_ONLY` |
| Operational effect | `NONE` |
| Author and steward | Christopher D. Pang |

## What changed

The [mathematics shelf](../../shelves/mathematics/interlaced-blocks/README.md) now works out the difference between two counts in the community RH argument. A [board](../../shelves/boards/interlaced-block-counts.html) makes the strict cutoff and its complement adjustable.

## Why

Pang asked Hearthline to pursue another mathematical seam alongside the two existing investigations. Counting complete pairs explains why an odd prefix leaves one entry and an even prefix leaves none.

## Preserved boundaries

The upstream proof consumes an interval bound at two specific call sites. The pencil derivation and the separate Lean companion also identify the reflected cutoff.

## Compatibility and migration

The new board opens as a standalone browser page. The earlier room and its dated portable edition keep their original contents.

## Verification observations

The public Lean project built with the proof change. The independent finite calculation compared 65,637 strict cutoffs, including the empty-short-row case. The standalone Lean companion proves the identities for every admissible centre and cutoff. The board’s 42 selectable states, the double reflection and the restored control state passed their browser checks. The six structural checks and 112 toolkit tests passed.

## Open residuals

[PR #9325](https://github.com/leanprover-community/riemann-hypothesis/pull/9325) is subject to the community’s review process. The calculation concerns the interlaced-block step.

## Evidence and exclusions

[Worked example, derivation and checks](../../shelves/mathematics/interlaced-blocks/README.md) · [Source of the formal step](https://github.com/leanprover-community/riemann-hypothesis/blob/c14c8f245a4f19513ba80d53692974e883cfc238/src/New/UpperBound/Objects/Parameters.lean#L294).
