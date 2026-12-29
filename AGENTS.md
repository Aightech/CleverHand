# CleverHand

Open modular HMI platform: chainable boards of about 20 × 20 mm for EMG, motion, vibration and electrical stimulation, one controller, one live data stream. For research, teaching and prototyping. Not a medical device. This repository is public.

It is the umbrella: roadmap, specs, catalog and slide decks. Hardware, firmware and software are git submodules.

## Where things are

| Path | What |
|---|---|
| `hardware/CleverHand-hardware` | KiCad boards, bus specification (`docs/bus`); has its own `CLAUDE.md`, read it first |
| `software/firmware/hc32l110_clvhd` | firmware of the communication module |
| `software/driver/CleverHand-interface` | C++ host library with Python binding |
| `software/tools/Cleverhand-configGUI`, `software/tools/clvhd_lslplotter` | Qt configuration GUI, LSL plotter |
| `docs/specs` | SKU, readiness and QC schemas: the rules every module follows |
| `catalog/modules.*` | generated from each board's `description.yaml`, never edited by hand |
| `ROADMAP.md` | the order of work and the non-goals |

## Rules

- **Qualify before expanding.** Follow the phases and the non-goals of `ROADMAP.md`.
- The bus specification is the source of truth for hardware, firmware and driver. Report a conflict, do not pick a side silently.
- Label every number as required, calculated or measured. "Measured" needs a QC report or the measurement itself.
- A published SKU never changes. A new category, family or readiness level is the maintainer's decision.
- Never raise a readiness level without the QC report that its level requires.
- Electrical stimulation and electrode circuits: state what limits the current when one part fails, and ask for a human review.
- Never order boards, upload manufacturing files or flash a device without being asked.
- Before a board is ordered: check it against the enclosure and mating parts (connector pitch, outline, heights), then tag and push the exact release.

## Submodules

Commit inside the submodule first and push it, then update its pointer here. A pointer to a commit that is not on GitHub breaks every fresh clone.

## Check your work

Claude Code: use the `verify` skill. Other tools: follow `.claude/skills/verify/SKILL.md`. To refresh the catalog run `python3 tools/gen_catalog.py` from the root (`make catalog` does nothing, because a folder has the same name). Report a check that was not run as "not run".

Contribution rules and branch names: `CONTRIBUTING.md`.
