# vibration-lab

A low-cost, single-axis electrodynamic vibration test bench for small electronic assemblies, sensors, connectors and mechanical fixtures, designed for desktop FDM manufacturing and quantitative closed-loop control.

**Status: research and requirements baseline (2026-12-14). No prototype, calibrated capability, firmware or production CAD exists yet. Candidate component CAD reference sources have been added.** This is a pre-compliance research instrument, not certified qualification equipment.

## Intended capabilities

- Fixed-frequency sine, logarithmic/linear sine sweep, programmable random acceleration PSD, and ultimately sine-on-random and multisine.
- Initial sine design target: 0.2 g peak across 10–150 Hz with a 100 g DUT; validate every combination of frequency, load, orientation and fixture.
- Initial random experiments: 0.001 g²/Hz flat over 10–150 Hz (0.374 g RMS); increase only within the measured operating envelope. 0.01 g²/Hz is a stretch experiment, not a guaranteed specification.
- Independent table and DUT acceleration measurements, transfer functions, resonance search, test logs and CSV exports.
- Parametric mechanical design, replaceable actuator and fixtures; ESP32-S3 real-time acquisition/control with a PC-based analysis and configuration interface.

The architecture is based on a modified commercial loudspeaker (voice-coil actuator), rather than a rotating eccentric mass, to support arbitrary broadband waveforms. The actuator, amplifier and suspension must be selected and characterized before committing to CAD.

## Engineering documentation

| Document | Purpose |
| --- | --- |
| [Requirements](docs/requirements.md) | Proposed measurable requirements and acceptance criteria |
| [Research notes](docs/research/brown-university-shaker.md) | Published precedent, approximate figure data, limitations and attribution |
| [Physics and sizing](docs/physics-and-sizing.md) | Sine, PSD, force, stroke, thermal and random peak calculations |
| [Mechanical and electrical design](docs/hardware-architecture.md) | Actuator selection, fixtures, electronics, sensor choices and preliminary BOM |
| [Control and DSP](docs/control-architecture.md) | Signal generation, FRF, sine and random feedback, safety and data formats |
| [Verification plan](docs/verification-plan.md) | Calibration, staged commissioning and load-dependent envelope |
| [Roadmap](docs/roadmap.md) | Decisions, open questions and implementation gates |
| [References](docs/references.md) | Primary sources and upstream licensing notes |
| [Example random profile](profiles/random-flat-low.csv) | Illustrative PSD input, not an authorized drive profile |
| [Example sine profile](profiles/sine-sweep.json) | Illustrative low-level sweep input |

See [AGENTS.md](AGENTS.md) for development conventions.

## Mechanical component references

See [mechanical/components](mechanical/components/README.md) for the refined XH-M542 V3 parametric amplifier model and the Dayton Audio ND91-4/8 manufacturer CAD import procedure. These are packaging references, not verified component selections.

## Research basis

Ho, Kumar and Harris, *Reconfigurable mechanical vibrations laboratory kit*, arXiv:2110.04668v2 (2022), [paper](https://arxiv.org/abs/2110.04668), [archive](https://doi.org/10.5281/zenodo.5888554), [upstream repository](https://github.com/harrislab-brown/Vibrations-Demo). The original is an educational shaker; this project proposes closed-loop quantitative extensions. Upstream files are not vendored.

## Safety

Do not energize an unguarded or uncharacterized assembly. Provide independent power interruption, travel limits, temperature/current protection, watchdogs, and secure DUT retention. No automatic restart after faults. Start at a reduced level and never treat calculated or published results as this machine's safe capability.

