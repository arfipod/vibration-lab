"""Import and verify the Dayton Audio ND91-4/8 manufacturer CAD archive.

Usage: python import_cad.py [path/to/archive.zip]
Without an archive, download from the manufacturer's published resource.
The vendor files are kept unmodified. No license is inferred.
"""
from pathlib import Path
import argparse
import hashlib
import io
import urllib.request
import zipfile

SOURCE = "https://www.daytonaudio.com/images/resources/3D-Scans/ND91-8_and_-4_3D_FIles.zip"
ARCHIVE_SHA256 = "11fb09dba8fb7f798c63d44cf13ce49e6fe3dcd9f3c2b418b4b115f870cefe40"
FILES = {
    "ND91-8 and -4.dwg": (286255, "18fc6c4ed6bb5e8597df4f98e0653eea43aba919bf9a3aec3ef4ff2c6194cf34"),
    "ND91-8 and -4.step": (682239, "f058055f283a1c40b7219d15a1d1627c1f84118eb11e961e155136cabb481107"),
    "ND91-8 and -4.stl": (2970384, "d0e67e5b8ae05ce555d0136003463addb14c918366791c1a235acdbdb1c28029"),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path)
    args = parser.parse_args()
    if args.archive is not None:
        data = args.archive.read_bytes()
    else:
        with urllib.request.urlopen(SOURCE, timeout=60) as response:
            data = response.read(10_000_001)
        if len(data) > 10_000_000:
            raise ValueError("Unexpected archive size")
    archive_digest = hashlib.sha256(data).hexdigest()
    if archive_digest != ARCHIVE_SHA256:
        print(f"Archive SHA-256 differs ({archive_digest}); checking exact member names, sizes and SHA-256 before accepting")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if sorted(archive.namelist()) != sorted(FILES):
            raise ValueError("Unexpected archive contents")
        contents = {name: archive.read(name) for name in FILES}
    for name, (size, digest) in FILES.items():
        raw = contents[name]
        if len(raw) != size or hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f"Hash or size mismatch: {name}")
    out = Path(__file__).resolve().parent / "vendor"
    out.mkdir(exist_ok=True)
    for name, raw in contents.items():
        dest = out / name
        if dest.exists() and dest.read_bytes() != raw:
            raise FileExistsError(f"Refusing to overwrite modified file: {dest}")
    for name, raw in contents.items():
        (out / name).write_bytes(raw)
        print(f"Verified {name}")

if __name__ == "__main__":
    main()
