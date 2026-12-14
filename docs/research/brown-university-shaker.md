# Research note: Brown University educational shaker

Source: Ian Ho, Ajay Harishankar Kumar and Daniel M. Harris, *Reconfigurable mechanical vibrations laboratory kit*, arXiv:2110.04668v2, February 2022. [Paper](https://arxiv.org/pdf/2110.04668); [archived files](https://doi.org/10.5281/zenodo.5888554); [upstream code and CAD](https://github.com/harrislab-brown/Vibrations-Demo). Section references below use the preprint.

## Evidence and interpretation

The study demonstrates a repurposed 3-inch, 15 W loudspeaker in a modular educational fixture. Its central dust cover is removed and a threaded resin insert bonded into the voice coil transfers motion to a rod. A 12 V powered audio amplifier receives a computer waveform; the original housing is 6.35 mm MDF. A separate light channel provides optional stroboscopic visualization. The insert can collide with the magnet at excessive travel, and orientation and load affect the available stroke.

The characterization setup used an ADXL335 and Arduino Uno with a small added nut/adapter load, not a specified 100 g test table. The authors report mean THD of 12.7% ± 6.9% across measurements at 30, 60 and 90 Hz. Their teaching experiments cover single/two-degree-of-freedom systems, passive isolation, a nonlinear oscillator and standing waves. Random excitation and active control appear as future extensions, not demonstrated closed-loop capabilities.

## Approximate reading of Figure 3B

Figure 3B (PDF page 15) plots equivalent sinusoidal peak displacement inferred from measured peak acceleration. The following manually estimated points are for order-of-magnitude discussion only; they are not original raw data and must not be used as machine limits. See [CSV](brown-figure3-approx.csv). Acceleration is calculated from displacement using a = (2*pi*f)^2*A / 9.80665, with A in meters.

| Hz | Approx. peak mm | Derived peak g |
| ---: | ---: | ---: |
| 10 | 9.1 | 3.66 |
| 20 | 2.0 | 3.22 |
| 30 | 0.95 | 3.44 |
| 50 | 0.41 | 4.13 |
| 70 | 0.20 | 3.94 |
| 100 | 0.075 | 3.02 |
| 150 | 0.024 | 2.17 |

The ADXL335 has a nominal ±3 g minimum specified measurement range (typical ±3.6 g per datasheet); several derived points are above this, so measurement saturation and uncertainty cannot be excluded. These estimates do not establish true linear travel, useful force, broadband RMS, calibrated accuracy, continuous duty, or performance with a different payload. The plotted displacement is inferred, not a direct stroke measurement. Do not attempt to reproduce the reported maximum by intentionally bottoming out.

## Project implications

Use the loudspeaker as proof of architectural feasibility. Compare the original driver with larger low-frequency drivers or purpose-built voice coils, then identify the actual transfer function with the intended fixture and payload. Develop independent travel measurement and protection, lower-distortion operation and real-time acceleration feedback. Keep the table lightweight and avoid side-loading the voice coil. The five teaching experiments provide useful ideas for resonance and transmissibility demos but do not validate the proposed random controller.

The paper is CC BY 4.0; it identifies documentation as CC BY 4.0 and hardware/software as CERN OHL v2. Check the precise variant and file-level notices in the upstream archive before reuse. No upstream files have been copied here. No local PDF, CAD or assembly archive was inspected; the paper text and Figures 1 and 3 were reviewed through the online PDF.
