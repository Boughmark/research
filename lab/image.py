"""Create a synthetic 64 by 64 RGB square using only the standard library."""
from pathlib import Path
from struct import pack
import sys
import zlib


def chunk(kind, data):
    return pack(">I", len(data)) + kind + data + pack(">I", zlib.crc32(kind + data))


folder = Path(sys.argv[1]) / "media"
folder.mkdir()
header = pack(">IIBBBBB", 64, 64, 8, 2, 0, 0, 0)
rows = (b"\0" + bytes([27, 95, 78]) * 64) * 64
(folder / "portrait.png").write_bytes(
    b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
    + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")
)
