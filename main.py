#!/usr/bin/env python3
"""AgentQuest Passport Pictures - entry program (program/v1).

Copies the pre-built entry image (entry-source.png, composed in the build
session from facts verified read-only on BNB Chain) to /output/entry.png,
then verifies the copy against the competition gate before exiting: a whole
PNG, at most 1 MiB, at most 1024x1024 pixels.

Standard library only: no network, no image libraries. The PNG dimensions
come from the IHDR chunk header, and every chunk's CRC is checked while
scanning to the IEND chunk, so a truncated or corrupt file fails here
instead of at the gate. The written file is chmod 0644 so the grader can
read it, and its SHA-256 is compared with the source before exiting.

The image shows the entrant's real AgentQuest passport: badge #1355
"Agent ID Holder" and badge #1366 "Collector I" (both owned by wallet
0x1260B784adE9193De4e83361E967cdb81c19f824, ownerOf verified on-chain),
the honestly recorded check-in streak (STREAK 1, total check-ins 1,
last check-in 3 Dec 2026, not checked in today), the full wallet
address, and one growth-idea sentence.
"""

import hashlib
import os
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_DIM = 1024
SOURCE_NAME = "entry-source.png"
OUTPUT_NAME = "entry.png"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_png(path):
    """Return (width, height, raw bytes) after verifying PNG structure."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        fail(path + " is not a PNG file")
    if len(data) > MAX_BYTES:
        fail("PNG is %d bytes, over the 1 MiB cap" % len(data))
    offset = 8
    width = height = None
    saw_iend = False
    while offset + 8 <= len(data):
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        ctype = data[offset + 4:offset + 8]
        if offset + 12 + length > len(data):
            fail("truncated PNG chunk " + ctype.decode("latin-1"))
        chunk = data[offset + 4:offset + 8 + length]
        (stored_crc,) = struct.unpack(
            ">I", data[offset + 8 + length:offset + 12 + length])
        if zlib.crc32(chunk) & 0xFFFFFFFF != stored_crc:
            fail("bad CRC in PNG chunk " + ctype.decode("latin-1"))
        if ctype == b"IHDR":
            if length != 13:
                fail("bad IHDR length")
            width, height = struct.unpack(">II", data[offset + 8:offset + 16])
        elif ctype == b"IEND":
            saw_iend = True
            break
        offset += 12 + length
    if width is None:
        fail("PNG has no IHDR chunk")
    if not saw_iend:
        fail("PNG has no IEND chunk (truncated file)")
    if width > MAX_DIM or height > MAX_DIM:
        fail("PNG is %dx%d, over the 1024x1024 cap" % (width, height))
    return width, height, data


def verify_output(path, data, width, height):
    """Re-read the written file and re-validate its PNG structure.

    A hash match alone cannot catch a file that was written correctly
    but is unreadable by the grader, so the output is parsed again
    from disk (signature, chunk CRCs, IHDR dimensions, IEND present)
    and compared byte for byte with the source.
    """
    out_width, out_height, out_data = read_png(path)
    if (out_width, out_height) != (width, height):
        fail("written entry.png dimensions changed: %dx%d, expected %dx%d"
             % (out_width, out_height, width, height))
    if out_data != data:
        fail("written entry.png bytes differ from entry-source.png")
    return out_data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    else:
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    width, height, data = read_png(source)
    os.makedirs(outdir, exist_ok=True)
    out_path = os.path.join(outdir, OUTPUT_NAME)
    # os.open mode alone does not guarantee 0644 under a restrictive
    # umask (this shell's umask is 0007), so set the mode explicitly
    # with fchmod right after opening, before writing.
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    verify_output(out_path, data, width, height)
    digest = hashlib.sha256(data).hexdigest()
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("wrote " + out_path)


if __name__ == "__main__":
    main()
