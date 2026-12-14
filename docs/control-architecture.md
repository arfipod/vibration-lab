# Control, signal processing and data architecture

## System partition

The embedded system owns deterministic waveform output, acquisition, safety and amplifier enable. The PC owns profile editing, visualization, advanced analysis and reporting. Start with a PC-driven low-level bench prototype; migrate real-time work to ESP32-S3 (ESP-IDF, C/C++, FreeRTOS) after plant identification. Do not rely on the PC or network for emergency protection.

```mermaid
flowchart TD
    P[Profile and safety envelope] --> G[Waveform generator]
    G --> D[I2S DAC and amplifier]
    D --> S[Electrodynamic actuator and fixture]
    S --> A[Table acceleration and DUT sensors]
    A --> E[Amplitude or PSD estimator]
    E --> C[Bounded feedback controller]
    C --> G
    A --> L[Data logger and host visualization]
    M[Current, temperature, displacement and interlocks] --> F[Independent safety supervisor]
    F --> D
    F --> G
```

## Sine and sweep

Use a phase accumulator to keep continuous phase during frequency changes. Set sine peak g explicitly; implement ramp-in, steady dwell and ramp-out. Estimate fundamental amplitude using synchronous demodulation (I/Q or coherent FFT) rather than raw peak detection. Apply a bounded, slow PI loop to amplitude with feedforward from the measured plant, anti-windup, settling checks and gain scheduling. Do not integrate through saturation or lost sensor data. Sweep rate must be slow enough for the plant and estimator to settle; record actual instantaneous frequency. For resonance search, start at low acceleration and record transmissibility and phase of DUT/table. Limit response at sensitive resonances.

## Random PSD control

The input profile is one-sided acceleration PSD in g²/Hz, with strictly increasing frequencies, explicit band edges and interpolation (linear or log-log). Reject negative, nonfinite and out-of-envelope input. Compute total RMS, predicted displacement and current before arming.

1. Estimate the loaded acceleration/voltage FRF H(f) = S_av(f)/S_vv(f) and coherence from low-level broadband or stepped-sine measurements. H units: g/V; complex spectra are synchronized. Reject low coherence, unexcitable bins and uncertain regions.
2. Feedforward drive PSD in V²/Hz: S_vv,target = S_aa,target / (|H|² + lambda), with regularization lambda in (g/V)². Bound the inversion by voltage, force, current, displacement and thermal limits. Never compensate a deep notch by unlimited gain.
3. Generate continuous, band-limited Gaussian excitation with fresh random phase or filtered white noise. For an N-point inverse DFT with inverse normalization 1/N and sample rate fs, interior complex bin coefficients may use independent unit-variance normal real/imaginary parts scaled by sqrt(S_vv[k]*fs*N/4). Use conjugate symmetry, zero DC and Nyquist for an interior band. Validate normalization and overlap/window effects empirically. Avoid looping one short deterministic block; use continuous filtering or validated overlap-add with smooth updates.
4. Measure acceleration PSD using Welch averaging (one-sided, window-energy-normalized, e.g. Hann, 50% overlap); integrate PSD to compare with time-domain RMS. Example initial estimator: fs=3200 Hz, N=4096, delta_f=0.78125 Hz, with enough independent averages for confidence. Document edge bin treatment, effective degrees of freedom, interval and uncertainty.
5. Update drive spectrum slowly after averaging. For active bins, error_dB = 10*log10(S_target/S_meas); apply bounded smoothed correction in log-power, limited per iteration and with noise-floor regularization. Preserve waveform continuity. Measure convergence and stability under different loads. Abort on unsafe response, loss of coherence, sustained error or saturation, not merely on failure to converge.

Crest factor is statistical; check actual displacement and instantaneous acceleration, voltage/current and temperature. Hard clipping changes the target PSD and creates distortion; prefer safe derating or abort. Report any limiting and failed tolerance instead of labeling the run successful. Do not silently normalize a requested PSD to a different RMS.

## Sine-on-random and multisine

Later mode: independent deterministic sine tones superimposed on the random drive. Control tones by coherent demodulation and broadband PSD separately, excluding the tone leakage region from random estimation using a documented rule. Evaluate combined peak excursion and drive limits. Support explicit tone peak amplitudes, frequencies, phase conventions and sweep rules. Imported measured spectra must use a documented sensor reference, units and band. A PSD reproduces second-order statistics, not the original time waveform.

## Timing, calibration and telemetry

Use hardware-timed samples/data-ready interrupts, DMA for I2S and bounded producer-consumer buffers. Detect sample gaps, clipping, missed deadlines and DAC underruns. Synchronize table/DUT acquisition and drive measurement; record clock rates, timestamps, offsets and channel delay. Apply measured calibration and anti-alias filters. Confirm usable bandwidth separately from sample rate.

Proposed state machine: BOOT -> IDLE -> CONFIGURED -> ARMED -> RAMP_UP -> RUNNING -> RAMP_DOWN -> IDLE. Any unsafe state -> FAULT (latched, drive disabled). Reset only after local inspection and explicit acknowledgement. E-stop physically interrupts drive independently of firmware. Communications loss, watchdog failure, sensor saturation/stale samples and limit violations inhibit drive.

Raw CSV fields: timestamp_s, table_ax_g, table_ay_g, table_az_g, dut_ax_g, dut_ay_g, dut_az_g, drive_v, coil_current_a, displacement_mm, temperature_c, status_flags. Separate metadata JSON: run ID, firmware/CAD revisions, profile and seed, nominal/actual sample rate, calibration IDs, fixture/payload mass and orientation, limits, ambient conditions, timestamps, faults, PSD settings and pass/fail criteria. Unknown readings must be marked missing, never fabricated as zero. Store raw and derived data separately.

## Proposed software layout

- firmware/: drivers, acquisition, waveform, control, safety, transport, tests.
- host/: profile validation, signal synthesis reference, PSD/FRF analysis, reporting.
- web/: local configuration and monitoring UI (non-safety-critical).
- mechanical/: parametric CadQuery and released exports.
- calibration/: calibration procedures and records.
- experiments/: dated manifests, synthetic examples and public test results.

No code in these subsystems has yet been implemented or tested.
