# Roadmap and decision log

Status: 2026-12-14, documentation baseline only.

| Stage | Deliverable | Exit gate | Status |
| --- | --- | --- | --- |
| M0 | Research, requirements and risk baseline | Owner reviews target interpretation | Documented |
| M1 | Candidate actuator comparison, measured dimensions, electrical/thermal model and complete BOM | Select driver and safety architecture; approve costs | Open |
| M2 | Low-level guarded actuator demonstrator with reference sensors | Verify measurement chain, stroke and load limits | Open |
| M3 | Parametric fixture CAD with STEP/STL/renders and drawings | Clearance, strength and modal review; print and assemble | Open |
| M4 | Host-based sine/sweep controller and characterization | Validated 0.2 g target or documented reduced envelope | Open |
| M5 | Random PSD generator and feedback | Synthetic DSP tests and measured PSD acceptance | Open |
| M6 | ESP32-S3 real-time firmware and host interface | Timing and fault tests; repeat sine/random acceptance | Open |
| M7 | Combined modes and repeatability/endurance | Measured operating envelope and reproducible release | Open |

## Decisions

- D01: use electrodynamic rather than rotating eccentric excitation; necessary for programmable spectra.
- D02: investigate a modified loudspeaker first; commercial linear voice coil remains an alternative.
- D03: use a conservative 10–150 Hz initial validation band; extend toward 500 Hz only with evidence. Earlier 2 kHz/20 g ideas are long-term aspirations, not requirements.
- D04: interpret 0.2 g as sine peak for initial sizing; if the intended meaning is 0.2 g²/Hz, it is a separate high-power requirement and changes sizing substantially.
- D05: use local closed-loop control and independent hardware protection; PC or web is supervisory only.
- D06: use English and parametric CAD with standard interchange exports; keep public data non-sensitive.
- D07: preserve citations and license obligations; project license pending owner choice.

## Next engineering tasks

Obtain the original archive/assembly instructions and driver model, confirm exact upstream license variant, compare at least three actuator candidates with manufacturer data, determine fixture/moving mass and required travel/current, select an independent displacement/thermal protection scheme, obtain a reference accelerometer, and prepare low-level measurement scripts. Do not purchase or freeze CAD until the force/stroke/thermal and safety reviews are complete. Decide whether the user wants 0.2 g peak sine, 0.2 g RMS random, or 0.2 g²/Hz random, and whether a larger payload/band is essential.

## Risks

| Risk | Mitigation |
| --- | --- |
| Voice-coil bottoming or static sag | Direct travel sensing, independent stops, conservative limits |
| Coil overheating or amplifier clipping | Current/temperature monitoring and derating |
| Fixture resonance, rocking or failure | Low-mass stiff metal fixture, transverse/modal tests, guard |
| Sensor noise and aliasing | Calibration, independent reference, bandwidth tests |
| PSD controller runaway near antiresonances | Regularized inversion, bounded drive, coherence checks |
| Printed part fatigue | Metal critical load paths, endurance and periodic inspection |
| Misleading qualification claims | Published vs measured evidence separation and explicit non-certification |
