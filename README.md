<p align="center"><img src="docs/brand/header.svg" alt="CleverHand · open HMI platform · by aightech" width="100%"></p>

# CleverHand

Small open modules that read muscle signals and send touch back.
Chain boards of about 20 × 20 mm to record EMG and motion, and to drive vibration or
electrical stimulation, from one controller to a live data stream.

- **Modular.** One board, one job. 1 to 32 nodes on one chain.
- **Open.** KiCad files, firmware and host software, all in this repository and its submodules.
- **Wearable.** Electrodes are gold pads on the PCB; bracelet and adapters for the body.

For research, teaching and prototyping. Not a medical device, not a consumer product.

<p align="center"><img src="docs/decks/img/kicad/EMG_DAQ_ADS1298.png" alt="EMG_DAQ_ADS1298, KiCad render" width="30%"> <img src="docs/decks/img/kicad/EMG_DAQ_ADS1298_cu-light.svg" alt="EMG_DAQ_ADS1298, copper layers" width="30%"> <img src="docs/decks/img/render/bracelet.png" alt="Bracelet with EMG nodes, render" width="30%"></p>

---

## In numbers

| | |
|---|---|
| Nodes per chain | `1–32` |
| EMG channels | `3` (ADS1293) or `8` (ADS1298) per node, up to `256` per chain |
| Resolution | `24-bit` |
| Sampling | up to `4 kHz` (target, not yet measured per module) |
| Node size | about `20 × 20 mm` |
| Build cost | about `£10–30` per module |
| Host paths | config GUI · LSL · Python · C++ |
| Transports | serial over USB · Wi-Fi TCP / UDP · BLE depending on controller |

---

## How it works

![CleverHand system diagram](docs/img/diagram.drawio.svg)

- A **controller** sits at the head of the chain and talks to the host.
- Each **node** is a stack: one communication board plus sensor or feedback boards.
- A flat 18-way cable links node to node.
- **Address = position.** The *n*-th node takes address *n* at power-up. Identical boards,
  identical firmware, nothing to program. Swap two nodes and their addresses swap.
- The controller selects a node on a 5-bit address bus, then talks to it over SPI.

Full bus specification: [`hardware/CleverHand-hardware/docs/bus`](hardware/CleverHand-hardware/docs/bus/README.md).

---

## Modules

| Board | Role | Part |
|---|---|---|
| `EMG_DAQ_ADS1293` | EMG, 3 ch | ADS1293 · 24-bit |
| `EMG_DAQ_ADS1298` | EMG, 8 ch | ADS1298 · 24-bit |
| `EMG_INA331` | EMG, 1 ch + accelerometer | INA331 · LIS3DH |
| `IMU_ICM2094` | 9-axis motion | ICM-20948 |
| `VIB_STSPIN240` | vibration | STSPIN240 |
| `FES_AO4882` | electrical stimulation | AO4882 |
| `COM_MOD` | node communication | HC32L110 |
| `DRY_ELEC_*`, `JACK_CONN`, `DRY_FLEX` | skin interfaces | gold pads, jack, flex PCB |
| `S_TEENSY4`, `S_PICO`, `S_XIAO`, `MONO_CTRL` | controllers | Teensy 4, Pico, XIAO, ESP32 |

The generated list with SKUs and readiness is in [`catalog/`](catalog/) (`make catalog`).
Per-board files and READMEs: [`hardware/CleverHand-hardware`](hardware/CleverHand-hardware/README.md).

---

## Status · Sep 2026

- Every board is at readiness `DEVELOPMENT`: designed and documented, not yet measured.
- No QC report yet: noise floor, bandwidth, gain accuracy and drift are still to measure.
- v3 is in design: Hirose DF40 stack joint, separable bus board, per-node I²C bridge,
  nRF52840 and ESP32-S3 controllers.
- Hot-plugging is not supported.
- The host library is in development and not fully tested.

Readiness levels, in order: `DEVELOPMENT` → `PROTOTYPE` → `ALPHA` → `REFERENCE`.
Only `REFERENCE` boards are meant for use without direct support. The rules are in
[`docs/specs`](docs/specs/), the plan in [ROADMAP.md](ROADMAP.md).

---

## Repository

| Path | What |
|---|---|
| [`hardware/CleverHand-hardware`](hardware/CleverHand-hardware/README.md) | KiCad designs, bus spec, manufacturing files |
| [`software/firmware/hc32l110_clvhd`](software/firmware/hc32l110_clvhd/) | communication-module firmware |
| [`software/driver/CleverHand-interface`](software/driver/CleverHand-interface/README.md) | C++ library with Python binding, serial and Wi-Fi protocols |
| [`software/tools/Cleverhand-configGUI`](software/tools/Cleverhand-configGUI/README.md) | Qt configuration and streaming GUI |
| [`software/tools/clvhd_lslplotter`](software/tools/clvhd_lslplotter/README.md) | LSL live plotter |
| [`catalog/`](catalog/), [`docs/specs`](docs/specs/) | module catalog, SKU, readiness and QC schemas |
| [`docs/decks`](docs/decks/README.md) | overview, technical and business slide decks (Marp) |

Clone with the submodules:

```sh
git clone --recurse-submodules https://github.com/aightech/cleverhand.git
```

---

## Why it exists

<details>
<summary>EMG hardware today, and the gap CleverHand aims at</summary>

EMG measures muscle activation without needles. It drives research in human–machine
interaction, prosthetics, rehabilitation, exoskeleton control and sports science.

The hardware sits at two ends:

| Device | Price | Channels | Rate | Resolution | Wearable |
|---|--:|--:|--:|--:|---|
| MyoWare | ~40 $ | 1 | 200 Hz | 10-bit | yes |
| Myo armband | ~200 $ | 8 | 200 Hz | 8-bit | yes, discontinued |
| Delsys Trigno Avanti | ~2 k$ | 16 | 2 kHz | 16-bit | yes |
| OT Sessantaquattro | ~10 k$ | 64 | 2 kHz | 24-bit | no |
| OT Muovi+ | ~25 k$ | 4 × 32 | 2 kHz | 24-bit | no |
| OT Quattrocento | ~50 k$ | 382 | 2 kHz | 24-bit | no |

Approximate list prices. Cheap devices are wearable but coarse; precise ones are expensive and
tied to the bench. CleverHand targets the middle: wearable, dense, `24-bit`, open, at module
cost. Whether it matches the lab systems in noise and bandwidth is exactly what the QC phase
of the [roadmap](ROADMAP.md) has to show.

</details>

---

## Contributing

Issues, measurements, fixes and use cases are welcome. Measurements on the existing boards
help most right now. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

If you use CleverHand in a study, please cite this repository.

Hardware: CERN-OHL-S v2 ([LICENSE-HARDWARE](LICENSE-HARDWARE)) · documentation: CC BY 4.0
([LICENSE-DOCS](LICENSE-DOCS)) · software: Apache 2.0 ([LICENSE](LICENSE)).
