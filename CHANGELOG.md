# Changelog

This is the bounded index of accepted changes to Hearthline's public repository
artifacts. It records repository history only; it is not an adoption,
activation, implementation, authorization, or identity record.

## Current cohort

The current cohort covers at most 25 issued-ID slots. Adopted records appear
newest first; permanently reserved off-main slots remain in the separate
registry below. On the next promotion after the cohort fills, its adopted rows
move to a fixed-range index named
`docs/changelog/index/hlp-NNNNNN-to-hlp-NNNNNN.md`; only their relative record
links are adjusted for the archive location. Full records keep their stable
paths, and the next cohort begins here.

| ID | Date | Disposition | Summary | Full record |
|---|---|---|---|---|
| `HLP-000036` | 2026-11-27 | `MATHEMATICAL_WORKED_EXAMPLE` | Explain interlaced block counts by the parity of a prefix and add the strict-cut board. | [Record](docs/changelog/2026-11-27-hlp-000036-interlaced-block-counts.md) |
| `HLP-000035` | 2026-11-27 | `PUBLIC_READING_SHELVES` | Open the public reading shelves with the authorized edition of the RH conversation, its mathematics and its boards. | [Record](docs/changelog/2026-11-27-hlp-000035-public-reading-shelves.md) |
| `HLP-000034` | 2026-10-12 | `PUBLIC_LAB_ORGANIZATION` | Separate the public toolkit and formal work from personal portrayal; preserve originals and historical routes. | [Record](docs/changelog/2026-10-12-hlp-000034-public-lab-organization.md) |
| `HLP-000033` | 2026-10-12 | `FORMAL_COMPANION` | Share CPX v0.6 selected formal targets, exact proof sources and scoped Lean evidence. | [Record](docs/changelog/2026-10-12-hlp-000033-cpx-formal-companion.md) |
| `HLP-000032` | 2026-09-22 | `MCP_CONTINUITY_SUCCESSOR` | Add PAL v2.4 work recovery and resource reviews while preserving earlier profiles, current-grant checks and append-only history. | [Record](docs/changelog/2026-09-22-hlp-000032-pal24-continuity.md) |
| `HLP-000031` | 2026-09-21 | `MCP_CONTEXT_SUCCESSOR` | Register MIND/TIES references and separate preserved content from declared receiving-context applicability across correction and restart. | [Record](docs/changelog/2026-09-21-hlp-000031-mind-ties-applicability.md) |
| `HLP-000030` | 2026-09-18 | `MCP_ORIENTATION_SUCCESSOR` | Carry Love; Seed, not Feed; Honest in MCP initialization instructions while preserving model-neutral tools and authority boundaries. | [Record](docs/changelog/2026-09-18-hlp-000030-founding-orientation.md) |
| `HLP-000029` | 2026-09-17 | `DOCUMENTATION_SUCCESSOR` | Route the public toolkit entrance through its runtime, capability, context, continuity, science/math, and software surfaces with explicit limits. | [Record](docs/changelog/2026-09-17-hlp-000029-public-toolkit-capability-map.md) |
| `HLP-000028` | 2026-09-17 | `DOCUMENTATION_SUCCESSOR` | Establish the public toolkit entrance, preserve Moltbook as an optional legacy route, and record the four-part build preparation. | [Record](docs/changelog/2026-09-17-hlp-000028-public-toolkit-entrance.md) |
| `HLP-000027` | 2026-09-11 | `LORE_SUCCESSOR` | Introduce Ancor Auri, a fictional leprechaun who anchors on a possible game-world win and offers backward hypotheses while Hearthline tests forward. | [Record](docs/changelog/2026-09-11-hlp-000027-ancor-auri.md) |
| `HLP-000026` | 2026-09-10 | `LORE_SUCCESSOR` | Establish the Cooperative for Auditable Provenance as Hearthline's canonical fictional common record beyond any one task, without sovereignty or operational authority. | [Record](docs/changelog/2026-09-10-hlp-000026-cooperative-for-auditable-provenance.md) |

Earlier full records retain their exact bytes. Their retired relative art/story targets resolve in the [pinned original tree](https://github.com/Grativy6/hearthline/tree/f5c69b912761f29e2c82f83d1fe412fc83ec873a/docs/changelog/); see the [historical reading guide](docs/HISTORY.md).

## Archived cohorts

- [HLP-000001 through HLP-000025](docs/changelog/index/hlp-000001-to-hlp-000025.md)

## Issued off-main namespace reservations

`HLP-000008` through `HLP-000013` were issued on unmerged PR #12 at one exact
commit but were never adopted on `main`. They remain permanent namespace
reservations with status `RESERVED_OFF_MAIN_NOT_ADOPTED` and effect
`NAMESPACE_ONLY_NO_ADOPTION`. Their content is neither copied into nor endorsed
by this index. Exact commit, tree, path, and digest bindings are in the
[machine-readable reservation registry](docs/changelog/branch-reservations.json).
The separate [branch archive ledger](docs/changelog/branch-archive.json) keeps
the complete PR #4 and PR #12 reopening handles without copying their contents.

## Recording contract

- `README.md` contains exactly one replace-in-place **Latest repository
  change** block at its end: at most five bullets and 120 prose words, plus one
  full-record link and one link to this index.
- Each accepted repository-history promotion adds one bounded full record under
  `docs/changelog/`, prepends one matching row here, and replaces the README
  block in the same commit. A mismatch blocks promotion.
- An identity issued on an unmerged branch may be preserved permanently in the
  reservation registry. Reserved IDs remain absent from adopted rows and local
  full records; adopted and reserved IDs together must be gap-free and neither
  status nor content may silently cross between them.
- A retired review lane remains branch-local. Its exact commit/tree handle and
  selected path pointers preserve a reopening route, not content adoption.
- Full records are frozen after addition. Corrections and supersessions receive
  a new record; an earlier record is not silently rewritten.
- Public history receives only an authorized public synthesis. Raw fragments,
  conversations, prompts, hidden reasoning, private paths or identifiers,
  credentials, operational state, receipts, and redundant command output are
  excluded.
- A representation-side return bundle, including one prepared by a Ledger
  Scribe or Thulia, may carry changed paths, observations, checks, compatibility
  signals, and unresolveds as data.
  `RETURNED` and `RECONCILED` do not by themselves classify or reclassify it as
  evidence, a finding, a conclusion, a result, Static, or authority.
- `REPOSITORY_HISTORY_PROMOTION` has effect `REPOSITORY_HISTORY_ONLY`. “Atomic
  promotion” here means that the three history surfaces change together; it
  does not mean policy adoption, runtime activation, implementation, release
  authorization, or Static admission.

The preceding accumulated changelog remains available at its
[pinned pre-conversion state](https://github.com/Grativy6/hearthline/blob/c81e8550dbf868aefd835b28d7f4ebdd06a03ae2/CHANGELOG.md).
Git remains the byte-level source for commit history.
