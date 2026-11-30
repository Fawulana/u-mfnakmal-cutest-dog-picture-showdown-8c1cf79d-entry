"""Cutest Dog Picture Showdown entry.

Writes the bundled AI-generated corgi puppy portrait (dog.png) to
/output/entry.png, byte-identical. Deterministic, offline, stdlib only:
no network, no environment variables, no randomness.
"""

import hashlib
import os
import struct
import sys

ASSET_NAME = "dog.png"
EXPECTED_SHA256 = "aff61c57cb0dd809de3ba75508d5f7dac14f7535f6eb04141b105ca5cfd97e36"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(here, ASSET_NAME)

    with open(asset_path, "rb") as f:
        data = f.read()

    # The asset is a whole PNG; confirm its magic bytes and the gate caps.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("error: bundled asset is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("error: bundled asset exceeds 1 MiB", file=sys.stderr)
        return 1
    # Read the PNG IHDR dimensions (bytes 16-23) and enforce the 1024 cap.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"error: bundled asset is {width}x{height}, over 1024", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("error: bundled asset hash mismatch", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)

    print(f"wrote {out_path} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
