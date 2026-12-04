"""Round-trip selected plain-text cells via UTF-8 TXT. Never overwrite an input."""
import argparse
import hashlib
import json
import os
import posixpath
import re
import tempfile
from pathlib import Path
from zipfile import ZipFile

from lxml import etree as ET
from openpyxl import load_workbook
from openpyxl.utils.cell import range_boundaries


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def workbook(path):
    require(path.suffix.lower() == ".xlsx", "Expected a plain .xlsx workbook")
    with ZipFile(path) as archive:
        require(not any("_xmlsignatures/" in n.lower() for n in archive.namelist()), "Signed workbook")
    return load_workbook(path, rich_text=True, data_only=False)


def extract(src, folder, areas):
    fingerprint = digest(src)
    wb = workbook(src)
    selected, skipped = {}, {}
    for area in areas:
        title, rect = area.rsplit("!", 1)
        sheet = wb[title]
        require(not sheet.protection.sheet, "Protected sheet: " + title)
        bounds = range_boundaries(rect)
        require(None not in bounds, "Use bounded ranges, e.g. B2:B50")
        x1, y1, x2, y2 = bounds
        for row in sheet.iter_rows(min_row=y1, max_row=min(y2, sheet.max_row),
                                   min_col=x1, max_col=min(x2, sheet.max_column)):
            for cell in row:
                if cell.value is None:
                    continue
                if cell.data_type != "s" or type(cell.value) is not str:
                    skipped.setdefault(title, set()).add(cell.coordinate)
                    continue
                selected[title, cell.coordinate] = cell.value
    total = sum(map(len, selected.values()))
    require(0 < total <= 50000, f"Selected text: {total} Unicode code points")
    require(fingerprint == digest(src), "Source changed during extraction")
    folder.mkdir(exist_ok=False)
    for sub in ("original", "reviewed"):
        (folder / sub).mkdir()
    entries = []
    for i, ((sheet, address), value) in enumerate(selected.items(), 1):
        data = value.encode("utf-8")
        for sub in ("original", "reviewed"):
            (folder / sub / f"{i:05}.txt").write_bytes(data)
        entries.append([sheet, address])
    manifest = dict(source_sha256=fingerprint, cells=entries, codepoints=total,
                    skipped={k: sorted(v) for k, v in skipped.items()})
    (folder / "map.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(entries)} cells, {total} code points; skipped cells listed in map.json")


def apply(src, folder, output):
    manifest = json.loads((folder / "map.json").read_text(encoding="utf-8"))
    require(digest(src) == manifest["source_sha256"], "Source workbook changed")
    require(output.suffix.lower() == ".xlsx" and not output.exists(), "Choose a new .xlsx filename")
    wb = workbook(src)
    changes = {}
    for i, (sheet, address) in enumerate(manifest["cells"], 1):
        require(re.fullmatch(r"[A-Z]{1,3}[1-9][0-9]*", address), "Invalid address")
        old = (folder / "original" / f"{i:05}.txt").read_bytes().decode("utf-8")
        new = (folder / "reviewed" / f"{i:05}.txt").read_bytes().decode("utf-8")
        cell = wb[sheet][address]
        require(not wb[sheet].protection.sheet and cell.data_type == "s" and cell.value == old,
                "Source cell mismatch: " + sheet + "!" + address)
        if old != new:
            require(new and len(new.encode("utf-16-le")) // 2 <= 32767, "Empty or oversized cell: " + address)
            changes.setdefault(sheet, {})[address] = new
    # Patch the original package so unsupported Excel objects are not reserialized.
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".xlsx", delete=False) as tmp:
        staging = Path(tmp.name)
    try:
        with ZipFile(src) as inp, ZipFile(staging, "w") as out:
            xml = lambda b: ET.fromstring(b, ET.XMLParser(resolve_entities=False, no_network=True))
            book = xml(inp.read("xl/workbook.xml"))
            rels = {r.get("Id"): r.get("Target") for r in xml(inp.read("xl/_rels/workbook.xml.rels"))}
            paths = {}
            for s in book.findall(".//{*}sheet"):
                title = s.get("name")
                if title in changes:
                    target = rels[s.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")]
                    paths[posixpath.normpath(posixpath.join("xl", target)).lstrip("/")] = changes[title]
            for item in inp.infolist():
                data = inp.read(item)
                if item.filename in paths:
                    root = xml(data)
                    ns = "{" + ET.QName(root).namespace + "}"
                    wanted = paths[item.filename]
                    found = set()
                    for c in root.iter(ns + "c"):
                        addr = c.get("r")
                        if addr not in wanted:
                            continue
                        require(c.get("t") in ("s", "inlineStr") and c.find(ns+"f") is None,
                                "Expected literal text at " + addr)
                        for child in list(c):
                            if child.tag in (ns+"is", ns+"v"):
                                c.remove(child)
                        c.set("t", "inlineStr")
                        inline = ET.Element(ns + "is")
                        c.insert(0, inline)
                        text = ET.SubElement(inline, ns + "t")
                        text.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                        text.text = wanted[addr]
                        found.add(addr)
                    require(found == set(wanted), "Unresolved target cells")
                    data = ET.tostring(root, encoding="UTF-8")
                out.writestr(item, data)
        check = workbook(staging)
        require(check.sheetnames == wb.sheetnames, "Sheet order changed")
        for sheet, edits in changes.items():
            for addr, new in edits.items():
                require(check[sheet][addr].value == new and check[sheet][addr].data_type == "s",
                        "Failed read-back: " + sheet + "!" + addr)
        require(digest(src) == manifest["source_sha256"], "Source changed before delivery")
        if os.name == "nt":
            staging.rename(output)  # Windows refuses to replace an existing destination.
        else:
            os.link(staging, output)
    finally:
        staging.unlink(missing_ok=True)
    print(f"{sum(map(len, changes.values()))} changed cells verified")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="mode", required=True)
    for mode in ("extract", "apply"):
        cmd = sub.add_parser(mode)
        cmd.add_argument("source", type=Path)
        cmd.add_argument("folder", type=Path)
        if mode == "extract":
            cmd.add_argument("--area", action="append", required=True)
        else:
            cmd.add_argument("output", type=Path)
    args = cli.parse_args()
    if args.mode == "extract":
        extract(args.source, args.folder, args.area)
    else:
        apply(args.source, args.folder, args.output)
