# Dayton Audio ND91-4 / ND91-8

Manufacturer CAD reference supplied by the project owner. The same geometry archive contains STEP, STL and DWG. These are candidate actuator reference assets, not a validated shaker or a confirmed impedance choice.

- Manufacturer: Dayton Audio.
- [Product page and 3D scan download](https://www.daytonaudio.com/product/1045/nd91-8-3-1-2-aluminum-cone-full-range-driver-8-ohm).
- [Original manufacturer archive](https://www.daytonaudio.com/images/resources/3D-Scans/ND91-8_and_-4_3D_FIles.zip).
- Supplied archive SHA-256: `11fb09dba8fb7f798c63d44cf13ce49e6fe3dcd9f3c2b418b4b115f870cefe40`.

No redistribution license was included in the supplied archive. The reference download/import script preserves the original files without re-exporting them. Third-party rights remain with their respective owners; no project license is applied to these assets.

Run `python import_cad.py /path/to/dayton-audio-nd91-8-and-4-3d-files.zip` to import the exact owner-supplied archive, or `python import_cad.py` to attempt the manufacturer download. The script checks the archive and each member against SHA-256 before extraction into `vendor/`. This download endpoint has not been tested end-to-end from this environment.

| Original member | Size (bytes) |
| --- | ---: |
| ND91-8 and -4.step | 682239 |
| ND91-8 and -4.stl | 2970384 |
| ND91-8 and -4.dwg | 286255 |

Use STEP for mechanical integration. Confirm flange, mounting pattern, depth, cable clearance and moving envelope physically before manufacturing. Static manufacturer geometry is not evidence of usable dynamic stroke, force or fatigue life.
