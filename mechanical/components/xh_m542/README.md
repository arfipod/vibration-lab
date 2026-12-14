# XH-M542 V3 — refined dimensional reconstruction

Parametric CadQuery 2.8 assembly, units millimetres. Origin: lower-left PCB corner in top view, connector edge Y=0, PCB underside Z=0. Run `python xh_m542.py --render` to regenerate the STEP, STL, validation and optional VTK render.

## Reference dimensions and provenance

| Feature | Refined value | Basis |
|---|---|---|
| PCB outline | 79 × 54 | Nominal generic XH-M542 listing (another listing says 79.9 × 54.2) |
| Overall assembly | 79 × 54 × 16 | Nominal vendor envelope, reproduced in CAD |
| PCB thickness | 1.6 | Assumption, standard FR-4 |
| Mounting pitch | 71.4 × 46.0 | Photo estimate, not a controlled mechanical drawing |
| Mounting holes | Ø3.3 finished | Photo estimate |
| Screw terminal contact pitch | 5.08 | Standard low-profile two-pole family; photo screw centres approximately 81–83 px apart for a board width approximately 1240 px (about 5.2 mm); compatible with 5.08, cannot distinguish 5.0 confidently |
| Terminal housing | 10.8 × 10.2 × 10.2 | Photo outline and comparable low-profile terminal geometry, exact part unknown |
| Terminal centres X | 18.8, 39.7, 60.3 | Photo-scaled, nominal PCB length 79 |
| Terminal pin row Y | 7.6 | Photo estimate; screw axis Y=7.4 |
| Bulk capacitor | Ø10 × 10.2 overall | Reference UT337M035HGKTA matches visible 330/35V/UT marking; manufacturer not confirmed |
| Capacitor base | 10.3 × 10.3 × 0.85 | Comparable UT package and photo estimate, height included in overall 10.2 |
| Inductor | 12.5 × 12.5 × 7.0 | 330 marking (33 µH); photo footprint and CDRH127-type envelope; height approximate |
| Trimmer | 6.5 × 6.5 × 4.2 | RM065-like construction, marking 103 and reference catalog |
| Heatsink | 51.8 × 26.2 | Photo outline; height set to match published nominal assembly envelope |

## Source references
- Board: https://www.smart-bes.com/product-699-30445.html ; https://manuals.plus/ae/1005004694813711
- Capacitor: https://www.aillencapacitors.com/product/35v-330%C2%B5f-%C2%B120-247ma-2k-hours-ut-series/ ; https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5335/UT337M035HGKTA.pdf
- Terminal pitch and comparable housing (not identified as the installed component): https://www.camdenboss.com/products/datasheet/CTB0558_series_D.pdf ; https://www.lcsc.com/product-detail/Screw-Terminal-Blocks_Cixi-Kefa-Elec-KF301-5-0-2P_C474881.html
- Inductor comparator: https://www.digikey.com/en/products/detail/sumida-america-components-inc/CDRH127-HPNP-330MC/21812246
- Trimmer comparator: https://www.micros.com.pl/en/potentiometers/

The photographs are marketing images with perspective and unknown lens correction, not calibrated orthographic views. Component references are plausible equivalents rather than verified manufacturer part numbers. No exact copper routing or hidden components are claimed. STEP validity is geometric, not confirmation of fit or collision-free assembly. Verify hole centres, board thickness and maximum component height with calipers before producing a close-fitting enclosure. Allow at least 1 mm lateral clearance, 2–3 mm underneath, and separate clearance for terminal wiring and airflow as required.
