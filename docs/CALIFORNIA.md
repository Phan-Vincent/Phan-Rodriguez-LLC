# California no-website list — how each run works

Andrew's standing request (Dec 14, 2026): keep finding local California businesses with no website, research each one and
build it a concept site, and push everything to `main`. Runs happen every two hours. Each run should take one queue city a
bit further and build **8–12 researched sites**. Work top-down; don't skip ahead to far-away cities.

Andrew's hands can't do click-heavy work, so do everything yourself and keep anything he must do to one or two steps.

## The pieces

| What | Where |
|---|---|
| The list (source of truth) | `leads/california/leads.json` |
| Spreadsheet copies for people | `leads/california/California_No_Website_Leads.xlsx` and `.csv` (rewritten by the tools) |
| Search queue | `leads/california/queue.md` (city × 15 searches, tick `[x]` when done) |
| Raw search results | `leads/california/raw/<date>_<city>_<search>.txt` |
| Merge raw results into the list | `python3 tools/leads/ca/add_leads.py "<City>" <raw files...>` |
| Re-export xlsx/csv after editing leads.json | `python3 tools/leads/ca/add_leads.py --export` |
| Render + build every researched site | `python3 tools/leads/ca/build_ca.py` (writes `tools/auto-shop-generator/sites_ca.py`, runs `build_flagship.py`) |
| Browser snippets | `tools/leads/ca/maps_extract.js` (search results), `tools/leads/ca/listing_research.js` (one listing) |
| QA | `python3 tools/qa/bugscan.py <pages>` → `/tmp/bugs.json`; `python3 tools/qa/shot.py site1,site2` → `/tmp/shot-*.png` |

## Steps for one run

1. **Set up.** Clone or pull `Phan-Vincent/Phan-Rodriguez-LLC` and work on `main`. Read the latest dated notes at the bottom of `DESIGN.md`.
2. **Find leads, in the built-in browser.** Take the next unticked lines in `queue.md` (3–5 searches is plenty for a run). For each search:
   - Navigate to `https://www.google.com/maps/search/<search words joined by +>+in+<City>,+CA`.
   - Run `javascript_tool` with `await ` + the whole `maps_extract.js` expression. It returns one line per result that has
     **no Website button**: `name|rating|reviews|category|address|phone|place_id`.
   - When the browser pane is hidden, the results list stops loading after 10–22 cards however the script scrolls it. Real
     wheel scrolls load more: `computer` `scroll` at (180, 400), down, 10 ticks, then `wait` 2 s, about 8 times per
     `browser_batch` (a batch stops at 50 s), then run the extractor. Three batches reach 40–65 cards.
   - Write those lines to `leads/california/raw/<YYYY-MM-DD>_<city-slug>_<search-slug>.txt`, run `add_leads.py "<City>" <file>`,
     and tick the queue line.
   - `add_leads.py` removes duplicates by place id, by phone, and against the West IE sheet. It also sets priority:
     High = 4.3+ and 20+ reviews, Medium = 4.0+ and 5+ reviews, Low = everything else.
3. **Research each business you build** (High first, then Medium; only ones with a phone):
   - On any google.com page, store the snippet once: `localStorage.__lr = <listing_research.js expression as a string>`.
     After that, for each lead, `navigate` to its `maps` URL and run `await eval(localStorage.__lr)`. That reads the
     category, address, phone, website, closed status, hours, review-topic chips and the first reviews.
   - The search card can miss a website. Barbers and salons often show "Book online" instead, and 3 of the first 5
     barbers checked had real sites, so the listing check is the one that counts. A booking or link page (Squire,
     Booksy, Vagaro, Linktree, Instagram) is not a website: build the site, and say which page they use in the lead's `note`.
   - The phone is often missing from the search card (barbers, salons); take it from the listing and set the lead's `phone`.
   - **Skip** a lead that shows a website, is closed, or has no phone. Write the reason in its `note`, set `status` to `"skipped"`,
     and run `--export`.
   - Per listing: `navigate`, `computer` `wait` 3 s, a tiny `computer` `screenshot` (scale 0.1), then the snippet. Without the
     screenshot a hidden pane never draws the listing and the snippet returns empty fields. Two or three listings fit in one
     `browser_batch` (a batch stops at 50 s). The same goes for Pexels searches.
   - Listings no longer have an `<h1>`; `listing_research.js` now waits for the Overview tab and reads the name from it.
   - Review text often loads after the review cards. If `reviews` comes back empty, take another tiny screenshot and run the snippet again; it now waits for the text and expands "More".
   - Dec 18 (CA-10): when the review cards still don't appear, one real wheel scroll on the panel loads them: `computer` `scroll` at (180, 500), down, 5 ticks, `wait` 2 s, a tiny screenshot, then read the `.jftiEf` cards again. theCut (book.thecut.co) and Clover ordering pages count as booking/link pages, not websites.
   - A service-area listing (no street) has no real pin; its map position is just the search view. Don't use it to place the business. Reviewers' own place names are the better clue.
4. **Photos that match the business.** Use real stock photos from Pexels, chosen for what this business actually does: its
   top review topics and its specialty (exhaust, A/C, transmissions, smog, brakes, tires, hedges, pipes, fades, nails, pan dulce…).
   - Store `tools/leads/ca/pexels_extract.js` on pexels.com once as `localStorage.__px`. It scrolls the results and returns
     `id|L or P|alt` for each photo. Then `navigate` to `https://www.pexels.com/search/<terms>/` and run `await eval(localStorage.__px)`.
   - Drop ids already used. Build the used list with
     `{ grep -rhoE "pexels-photo-[0-9]+|photos/[0-9]+" mockups | grep -oE "[0-9]+$"; grep -hoE "\b[0-9]{3,9}\b" tools/auto-shop-generator/*.py; } | sort -u`.
     `build_flagship.py` refuses to build if a photo is reused anywhere.
   - **Don't use the business's own photos** from Google or Yelp. Those belong to the owner or to customers; the footer says "Photos are stock images".
5. **Write the site spec** into the lead's `site` field in `leads.json`. The fields are listed in the `build_ca.py` docstring;
   the Dec 14 batch is the model. Rules:
   - Every fact comes from the listing: hours, services from review topics or the category, named staff only if reviewers name them.
   - A quote must be a real reviewer's words, under 15 words, with the first name only. A scrolling row needs 4+ quotes; with fewer, write
     `rev_text` from the topic chips ("'Fair pricing' comes up in 29 Google reviews").
   - The `h1` is two short lines (line 1 ≤ 20 characters, line 2 ≤ 24) that are specific to this business, not a template.
   - Use `area: "Comes to you"` (no street) for handyman, landscaping, cleaning and mobile businesses whose listed address is a home.
   - For a non-local area code, an odd category, or a shared address, put the flag in the DESIGN.md note. Never "fix" the facts.
   - Set `status` to `"built"`, and give the site the next unused `look` number (one more than the highest in `leads.json`).
     `build_ca.py` picks the palette and layout from `look`, so a new lead never changes the look of an older page.
6. **Build and check.**
   - Run `add_leads.py --export`, then `build_ca.py`, then `tools/qa/bugscan.py mockups/<new>/index.html ...`. Fix anything it reports.
   - Look at one or two screenshots from `tools/qa/shot.py`.
   - Run `python3 tools/leads/add_to_portfolio.py <folders...>`, then `python3 tools/leads/sync.py`.
7. **Record and push.**
   - Add a dated note to `DESIGN.md`: the city and searches covered, the sites built, flags, and skips with reasons.
   - Commit with the attribution lines from the session's instructions, then `git pull --rebase origin main` and `git push origin HEAD:main`.
   - If time allows, open one new page on `https://phan-vincent.github.io/Phan-Rodriguez-LLC/mockups/<folder>/` and confirm it loads.

## Search list (per city)
auto repair, auto body shop, tire shop, landscaping, handyman, plumber, electrician, roofing contractor, house painter,
house cleaning, taqueria, bakery, barber shop, nail salon, hair salon.

## Families and wording
`add_leads.py` sets each lead's `family` (auto, body, tire, land, tree, handy, plumb, electric, roof, paint, clean, food,
barber, nails, hair). Food and beauty pages use the same generator. Keep the copy plain and concrete, e.g. "Call to ask what's
on today" or "Ask whether they take walk-ins". Don't claim online booking, delivery or prices unless the listing shows them.
