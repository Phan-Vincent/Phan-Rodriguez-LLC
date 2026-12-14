"""Merge Google Maps search results into the California no-website list.

Usage: python3 tools/leads/ca/add_leads.py "San Bernardino" leads/california/raw/<file>.txt [more files...]
       python3 tools/leads/ca/add_leads.py --export

Each raw line is what tools/leads/ca/maps_extract.js returns: name|rating|reviews|category|address|phone|place_id.
Rows are de-duplicated by place id, by phone, and against the West IE sheet. The list lives in
leads/california/leads.json; this script also rewrites leads/california/California_No_Website_Leads.csv/.xlsx.
"""
import csv
import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
CA = ROOT / "leads" / "california"
DB = CA / "leads.json"

FAMILIES = [  # (family, words in the Google category or name)
    ("body", ["body", "collision", "paint and body", "bumper"]),
    ("tire", ["tire", "wheel"]),
    ("auto", ["auto", "mechanic", "car repair", "transmission", "smog", "brake", "muffler", "oil change", "car service"]),
    ("tree", ["tree"]),
    ("land", ["landscap", "gardener", "lawn", "garden", "sprinkler", "irrigation"]),
    ("plumb", ["plumb", "drain", "water heater"]),
    ("electric", ["electric"]),
    ("roof", ["roof"]),
    ("paint", ["painter", "painting"]),
    ("clean", ["clean", "janitor", "maid"]),
    ("handy", ["handyman", "contractor", "remodel", "repair service", "home improvement"]),
    ("barber", ["barber"]),
    ("nails", ["nail"]),
    ("hair", ["hair", "beauty", "salon", "braid", "lash", "brow"]),
    ("food", ["restaurant", "taco", "taqueria", "bakery", "panader", "cafe", "coffee", "food", "pupuser", "birria", "burger", "donut", "mariscos", "pizza"]),
]


def family(category, name, fallback):
    text = f"{category} {name}".lower()
    for fam, words in FAMILIES:
        if any(w in category.lower() for w in words):
            return fam
    for fam, words in FAMILIES:
        if any(w in text for w in words):
            return fam
    return fallback


def priority(rating, reviews):
    if rating and rating >= 4.3 and reviews >= 20:
        return "High"
    if rating and rating >= 4.0 and reviews >= 5:
        return "Medium"
    return "Low"


def load():
    return json.loads(DB.read_text()) if DB.exists() else {"leads": []}


def save(db):
    db["leads"].sort(key=lambda l: l["id"])
    DB.write_text(json.dumps(db, indent=1, ensure_ascii=False) + "\n")
    export(db)


def export(db):
    cols = ["ID", "Priority", "Business", "Category", "City", "Address", "Phone", "Rating", "Reviews", "Google Maps",
            "Status", "Site", "Research notes", "Added"]
    rows = []
    for l in db["leads"]:
        site = l.get("site") or {}
        rows.append([l["id"], l["priority"], l["name"], l["category"], l["city"], l["address"], l["phone"], l["rating"] or "",
                     l["reviews"], l["maps"], l.get("status", "new"), f"mockups/{site['folder']}/index.html" if site else "",
                     l.get("note", ""), l["added"]])
    with open(CA / "California_No_Website_Leads.csv", "w", newline="") as f:
        csv.writer(f).writerows([cols] + rows)
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        return
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"
    ws.append(cols)
    for r in rows:
        ws.append(r)
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.freeze_panes = "C2"
    for col, w in zip("ABCDEFGHIJKLMN", [6, 9, 38, 22, 16, 30, 15, 7, 8, 18, 10, 44, 60, 11]):
        ws.column_dimensions[col].width = w
    for i, l in enumerate(db["leads"], start=2):
        ws.cell(i, 10).hyperlink = l["maps"]
        ws.cell(i, 10).value = "Open listing"
        if l.get("site"):
            ws.cell(i, 12).hyperlink = f"https://phan-vincent.github.io/Phan-Rodriguez-LLC/mockups/{l['site']['folder']}/"
    wb.save(CA / "California_No_Website_Leads.xlsx")


def west_ie_phones():
    p = ROOT / "leads" / "leads.json"
    if not p.exists():
        return set()
    return {re.sub(r"\D", "", l["phone"] or "")[-10:] for l in json.loads(p.read_text())["leads"] if l.get("phone")}


def main():
    if sys.argv[1] == "--export":  # rewrite the CSV/XLSX after editing leads.json by hand
        return export(load())
    city = sys.argv[1]
    db = load()
    seen_pid = {l["place_id"] for l in db["leads"] if l["place_id"]}
    seen_phone = {re.sub(r"\D", "", l["phone"])[-10:] for l in db["leads"] if l["phone"]} | west_ie_phones()
    next_id = max([l["id"] for l in db["leads"]] or [0]) + 1
    today = datetime.date.today().isoformat()
    added = 0
    for path in sys.argv[2:]:
        fallback = family(pathlib.Path(path).stem.split("_")[-1].replace("-", " "), "", "handy")
        for line in pathlib.Path(path).read_text().splitlines():
            parts = line.split("|")
            if len(parts) != 7:
                continue
            name, rating, reviews, category, address, phone, pid = [p.strip() for p in parts]
            digits = re.sub(r"\D", "", phone)[-10:]
            if (pid and pid in seen_pid) or (digits and digits in seen_phone):
                continue
            rating = float(rating) if rating else None
            reviews = int(reviews or 0)
            maps = (f"https://www.google.com/maps/place/?q=place_id:{pid}" if pid else
                    "https://www.google.com/maps/search/" + re.sub(r"\s+", "+", f"{name} {address} {city} CA"))
            db["leads"].append(dict(id=next_id, name=name, category=category, family=family(category, name, fallback), city=city,
                                    address=address, phone=phone, rating=rating, reviews=reviews, place_id=pid, maps=maps,
                                    priority=priority(rating, reviews), status="new", added=today))
            next_id += 1
            added += 1
            seen_pid.add(pid)
            if digits:
                seen_phone.add(digits)
    save(db)
    n = len(db["leads"])
    print(f"added {added}; list now {n} leads ({sum(l['priority'] == 'High' for l in db['leads'])} High, "
          f"{sum(bool(l.get('site')) for l in db['leads'])} with a site)")


if __name__ == "__main__":
    main()
