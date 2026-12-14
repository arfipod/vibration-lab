# Project instructions

- Use English throughout: source, identifiers, comments, documentation, commit messages, UI and filenames.
- Distinguish published results, calculated estimates, requirements, simulated data and measured results. Never claim a test or capability has been achieved without evidence.
- Preserve SI units internally; use g = 9.80665 m/s², peak versus RMS explicitly, one-sided PSD in g²/Hz, and unambiguous CSV headers.
- Mechanical sources should be readable parametric CadQuery. Export STEP, STL and an axonometric render for each validated printable model. Keep dimensions, print orientation, tolerances and revision metadata with sources. Target a desktop Ender 3 V2-class FDM printer; use measured printer clearances, not guesses.
- Firmware should use ESP-IDF, modern C/C++ and FreeRTOS with separable drivers, waveform generation, acquisition, control and safety. Prefer deterministic data paths and hardware-independent tests. PC analysis may use Python/NumPy/SciPy. Keep test fixtures and synthetic data clearly labeled.
- Safety is independent of the UI/network. No drive without valid calibration, local arm, measured limits and healthy sensors. Faults latch; power removal must work without software. Do not bypass these controls for convenience.
- Keep upstream attribution and license notices if importing assets. Do not add a blanket project license until the owner selects one; document third-party licenses separately.
- Never commit proprietary, employer-specific, personal or sensitive vibration profiles into this public repository. Use synthetic examples and public sources only.
- Update requirements, verification evidence and roadmap whenever decisions change. Do not silently expand the operating envelope. Do not fabricate BOM links, test results or generated files.
