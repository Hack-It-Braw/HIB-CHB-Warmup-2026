#!/usr/bin/env python3
"""Managed Expectations - solver.

Starts from dist/ManagedExpectations.exe alone.

  1. Parse the PE/CLI metadata and pull out the embedded managed resource
     stream `ManagedExpectations.Resources.resources` (the Resources node
     in dnSpy / ILSpy).
  2. Read the two string entries out of it:
        SeedMaterial  base64(seed)
        LicenseTable  base64(reversed(TARGET))
  3. The validator computes
        enc[i] = input[i] ^ seed[i % len(seed)] ^ ((i * 7) & 0xFF)
     and compares against TARGET, so the same expression run over TARGET
     gives the input back.

Only dependency is `dnfile` (pip install dnfile); if it is unavailable the
resource stream is located by scanning for its 0xBEEFCACE magic instead, so
the script still runs standalone.

  usage: python3 solve.py [path/to/ManagedExpectations.exe]
"""
import base64
import os
import struct
import sys

RESOURCE_MAGIC = 0xBEEFCACE
RESOURCE_NAME = "ManagedExpectations.Resources.resources"


# --------------------------------------------------------------------------
# locating the embedded .resources stream
# --------------------------------------------------------------------------

def extract_resource_dnfile(path):
    import dnfile

    pe = dnfile.dnPE(path)
    for res in pe.net.resources:
        if res.name == RESOURCE_NAME:
            # dnfile's own .resources decoder is unreliable across versions,
            # so take the raw blob and decode it below.
            return bytes(pe.get_data(res.rva, res.size))
    raise LookupError("resource {!r} not present".format(RESOURCE_NAME))


def extract_resource_scan(path):
    """Fallback: .resources blobs are length-prefixed and start with a magic."""
    with open(path, "rb") as fh:
        blob = fh.read()
    magic = struct.pack("<I", RESOURCE_MAGIC)
    idx = blob.find(magic)
    if idx < 4:
        raise LookupError("no .resources magic found")
    size = struct.unpack_from("<I", blob, idx - 4)[0]
    return blob[idx:idx + size]


# --------------------------------------------------------------------------
# minimal reader for the System.Resources v2 binary format
# --------------------------------------------------------------------------

def read_7bit_int(buf, pos):
    value = 0
    shift = 0
    while True:
        byte = buf[pos]
        pos += 1
        value |= (byte & 0x7F) << shift
        if not byte & 0x80:
            return value, pos
        shift += 7


def read_prefixed_utf8(buf, pos):
    length, pos = read_7bit_int(buf, pos)
    return buf[pos:pos + length].decode("utf-8"), pos + length


def parse_resources(buf):
    """Return {name: str} for the String-typed entries of a .resources blob."""
    magic, header_version = struct.unpack_from("<II", buf, 0)
    if magic != RESOURCE_MAGIC:
        raise ValueError("not a .resources stream")
    pos = 8
    skip = struct.unpack_from("<i", buf, pos)[0]
    pos += 4 + skip                       # reader / resource-set type names
    if header_version > 1:
        pass                              # already skipped wholesale above

    version, num_resources, num_types = struct.unpack_from("<iii", buf, pos)
    pos += 12
    for _ in range(num_types):
        _, pos = read_prefixed_utf8(buf, pos)

    pos = (pos + 7) & ~7                  # 8-byte alignment for the hash table
    pos += 4 * num_resources              # name hashes
    name_positions = struct.unpack_from("<{}i".format(num_resources), buf, pos)
    pos += 4 * num_resources
    data_section = struct.unpack_from("<i", buf, pos)[0]
    pos += 4
    name_section = pos

    out = {}
    for name_pos in name_positions:
        p = name_section + name_pos
        length, p = read_7bit_int(buf, p)
        name = buf[p:p + length].decode("utf-16-le")
        p += length
        data_offset = struct.unpack_from("<i", buf, p)[0]

        d = data_section + data_offset
        type_code, d = read_7bit_int(buf, d)
        if type_code == 1:                # ResourceTypeCode.String
            out[name] = read_prefixed_utf8(buf, d)[0]
    return out


# --------------------------------------------------------------------------

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    default = os.path.join(here, os.pardir, "dist", "ManagedExpectations.exe")
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.normpath(default)

    try:
        blob = extract_resource_dnfile(path)
        how = "dnfile"
    except ImportError:
        blob = extract_resource_scan(path)
        how = "raw scan"
    print("[*] {}: pulled {} ({} bytes)".format(how, RESOURCE_NAME, len(blob)))

    entries = parse_resources(blob)
    seed = base64.b64decode(entries["SeedMaterial"])
    target = base64.b64decode(entries["LicenseTable"])[::-1]
    print("[*] seed   = {!r}".format(seed))
    print("[*] target = {} bytes".format(len(target)))

    flag = bytes(
        target[i] ^ seed[i % len(seed)] ^ ((i * 7) & 0xFF) for i in range(len(target))
    )
    print(flag.decode())


if __name__ == "__main__":
    main()
