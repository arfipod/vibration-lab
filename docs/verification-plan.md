# Verification and commissioning plan

No tests have been executed. This document defines a proposed method, not permission to energize a prototype. Commissioning requires a guarded assembly, independent hardware power removal, secure mounting, validated travel/current/temperature limits and a qualified operator. Use expendable dummy loads before valuable electronics.

## Gate 0: offline verification

- Review actuator datasheet, dimensions, force/stroke/thermal model, supply and amplifier compatibility; measure unpowered clearances and load path.
- Verify stop/guard retention, fasteners, fixture center of mass, wire strain relief, and the absence of side-load interference through the full permitted stroke.
- Test PSD normalization using synthetic Gaussian signals and known sinusoids; compare integrated PSD and time RMS, test sine/sweep phase continuity, profile validation and limit logic.
- Simulate sensor loss, stale data, saturation, buffer overrun, invalid commands, watchdog and emergency stop. Require a latched safe state and no automatic restart.

## Gate 1: measurement chain

- Static six-position accelerometer checks for offset/scale and cross-axis behavior; compare dynamic amplitude/phase with a calibrated reference over the band. Static gravity calibration alone is insufficient for dynamic claims.
- Verify actual sample rate, anti-alias response, sensor range and noise floor, timing/phase alignment and independent voltage/current/displacement/temperature channels.
- Verify hardware e-stop and amplifier disable with no DUT. Establish conservative physical travel limits on both sides of equilibrium including vertical sag; never find limits by deliberate collision.
- Confirm a rigid, low-amplitude fixture response with a second sensor and inspect transverse motion.

## Gate 2: characterize actuator and load

At each safe orientation, test dummy DUT masses 0, 25, 50, 100, 200 g (200 g only if justified). Record actual total moving mass separately. Use stepped frequencies 10, 15, 20, 30, 40, 50, 60, 75, 90, 100, 120 and 150 Hz, adding points near resonances. Begin at a low, preapproved level, ramp slowly and stop at any limit or abnormal sound/temperature. Hold each frequency long enough for settling and analysis; extend band only after evidence.

At each point record table fundamental peak g, DUT and transverse motion, voltage/current RMS and peak, displacement peak, temperature, THD, coherence, drive limits and failure flags. Repeat selected points to measure repeatability and sustained thermal behavior. A safe usable operating envelope is the intersection of mechanical, electrical, metrological and thermal limits with engineering margin.

## Gate 3: sine acceptance

With a 100 g dummy payload, demonstrate 0.2 g peak across validated 10–150 Hz points; target steady-state error ≤5% and THD ≤5%, with measurement uncertainty and harmonic bandwidth documented. Compare independent reference, report any gaps, and repeat after reassembly. Determine cross-axis and uniformity thresholds from application requirements before declaring acceptance. If any target fails, narrow the declared envelope rather than extrapolate.

## Gate 4: random acceptance

Start below the first illustrative profile. Test low-level flat PSD, then shaped breakpoints; advance to 0.001 g²/Hz over 10–150 Hz only after validating predictions and limits. Compare measured versus target Welch PSD (predeclared bin/band rule, averaging and statistical confidence), RMS, crest factor, peak displacement/current and temperature. Target ±3 dB in approved in-band bins; distinguish edge behavior and random statistical uncertainty. Add endurance and repeatability tests. Stretch profile 0.01 g²/Hz is optional, not assumed feasible.

## Gate 5: combined and DUT tests

After random and sine are verified independently, test sine-on-random and multisine against combined limits. Measure tone accuracy and broadband PSD separately. Then test small secured electronic assemblies with independent functional telemetry; correlate transient errors with time/acceleration and distinguish fixture resonances from DUT modes. No employer or confidential datasets in this public project.

## Record template

Each run records hardware/firmware revision, calibration and uncertainty, fixture/payload and orientation, profile/seed, actual sample rate, analysis settings, duration, ambient conditions, measured results, aborted regions, pass/fail evidence and operator notes. Maintain an operating envelope table with columns frequency_hz, dut_mass_g, moving_mass_g, orientation, max_sine_peak_g, max_random_rms_g (with profile ID), max_peak_displacement_mm, max_current_a, duration_s, temperature_c, thd_pct, transverse_g, uncertainty, run_id. Never fill unknown cells with invented values.

Reference methods: IEC 60068-2-6 (sinusoidal) and IEC 60068-2-64 (broadband random). Review the applicable edition and test specification before claiming conformity; this bench is not qualified to either standard.
