#!/usr/bin/env bash
# Render the KiCad boards used in the decks.
#   3D : isometric, transparent background  -> docs/decks/img/kicad/<NAME>.png
#   2D : copper + outline plot, brand colours -> docs/decks/img/kicad/<NAME>_cu-{dark,light}.svg
# Needs kicad-cli (KiCad 10) and the hardware submodule checked out.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
PCB="$ROOT/hardware/CleverHand-hardware/pcb"
OUT="$ROOT/docs/decks/img/kicad"
mkdir -p "$OUT"

# name  path-relative-to-pcb/
BOARDS=(
  "EMG_DAQ_ADS1293  hmi/submodule/sensor/EMG_DAQ_ADS1293"
  "EMG_DAQ_ADS1298  hmi/submodule/sensor/EMG_DAQ_ADS1298"
  "EMG_INA331_LIS   hmi/submodule/sensor/EMG_INA331_LIS"
  "IMU_ICM2094      hmi/submodule/sensor/IMU_ICM2094"
  "FES_AO4882       hmi/submodule/feedback/FES_AO4882"
  "VIB_STSPIN240    hmi/submodule/feedback/VIB_STSPIN240"
  "COM_MOD          hmi/communication/COM_MOD"
  "COM_MOD_PAK      hmi/communication/COM_MOD_PAK"
  "MONO_CTRL        hmi/communication/MONO_CTRL"
  "DRY_ELEC_16CH    hmi/interface/DRY_ELEC_16CH"
  "DRY_ELEC_6CH     hmi/interface/DRY_ELEC_6CH"
  "S_XIAO           controller/shield/S_XIAO"
  "S_TEENSY4        controller/shield/S_TEENSY4"
  "JACK_CONN        tool/extension/JACK_CONN"
  "DRY_FLEX         tool/extension/DRY_FLEX"
)

for entry in "${BOARDS[@]}"; do
  read -r name rel <<<"$entry"
  f="$PCB/$rel/$name.kicad_pcb"
  [[ -f "$f" ]] || { echo "skip $name (no board)"; continue; }
  echo "== $name"
  kicad-cli pcb render "$f" -o "$OUT/$name.png" -w 1600 -h 1200 \
    --quality high --background transparent --perspective \
    --rotate "-45,0,-35" --zoom 0.75 >/dev/null
  python3 "$ROOT/docs/decks/scripts/brand_svg.py" "$f" "$OUT/${name}_cu"
done
