#!/usr/bin/env python3
"""Emit Resources.resx for Managed Expectations.

The validator never stores the flag. It stores

    TARGET[i] = flag[i] ^ SEED[i % len(SEED)] ^ ((i * 7) & 0xFF)

and two strings inside a managed .resources stream:

    SeedMaterial  base64(SEED)
    LicenseTable  base64(reversed(TARGET))

The reversal is cosmetic: it exists so that piping the exe through
`strings` and base64-decoding whatever looks decodable yields noise.
"""
import base64
import sys

SEED = b"M4n4g3dC0d3"

RESX = """<?xml version="1.0" encoding="utf-8"?>
<root>
  <xsd:schema id="root" xmlns="" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:msdata="urn:schemas-microsoft-com:xml-msdata">
    <xsd:import namespace="http://www.w3.org/XML/1998/namespace" />
    <xsd:element name="root" msdata:IsDataSet="true">
      <xsd:complexType>
        <xsd:choice maxOccurs="unbounded">
          <xsd:element name="data">
            <xsd:complexType>
              <xsd:sequence>
                <xsd:element name="value" type="xsd:string" minOccurs="0" msdata:Ordinal="1" />
                <xsd:element name="comment" type="xsd:string" minOccurs="0" msdata:Ordinal="2" />
              </xsd:sequence>
              <xsd:attribute name="name" type="xsd:string" use="required" msdata:Ordinal="1" />
              <xsd:attribute name="type" type="xsd:string" msdata:Ordinal="3" />
              <xsd:attribute name="mimetype" type="xsd:string" msdata:Ordinal="4" />
              <xsd:attribute ref="xml:space" />
            </xsd:complexType>
          </xsd:element>
          <xsd:element name="resheader">
            <xsd:complexType>
              <xsd:sequence>
                <xsd:element name="value" type="xsd:string" minOccurs="0" msdata:Ordinal="1" />
              </xsd:sequence>
              <xsd:attribute name="name" type="xsd:string" use="required" />
            </xsd:complexType>
          </xsd:element>
        </xsd:choice>
      </xsd:complexType>
    </xsd:element>
  </xsd:schema>
  <resheader name="resmimetype">
    <value>text/microsoft-resx</value>
  </resheader>
  <resheader name="version">
    <value>2.0</value>
  </resheader>
  <resheader name="reader">
    <value>System.Resources.ResXResourceReader, System.Windows.Forms, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089</value>
  </resheader>
  <resheader name="writer">
    <value>System.Resources.ResXResourceWriter, System.Windows.Forms, Version=4.0.0.0, Culture=neutral, PublicKeyToken=b77a5c561934e089</value>
  </resheader>
  <data name="SeedMaterial" xml:space="preserve">
    <value>{seed}</value>
  </data>
  <data name="LicenseTable" xml:space="preserve">
    <value>{table}</value>
  </data>
</root>
"""


def transform(flag: bytes) -> bytes:
    return bytes(
        (flag[i] ^ SEED[i % len(SEED)] ^ ((i * 7) & 0xFF)) & 0xFF
        for i in range(len(flag))
    )


def main() -> int:
    args = sys.argv[1:]
    verify = False
    if args and args[0] == "--verify":
        verify = True
        args = args[1:]
    if len(args) != 2:
        print("usage: genres.py [--verify] <flag.txt> <Resources.resx>", file=sys.stderr)
        return 2

    flag_path, resx_path = args
    with open(flag_path, "rb") as fh:
        flag = fh.read().strip()

    seed_b64 = base64.b64encode(SEED).decode()
    table_b64 = base64.b64encode(transform(flag)[::-1]).decode()

    if verify:
        with open(resx_path, "r", encoding="utf-8") as fh:
            resx = fh.read()
        assert seed_b64 in resx, "SeedMaterial missing from resx"
        assert table_b64 in resx, "LicenseTable does not match flag.txt"
        # Round-trip: invert the transform the way the solver will.
        target = base64.b64decode(table_b64)[::-1]
        back = bytes(
            target[i] ^ SEED[i % len(SEED)] ^ ((i * 7) & 0xFF) for i in range(len(target))
        )
        assert back == flag, "inversion does not reproduce the flag"
        print("[+] resx matches flag.txt and inverts cleanly")
        return 0

    with open(resx_path, "w", encoding="utf-8") as fh:
        fh.write(RESX.format(seed=seed_b64, table=table_b64))
    print("[+] wrote {} ({} target bytes)".format(resx_path, len(flag)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
