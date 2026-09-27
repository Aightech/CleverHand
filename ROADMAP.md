# CleverHand · roadmap

From a broad experimental platform to a small set of measured, reference-grade modules.

Principle: **qualify before expanding.** Measurement, documentation and reproducibility come
before new features. Dates are not set; the order is.

Slide versions: [overview](docs/decks/overview.md) · [technical](docs/decks/technical.md) ·
[business](docs/decks/business.md).

---

## Phase 0 · Baseline stabilisation (now)

**Objective:** Ensure the existing platform is internally consistent and testable.

### Tooling

* [ ] Validate and freeze the configuration GUI (parameters, persistence, error handling)
* [ ] Ensure GUI reflects module metadata (SKU, readiness, capabilities)

### Metadata & CI

* [ ] Finalise readiness schema and CI enforcement
* [ ] Enforce:

  * valid SKU in every module
  * readiness declared in `description.yaml`
  * QC requirements for ALPHA / REFERENCE modules
* [ ] Add CI checks for missing QC artifacts on REFERENCE modules

---

## Phase 1 · Core signal qualification (highest priority)

**Objective:** Measured numbers for CleverHand’s sensing and actuation.

### Modules — EMG (critical path)

* [ ] Evaluate ADS1293 module

  * noise floor
  * bandwidth
  * gain accuracy
  * stability (long run)
* [ ] Evaluate ADS1298 module
* [ ] Evaluate INA333 module
* [ ] Promote **one EMG module** to REFERENCE status (after FULL QC)

### Modules — IMU

* [ ] Evaluate ICM-20948 module

  * timing stability
  * drift
  * noise characteristics

### Modules — Electro-tactile

* [ ] Evaluate FES module

  * output range
  * waveform fidelity
  * safety envelope (research use)

### Modules — Vibro-tactile

* [ ] Evaluate STSPIN240 module

  * amplitude control
  * latency
  * repeatability

**Deliverables (Phase 1 exit criteria):**

* At least one **REFERENCE-grade sensor module**
* At least one **REFERENCE-grade actuator module**
* QC profiles + passing QC reports committed

---

## Phase 2 · Interface and contact evaluation

**Objective:** Understand and document **human–device coupling quality**.

### Interfaces

* [ ] Evaluate raw PCB pad impedance (skin contact)
* [ ] Evaluate copper spheres
* [ ] Evaluate gold-plated cylinders
* [ ] Evaluate jack extension module
* [ ] Compare repeatability and comfort across interfaces

**Deliverables:**

* Quantified comparison tables
* Clear recommendations per use case (EMG density vs comfort vs stability)

---

## Phase 3 · Mechanical integration and wearability

**Objective:** Make CleverHand usable on the body, not only on the bench.

### Casings & Supports

* [ ] Design casing for individual modules
* [ ] Design casing for controller
* [ ] Design semi-rigid placement grid (modular body layout)
* [ ] Design flexible bracelet for arm placement
* [ ] Design flexible mesh for torso placement

**Constraints:**

* No electrical redesign unless strictly required
* Mechanical designs must remain open and reproducible

---

## Phase 4 · Software and SDK consolidation

**Objective:** One working pipeline per language, in the tools labs already use.

### SDKs & Interfaces

* [ ] Validate C++ SDK
* [ ] Validate Python wrapper
* [ ] Create MATLAB wrapper
* [ ] Create ROS node
* [ ] Create LSL interface

**Priority order:**

1. Python
2. LSL
3. MATLAB
4. ROS

**Deliverables:**

* One “golden” acquisition pipeline per language
* Example scripts that match REFERENCE modules

---

## Phase 5 · Documentation and externalisation

**Objective:** A new lab gets started without direct support.

### Documentation

* [ ] Getting started guide (hardware + software)
* [ ] User manual
* [ ] Developer manual
* [ ] Maintenance manual
* [ ] Troubleshooting guide
* [ ] FAQ
* [ ] Glossary

Documentation must be:

* module-SKU aware
* aligned with readiness levels
* explicit about limitations and non-clinical use

---

## Phase 6 · Reference stacks and distribution readiness

**Objective:** From platform to reference system: frozen, measured, orderable.

* [ ] Define 1–2 **reference stacks**

  * controller + COM + sensor + interface (+ actuator)
* [ ] Validate full-stack operation end-to-end
* [ ] Freeze hardware revisions for reference stacks
* [ ] Enable shop access for REFERENCE modules only
* [ ] Publish QC-backed reference demos

---

## Non-goals (until further notice)

* Adding new sensing ICs
* Adding new communication buses
* Optimising for mass production
* Turning CleverHand into a consulting-driven product

---

## Success criteria (project level)

CleverHand can be considered **stable** when:

* REFERENCE modules exist and are QC-backed
* A new lab can reproduce a demo without direct support
* Documentation answers most onboarding questions
* Hardware, firmware, and software changes slow down naturally

