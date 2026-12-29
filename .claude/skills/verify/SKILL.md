---
name: verify
description: Check a CleverHand change - KiCad electrical and layout rules on the boards touched, a look at the exported drawing, the module catalog, and the host driver build. Use after changing a board, a description.yaml, the catalog or the C++ driver, and before saying the change is done or ordering boards.
---

# Verify a CleverHand change

Prove the change works and report real output. A check that was not run is reported as "not run", never as passed.

**Always work on a copy.** Two tools here change the source tree while "only checking": `kicad-cli` rewrites `.kicad_prl` files, and the driver's CMake script moves `lib/com_client` and `lib/strANSIseq` to newer commits. Run `git status --short` in the repository and in the submodule before and after; both must be identical.

Hardware, firmware, driver and tools are git submodules. A change inside one is committed there first, then the submodule pointer here.

## Boards (`hardware/CleverHand-hardware/pcb`, leave `.archived/` out)

If `hardware/CleverHand-hardware/scripts/verify.py` exists, use the `verify` skill of that repository instead of this section: it does the copies and the comparison for you. Older hardware revisions do not have it; then:

```bash
T=$(mktemp -d); cp -r hardware/CleverHand-hardware/pcb "$T/"; cd "$T/pcb/<path to board>"   # whole pcb/: library tables point to ../../../config_file
kicad-cli sch erc --format json --severity-error -o erc.json <board>.kicad_sch
kicad-cli pcb drc --format json --severity-all --schematic-parity -o drc.json <board>.kicad_pcb   # parity is only a warning in KiCad
jq '[.sheets[].violations[]] | length' erc.json
jq '{violations: ([.violations[]|select(.severity=="error")]|length), unconnected: (.unconnected_items|length), parity: (.schematic_parity|length)}' drc.json
kicad-cli sch export pdf -o sch.pdf <board>.kicad_sch
```

- Run the same checks on the version before the change and compare. Many boards already had errors on 28/12/2026 (for example COM_MOD 16, FES_AO4882 14 and S_PICO 16 electrical errors; `emgvib` and `COM_MOD_PAK` are unfinished layouts), so the bar is "no new error, and every remaining one explained", not "zero" on an old board. A new board must reach zero.
- Several boards can be checked at the same time, at most 6 at once. One board takes well under a minute.
- Look at the exported PDF. Never judge a schematic on error counts alone.
- For any schematic or layout work, also follow the `kicad` skill.
- FES_AO4882 drives electrical stimulation into skin: for any change to it, state what limits the current if one part fails, and ask the user to review it.
- Never order boards or upload manufacturing files.

## Catalog (after a new board or an edited `description.yaml`)

Do not rely on `make catalog`: because a folder is called `catalog`, make answers "up to date" and runs nothing. Run `python3 tools/gen_catalog.py` from the repository root, in a copy first since it overwrites `catalog/`. Never edit the generated files by hand.

If it stops on a SKU, report the board and the rule. Do not make it pass by editing `docs/specs` or a published SKU: a new category, family or readiness level is the maintainer's decision.

## Host driver (`software/driver/CleverHand-interface`)

Copy the folder without its `.git` so that CMake cannot move the libraries, then build (about 10 s):

```bash
T=$(mktemp -d); rsync -a --exclude .git software/driver/CleverHand-interface/ "$T/src/"
cmake -S "$T/src" -B "$T/build" && cmake --build "$T/build" -j8
```

There is no automatic test for this library: a successful build only proves that it compiles. Say so.

## Module firmware (`software/firmware/hc32l110_clvhd`)

Needs the Arm GCC toolchain at the path set in its Makefile, which may not be installed. If it is missing, report "not built". Ask the user before flashing any module.

## Report

One line per check: command, result, before and after. Then what was not checked and why, and a verdict: works, does not work, or not proven. Noise, bandwidth and gain can only be proven by a measurement on a real board.
