# Mechanical component references

These are candidate commercial components for CAD packaging and clearance studies, not validated printable parts or a committed actuator/amplifier selection.

| Component | Source | Status |
| --- | --- | --- |
| [XH-M542 V3 amplifier](xh_m542/) | Photo-derived parametric CadQuery assembly | Geometry validated computationally; dimensions not physically verified |
| [Dayton Audio ND91-4/8 speaker](dayton_nd91/) | Manufacturer CAD, verified import procedure | Original archive inspected; mechanical compatibility unverified |

## Reproduce the reference files

From the repository root:

```sh
python -m pip install -r mechanical/components/xh_m542/requirements.txt
python mechanical/components/xh_m542/xh_m542.py --render
python mechanical/components/dayton_nd91/import_cad.py /path/to/dayton-audio-nd91-8-and-4-3d-files.zip
```

The amplifier script exports STEP/STL and an optional axonometric PNG. Its supplied validation report records the original generated model; a new generation may differ in STEP metadata. The vendor import script verifies exact file hashes. Manufacturer binary assets are not vendored in this commit. No assembly integration, printable enclosure or safety validation has been completed.
