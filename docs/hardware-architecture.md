# Hardware architecture

## Concept and actuator selection

Use a commercial loudspeaker as a low-cost electrodynamic actuator. A rotating eccentric motor ties force to rotation speed and cannot synthesize arbitrary broadband spectra; a crank also imposes kinematic constraints. A purpose-built voice coil is the fallback if loudspeaker distortion, force or longevity is unacceptable.

Compare a 3-inch/15 W reference class and 4–5.25-inch low-frequency candidates. Obtain manufacturer datasheets: Bl, Xmax (one-way linear stroke, not mechanical clearance), Xmech where available, Mms, Cms, Fs, Re, Le, impedance curve, thermal rating and physical dimensions. Use measured force/response and temperature with the actual mass; rated audio watts alone are insufficient. No specific commercial driver is selected. Dayton Audio ND91-4/8 is a candidate with a manufacturer CAD reference; the XH-M542 V3 amplifier has a photo-derived mechanical model. See [component references](../mechanical/components/README.md). Neither candidate has been electrically or mechanically qualified.

## Mechanical layout (concept only)

Fixed, rigid and ballasted base; replaceable actuator cartridge; coaxial drive rod and lightweight moving fixture; optional symmetric metal leaf-spring flexures or suitable linear guide to resist lateral loads and rocking without over-constraining the loudspeaker suspension. Measure combined stiffness and static sag. The table must not be supported by the delicate voice coil alone without verifying its load capacity. Protect against lateral loads and collision; keep the moving center of mass on axis. Provide replaceable fixture interfaces, captive fasteners, noncontact normal-travel stops and an impact-rated guard. A separate noncontact displacement sensor is preferred for stroke protection; acceleration integration is not a reliable absolute position sensor.

Initial envelope concept ~180 × 180 × 160 mm, table ~80 × 80 mm (not a frozen dimension). An 80 × 80 × 3 mm aluminum plate weighs ~52 g before machining; minimize moving mass with a verified stiff geometry. PETG fixed brackets or other tested materials, metal threaded inserts/through bolts, spring-steel flexures, and aluminum load paths are candidates. Do not use printed springs or safety-critical printed restraints without endurance evidence. Use modal checks and fatigue tests, account for FDM anisotropy, creep, temperature and resonance. At 100 Hz, 1 h is 360,000 cycles. Use CAD interference checks including full stroke and fixture cable strain relief. Parametric CadQuery sources, STL/STEP and axonometric render for each released design.

## Electrical layout

PC configuration/analysis <-> ESP32-S3 via USB; optional local web UI. ESP32 I2S DAC -> low-frequency-capable power amplifier -> actuator. Table and DUT triaxial accelerometers via SPI/data-ready where possible. Measure actual amplifier voltage and coil current with appropriately isolated/differential circuitry; track coil/magnet temperature and displacement. Hardware emergency stop removes drive power or independently disables the amplifier with fail-safe defaults; controller monitors interlock status. Use fused, enclosed low-voltage supply, proper wire gauge, grounding/strain relief and thermal management. Many class-D modules have bridged outputs: never ground either speaker terminal unless the datasheet permits it. Verify amplifier low-frequency coupling, gain, clipping, load compatibility and protection. DC offsets and audio high-pass filtering can invalidate low-frequency commands.

## Sensors

ADXL345 is a low-cost evaluation candidate (±16 g setting, max ODR 3200 Hz; output bandwidth and noise must be checked). At 0.2 g, quantization/noise and calibration may dominate; use coherent averaging and characterize the noise floor. ADXL357 or a suitable calibrated accelerometer is an upgrade candidate; confirm range, anti-aliasing, bandwidth, noise, mounting and independent reference. Sensor ODR is not usable bandwidth; for 500 Hz extension verify amplitude/phase and anti-alias margin. Mount the control sensor rigidly on the table near the DUT interface, away from flexible corners; measure the other two axes and use synchronized DUT sensing for transmissibility.

## Indicative BOM, not quotes

| Item | Estimate EUR | Status |
| --- | ---: | --- |
| Low-frequency driver | 20–35 | Candidate class only |
| Amplifier | 10–20 | Match impedance, voltage and frequency |
| ESP32-S3 | 6–10 | Proposed |
| I2S DAC | 4–8 | Proposed |
| Two accelerometers | 8–20 | Low-cost evaluation |
| Low-voltage PSU | 12–20 | Size after load model |
| Printed parts | 5–10 | No CAD yet |
| Plate and fasteners | 10–20 | No design yet |
| Subtotal | 75–143 | Excludes guard, independent safety and measurement equipment |

The safety/measurement items can increase total cost. No components have been purchased or verified in this project. Prototype with an existing computer/audio source before committing to embedded electronics if practical.

