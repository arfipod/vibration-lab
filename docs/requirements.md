# System requirements (proposed baseline)

All numerical values are engineering targets pending design review and verification. The system shall reject any request outside its measured load-specific capability envelope. The user requested both sine and random spectrum operation; 0.2 g is interpreted here as a sine peak target, not a confirmed random PSD requirement.

| ID | Proposed requirement | Verification |
| --- | --- | --- |
| SYS-01 | Single controlled axis; reorientable fixture for sequential axes | Inspection and axis test |
| SYS-02 | 10–150 Hz initial band; 500 Hz extension only after characterization | Measured frequency response |
| SIN-01 | 0.2 g peak across initial band with 100 g DUT; stretch 2 g where feasible | Calibrated loaded sweep |
| SIN-02 | Fixed sine and linear/log sweeps with duration, ramp and dwell | Synthetic and bench tests |
| SIN-03 | Target steady sine amplitude error ≤5% after settling, THD ≤5% | Independent calibrated reference; define harmonics and analysis bandwidth |
| RND-01 | User-defined one-sided PSD breakpoints, interpolation and band edges | Parser and PSD tests |
| RND-02 | Initial experiment 0.001 g²/Hz over 10–150 Hz, stretch 0.01 g²/Hz subject to limits | Loaded PSD and RMS measurement |
| RND-03 | Target ±3 dB PSD tolerance over validated in-band bins, with predeclared averaging, edge handling and abort bands | Welch PSD comparison |
| MIX-01 | Sine-on-random and multisine in a later gated release | Verify combined peaks, total RMS and separated tone/broadband levels |
| MEC-01 | Initial 80 × 80 mm lightweight fixture concept, 100 g payload; avoid parasitic modes | Mass/geometry and modal tests |
| MEC-02 | Compact FDM-printable fixed parts; metallic load path and fasteners; travel stops and guarded motion | Design inspection and fatigue testing |
| DAQ-01 | Table triaxial sensor plus optional independent DUT sensor; nominal ≥3200 samples/s per axis for V1; anti-aliasing and measured bandwidth | Timing, calibration and spectral tests |
| DAQ-02 | Timestamped raw data and test metadata, calibration ID, fixture and load ID, units, clipping/overrun flags | Export and fault-injection tests |
| SAF-01 | Independent hardware emergency stop and amplifier disable; no automatic restart | Physical interruption test |
| SAF-02 | Enforce measured stroke, current, voltage, temperature, acceleration, sensor validity and watchdog limits | Staged fault injection |
| SAF-03 | Reject unknown/invalid profiles and stale calibration; ramp up/down; local arm; latch faults | State-machine tests |
| UI-01 | Configure profiles, display actual versus target, FRF/PSD/time trace, status and export | UI integration tests |
| COST-01 | Aim at EUR 75–150 for early prototype, excluding tools and reference calibration equipment | Verified BOM |

## Operating envelope

A single maximum acceleration is not sufficient. Record achievable sine peak and random RMS/PSD for each frequency band, payload, fixture, orientation, duration and ambient condition. Record maximum clean stroke, drive voltage/current, thermal equilibrium, THD, and transverse acceleration. Report limits separately for short tests and sustained operation. Define uncertainty, confidence and margin before publishing verified specs. Random peaks are statistical; a 3-sigma figure is not a guaranteed bound.

No regulatory or aerospace qualification claim is intended. Relevant test standards are methodological references, not compliance assertions.
