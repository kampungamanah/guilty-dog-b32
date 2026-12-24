#!/usr/bin/env python3
"""Caught Red-Pawed: write the committed artwork to /output/entry.png.

Pure standard library. The picture ships beside this program as
artwork.png; the program validates it against the contest gate
(whole PNG, exactly 1024x1024, at most 1 MiB) and writes it
deterministically and atomically, so an interrupted run never
leaves a truncated entry behind.
"""
import binascii
import os
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> None:
    if not data or len(data) > MAX_BYTES:
        raise ValueError(f"artwork size {len(data)} outside 1..{MAX_BYTES}")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("artwork is not a PNG")
    offset = 8
    seen_ihdr = False
    seen_idat = False
    seen_iend = False
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError("truncated PNG chunk")
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        kind = data[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(data):
            raise ValueError("PNG chunk overruns file")
        payload = data[offset + 8:offset + 8 + length]
        (crc,) = struct.unpack(">I", data[offset + 8 + length:end])
        if binascii.crc32(kind + payload) & 0xFFFFFFFF != crc:
            raise ValueError(f"bad CRC in {kind!r} chunk")
        if not seen_ihdr:
            if kind != b"IHDR" or length != 13:
                raise ValueError("first chunk must be a 13-byte IHDR")
            width, height = struct.unpack(">II", payload[:8])
            if (width, height) != (1024, 1024):
                raise ValueError(f"artwork is {width}x{height}, need 1024x1024")
            bit_depth, color_type, compression, filter_m, interlace = payload[8:13]
            if bit_depth not in (1, 2, 4, 8, 16) or color_type not in (0, 2, 3, 4, 6):
                raise ValueError("IHDR bit depth / color type not a PNG value")
            if compression != 0 or filter_m != 0 or interlace not in (0, 1):
                raise ValueError("IHDR compression/filter/interlace not a PNG value")
            seen_ihdr = True
        elif kind == b"IHDR":
            raise ValueError("duplicate IHDR")
        if kind == b"IDAT":
            if length == 0:
                raise ValueError("empty IDAT chunk")
            seen_idat = True
        if kind == b"IEND":
            if length != 0 or end != len(data):
                raise ValueError("IEND must be empty and last")
            seen_iend = True
        offset = end
    if not seen_ihdr or not seen_idat or not seen_iend:
        raise ValueError("PNG missing IHDR, IDAT, or IEND")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "artwork.png"), "rb") as fh:
        data = fh.read()
    validate(data)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
