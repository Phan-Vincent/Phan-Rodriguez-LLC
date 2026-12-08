"""Add newly built sites to the portfolio page (index.html) and the README table.

Usage: python3 tools/leads/add_to_portfolio.py folder [folder ...]
Reads the name, trade and city from the site's entry in tools/auto-shop-generator (SITES). Skips folders already listed.
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "auto-shop-generator"))
import build_flagship as F  # noqa: E402


def main():
    index = (ROOT / "index.html").read_text()
    readme = (ROOT / "README.md").read_text()
    cards, rows = "", ""
    for folder in sys.argv[1:]:
        s = F.SITES[folder]
        city = s["footer"].split(" · ")[-1].replace(", CA", "")
        trade = s["kicker"].split(" · ")[0]
        if f'href="mockups/{folder}/"' not in index:
            cards += f'  <a class="card" href="mockups/{folder}/"><strong>{html.escape(s["short"], quote=False)}</strong><span>{html.escape(trade, quote=False)} · {html.escape(city, quote=False)}</span></a>\n'
        if f"`{folder}/`" not in readme:
            rows += f"| `{folder}/` | {s['short']} | {city} |\n"
    anchor = "  <small>These are concept mockups"
    index = index.replace(anchor, cards + anchor, 1)
    # README: append after the last row of the first table that lists mockup folders
    lines = readme.split("\n")
    last = max(i for i, l in enumerate(lines) if l.startswith("| `") and l.split("`")[1].endswith("/"))
    lines[last + 1:last + 1] = [r for r in rows.split("\n") if r]
    (ROOT / "index.html").write_text(index)
    (ROOT / "README.md").write_text("\n".join(lines))
    print(cards.count("<a "), "cards,", rows.count("\n"), "rows")


if __name__ == "__main__":
    main()
