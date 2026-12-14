"""Add a dated "Not built" note to sheet rows that were checked but did not get a site.

Usage: python3 tools/leads/note_rows.py 2026-12-14 "212,213:No phone on the Google listing." "103:Has its own website."

Sets column P to "Not built <Mon D>: <reason>" (keeping any older note after it) and column Q to the date. Leaves L and M
alone. Edits the sheet XML the same way mark_built.py does, so tools/leads/sync.py can still read it.
"""
import datetime
import pathlib
import shutil
import sys
import tempfile
import zipfile
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from mark_built import BOOK, SHEET, cell_text, set_cell, shared_strings  # noqa: E402
import re  # noqa: E402


def main():
    day = datetime.date.fromisoformat(sys.argv[1])
    with zipfile.ZipFile(BOOK) as z:
        names = z.namelist()
        files = {n: z.read(n) for n in names}
        shared = shared_strings(z)
    xml = files[SHEET].decode()
    for arg in sys.argv[2:]:
        rows, reason = arg.split(":", 1)
        for row in rows.split(","):
            m = re.search(rf'<row r="{row}"[ >].*?</row>', xml, re.S)
            r = m.group(0)
            old = cell_text(r, f"P{row}", shared)
            old = re.sub(r"^Not built [A-Z][a-z]{2} \d+: [^.]*\.\s*", "", old)
            note = f"Not built {day.strftime('%b')} {day.day}: {escape(reason.strip())} {old}".strip()
            r2 = set_cell(r, f"P{row}", note)
            r2 = set_cell(r2, f"Q{row}", f"{day.isoformat()}T00:00:00.000Z", "d")
            xml = xml.replace(r, r2)
            print(row, "->", note[:90])
    files[SHEET] = xml.encode()
    tmp = pathlib.Path(tempfile.mkstemp(suffix=".xlsx")[1])
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for n in names:
            out.writestr(n, files[n])
    shutil.move(tmp, BOOK)


if __name__ == "__main__":
    main()
