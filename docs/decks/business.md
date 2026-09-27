---
marp: true
theme: cleverhand
paginate: true
title: CleverHand · business
description: Offer, market gap, path to first sale and risks for CleverHand.
author: Alexis Devillard
footer: CleverHand · business
---

<!-- _class: cover -->
<!-- _paginate: false -->

###### CleverHand · business · Sep 2026

# Research-grade EMG at module prices

Open designs for everyone. Tested modules for labs that want to measure, not solder.

<p class="url">aigh.tech</p>

---

<!-- _class: statement -->

# A 64-channel lab EMG system: about $10 k.

One 8-channel CleverHand module: £10–30 to build. Same resolution, `24-bit`. Equal quality still to prove.

---

# The buyer

<div class="cols c3">
<div class="panel">

<img src="img/render/bracelet.png" height="260">

### Research labs

EMG, human–robot interaction, prosthetics, rehab

</div>
<div class="panel">

<img src="img/kicad/MONO_CTRL.png" height="260">

### Teaching labs

Build, measure, compare. Many seats, small budget.

</div>
<div class="panel">

<img src="img/kicad/EMG_DAQ_ADS1298.png" height="260">

### R&D prototyping

Wearable interfaces before a custom board exists

</div>
</div>

---

# What they pay today

| System | Price | Channels | Per channel |
|---|--:|--:|--:|
| Myo armband | `~200 $` | `8` | `~25 $` |
| Delsys Trigno Avanti | `~2 k$` | `16` | `~125 $` |
| OT Sessantaquattro | `~10 k$` | `64` | `~156 $` |
| OT Quattrocento | `~50 k$` | `382` | `~131 $` |
| **CleverHand ADS1298** | `£10–30` | `8` | `£1.3–3.8` |

<p class="cap">Commercial = approximate list price · CleverHand = build cost, not a sale price</p>

---

# The offer: access without lock-in

<div class="stats">
<div><b>01</b><span><strong>Open files</strong><br>KiCad, firmware, host code. Free.</span></div>
<div><b>02</b><span><strong>Order it yourself</strong><br>JLCPCB-ready outputs per board</span></div>
<div><b>03</b><span><strong>Tested modules</strong><br>Assembled, QC report in the box</span></div>
<div><b>04</b><span><strong>Reference stacks</strong><br>Controller + nodes + electrodes, one SKU</span></div>
</div>

- Same design at every level. Paying buys time and a measured result.
- Only `REFERENCE` modules are sold.

---

# Why open wins with this buyer

<div class="cols">
<div>

- Methods sections can cite the exact hardware
- Labs repair and extend it themselves
- No vendor file format, no licence server
- Students learn from the schematic

</div>
<div>

<img src="img/kicad/EMG_DAQ_ADS1298_cu-dark.svg" height="480">

<p class="cap">The value sold is the tested board, not the file</p>

</div>
</div>

---

# Risk removed before the first sale

| Risk | Answer |
|---|---|
| Quality unproven | QC report per module · only `REFERENCE` sold |
| Medical expectations | Research use only, written on every board page |
| Support load | Getting-started guide, reference stacks, FAQ first |
| Copying | Open by design · the product is assembly + QC |
| Scope creep | No new sensing ICs, no new buses until qualified |

---

# Status · Sep 2026

<div class="stats s3">
<div><b>18</b><span>boards in the catalog</span></div>
<div><b>0</b><span>at <code>REFERENCE</code> today</span></div>
<div><b>5</b><span>repositories, all open</span></div>
</div>

- Every board at `DEVELOPMENT`: designed, documented, not yet measured
- v3 in design: smaller nodes, BLE and Wi-Fi controllers
- Store front: in development, closed

---

# Path to the first sale

1. **Qualify:** one EMG module and one feedback module to `REFERENCE`
2. **Couple:** measure the skin interfaces, pick one per use
3. **Wear:** casings, bracelet
4. **Integrate:** Python and LSL pipelines that match the reference modules
5. **Document:** getting started, user manual, FAQ
6. **Sell:** 1–2 reference stacks, shop opens for `REFERENCE` only

<p class="cap">Order from ROADMAP.md · dates to set</p>

---

# What stays out

<div class="cols">
<div>

- <span class="muted">New sensing ICs</span>
- <span class="muted">New communication buses</span>
- <span class="muted">Mass-production optimisation</span>

</div>
<div>

- <span class="muted">Consulting-driven product</span>
- <span class="muted">Clinical or medical claims</span>
- <span class="muted">Consumer market</span>

</div>
</div>

Focus: measured quality on a few modules.

---

# Open decisions

| Decision | Depends on |
|---|---|
| Price per tested module and per stack | QC time per unit, assembly quote |
| Content of the first reference stack | Phase 1 results |
| Pilot labs · 2 to 3 | Reference stack ready |
| Assembly partner | Standard PCBA vs in-house test |
| Dates | Phase 1 measurement effort |

---

<!-- _class: cover -->
<!-- _paginate: false -->

###### Next step

# Two modules, measured and published.

Then the first reference stack, then the shop.

<p class="url">aigh.tech · github.com/aightech/cleverhand</p>
