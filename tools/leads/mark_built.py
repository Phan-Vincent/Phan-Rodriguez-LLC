"""Mark sheet rows as having a site in the workbook copy of the lead sheet.

Usage: python3 tools/leads/mark_built.py 2026-12-07 34:2man-moving-services 48:quinonez-mobile-svc ...

Sets column L to Yes, column M to the page path, prefixes column P with a dated "Site built" note and sets column Q to
the date. Edits the sheet XML in place (the same cell types the workbook already uses) so tools/leads/sync.py can read
it; openpyxl rewrites the strings in a form sync.py does not read. Run tools/leads/sync.py afterwards.
"""
import datetime
import pathlib
import re
import shutil
import sys
import tempfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
BOOK = ROOT / "leads" / "West_IE_No_Website_Leads.xlsx"
SHEET = "xl/worksheets/sheet1.xml"


def shared_strings(z):
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    xml = z.read("xl/sharedStrings.xml").decode()
    return [re.sub(r"<[^>]+>", "", m) for m in re.findall(r"<si>(.*?)</si>", xml, re.S)]


def cell_text(row_xml, ref, shared):
    m = re.search(rf'<c r="{ref}"[^>]*?(?:/>|>(.*?)</c>)', row_xml, re.S)
    if not m or not m.group(1):
        return ""
    v = re.search(r"<v>(.*?)</v>", m.group(1), re.S)
    if not v:
        return ""
    if 't="s"' in m.group(0)[:80]:
        return shared[int(v.group(1))]
    return v.group(1)


def set_cell(row_xml, ref, value, kind="str"):
    new = f'<c r="{ref}" s="{21 if kind == "d" else 20}" t="{kind}"><v>{value}</v></c>'
    pat = re.compile(rf'<c r="{ref}"[^>]*?(?:/>|>.*?</c>)', re.S)
    if pat.search(row_xml):
        return pat.sub(lambda _: new, row_xml, count=1)
    raise SystemExit(f"cell {ref} not found")


def main():
    day = datetime.date.fromisoformat(sys.argv[1])
    with zipfile.ZipFile(BOOK) as z:
        names = z.namelist()
        files = {n: z.read(n) for n in names}
        shared = shared_strings(z)
    xml = files[SHEET].decode()
    for pair in sys.argv[2:]:
        row, folder = pair.split(":", 1)
        if not (ROOT / "mockups" / folder / "index.html").exists():
            raise SystemExit(f"mockups/{folder}/index.html does not exist")
        m = re.search(rf'<row r="{row}"[ >].*?</row>', xml, re.S)
        r = m.group(0)
        note = cell_text(r, f"P{row}", shared)
        stamp = f"Site built {day.strftime('%b')} {day.day} by Andrew's session."
        if not note.startswith("Site built"):
            note = (stamp + " " + note).strip()
        r2 = set_cell(r, f"L{row}", "Yes")
        r2 = set_cell(r2, f"M{row}", f"mockups/{folder}/index.html")
        r2 = set_cell(r2, f"P{row}", note)  # cell text is read raw, so it is already XML-escaped
        r2 = set_cell(r2, f"Q{row}", f"{day.isoformat()}T00:00:00.000Z", "d")
        xml = xml.replace(r, r2)
        print(row, "->", folder)
    files[SHEET] = xml.encode()
    tmp = pathlib.Path(tempfile.mkstemp(suffix=".xlsx")[1])
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for n in names:
            out.writestr(n, files[n])
    shutil.move(tmp, BOOK)


if __name__ == "__main__":
    main()
