# Design decisions — Tri Auto, A C Tires, Moreno's Auto Repair

Three concept sites for West Inland Empire shops with no website. Each is one standalone `index.html` (the repo's existing stack: no build step, no external fonts or scripts), so a shop owner can open it from a text message.

## Audience

Local drivers on a phone, usually with a problem right now: a flat, a warning light, a dealer quote that hurts. They want to know three things fast: can you fix my car, are you open, where are you. The second audience is the shop owner, who has to recognize their own shop in the first screen.

## Three directions considered

1. **Storefront as brand (chosen).** Build each identity from the shop's real signage and building: Tri Auto's italic wordmark and red/orange/yellow slashes, A C Tires' royal-blue wall and hand-painted red sign, Moreno's white wall, red trim and stack of banners. Poster-scale type, one physical object per site.
2. **Dark performance garage.** Black pages, neon accents, carbon textures. Looks impressive but would make all three shops look the same, and none of them look like that in person.
3. **Clean service-app.** White cards, rounded corners, icon grid, booking form. Easy to use, but reads as a franchise template and promises online booking the shops don't offer.

Direction 1 wins because the pitch is "this is *your* shop, online". An owner who sees their own sign in the first second is easier to sell than one looking at a template.

## Shared system

- **Layout:** 1180px max column, large asymmetric heroes, hard section breaks (no floating rounded cards).
- **Type:** poster display face from local fonts (Impact / Arial Black chain, no downloads), Arial body, monospace eyebrows.
- **Motion, used sparingly:** headline words rise in once; sections reveal on scroll; ratings count up; one marquee per site; one scroll-linked object per site. All of it is switched off under `prefers-reduced-motion`.
- **Function:** live "Open now / Closed" status and today's row highlighted, computed in Pacific time; tap-to-call phone; Google Maps directions link.
- **Accessibility:** skip link, visible focus rings, semantic headings and tables, decorative art hidden from screen readers.
- **Texture:** a light film grain and directional light on every page so flat color doesn't look flat.

## Per site

| | Tri Auto (Chino) | A C Tires (Ontario) | Moreno's Auto Repair (Ontario) |
| --- | --- | --- | --- |
| Catchphrase | "Bye-bye, dealership." | "Flat at 7 PM? We're still open." | "If it's on the banner, we fix it." |
| Other lines | "Three makes. Nothing else." | "Tires. That's it. That's the shop." / "Look for the blue building." | "Read the wall. That's the menu." |
| Palette | Stucco cream `#efe6d3`, ink `#141414`, slashes `#d7261e` `#f26b1d` `#f7b51c` | Royal blue `#1f3fae`, sign white `#fdfbf4`, sign red `#d62b1f`, badge yellow `#ffd23c` | Wall `#f4f1ea`, trim red `#c81f25`, banner yellow `#ffd21f`, banner blue `#1d4fb8` |
| Type voice | Heavy italic, like the sign | Condensed block capitals, like the painted sign | Block capitals on banner colors |
| Signature element | Three slashes dropping along a slanted photo of a mechanic's hands | A round, wheel-shaped photo of a tire being fitted, with the "Open til 8" badge | The shop's banners unfurling over a wide shop-floor photo |
| Logo | Redrawn from the shop's own sign | Redrawn from the shop's own sign | No logo found; wordmark set in the banner style |

## What we borrowed from other shop sites

From Zarla's review of auto repair websites and similar round-ups (Colorlib, Freshy):

- Name the specialty in the headline (Tri Auto: three makes only).
- Lead with work photography, not illustration.
- Put the rating next to the call button, where doubt shows up.
- Show a strip of makes serviced so drivers know "do you work on mine?".
- Keep phone and hours visible, since most repairs are still booked by phone.
- Bright blue for fast tire service; warm, darker tones for specialist repair.

## Photography

All photos are hotlinked from Unsplash's free library (Unsplash License: free for commercial use, no attribution required). None are Unsplash+ images. Each page's footer says they are stock photos. Photo page: `https://unsplash.com/photos/<id>` using the last part of each ID below.

| Site | Use | Unsplash photo ID |
| --- | --- | --- |
| Tri Auto | Hero (hands with wrench) | photo-1619642751034-765dfdf7c58e |
| Tri Auto | Oil change / engine bay / car on lift | photo-1487754180451-c456f719a1fc, photo-1686082307524-c89fb0bfadde, photo-1791419542289-693087bd1044 |
| A C Tires | Hero (fitting a tire) | photo-1645445522156-9ac06bc7a767 |
| A C Tires | Service tiles | photo-1763584357116-31a7d0bf389d, photo-1527266258038-6ae3e089a609, photo-1601739722627-f00a99138ea1, photo-1444947295498-07f60c19a4ff |
| A C Tires | Photo strip | photo-1786489623872-2ebdfe51297c, photo-1578844251758-2f71da64c96f, photo-1675034743372-672c3c3f8377 |
| Moreno's | Hero (shop floor, red lifts) | photo-1792793176006-a7b35e29c7e1 |
| Moreno's | Service cards | photo-1429772011165-0c2e054367b8, photo-1444947295498-07f60c19a4ff, photo-1542399204-b8dd4af5113d, photo-1614447428943-52ec0bdbc7aa, photo-1557411255-28ebcc0fdd54, photo-1625047509248-ec889cbff17f |

Because the photos load from Unsplash, the pages need an internet connection to show them. Before launch, download the chosen photos into the repo or replace them with the shop's own.

## Content sources

Address, phone, Google rating and review count: the lead sheet (Google Maps, Nov 8 2026). Hours: Birdeye and SureCritic listings. Review quotes: Yelp excerpts (as shown on MapQuest), Facebook reviews (as shown on Birdeye) and SureCritic; each quote names its source. Services: Tri Auto from review themes, A C Tires from its sign and listings, Moreno's from the banners on its building.

## Verified in a browser

Layout rendered with Playwright (Chrome) at 1440px and 390px, with placeholder blocks standing in for the photos because the build machine cannot reach Unsplash. The photo crops themselves were checked separately in a real browser. Defects found in screenshots and fixed: missing poster font fallback, A C Tires headline wrapping to three lines, the tire disappearing on mobile, a badge covering a button, uneven bay doors, 1–3px horizontal overflow on mobile, headline colliding with the Tri Auto slashes.

## Open items before any site goes live

- Real photos from each owner (shop front, bays, staff). Current photos are stock images, not these shops.
- Owner sign-off on services, hours and the quoted reviews.
- Tri Auto's address: Google shows 6108 Schaefer Ave; older directories show 5203 G St.

## Tri Auto modern refresh (2026-11-10)

Requested by Andrew: rounder, more modern, better type, reviews that rotate on their own.

- **Reference:** sbdautomotive.com (the Awwwards page for it blocks automated reading, so the live site was inspected directly). Borrowed: geometric sans in sentence case, heavy headings, pill buttons, rounded panels, lots of white space, soft shadows. Tri Auto's own red, orange and yellow stripe colors are kept.
- **Type:** Manrope (variable, weights 200 to 800), self-hosted in `mockups/tri-auto/fonts/` under the SIL Open Font License. This replaces Arial Black italic capitals. Tri Auto is no longer a single file: it needs the `fonts/` folder beside it.
- **Shape:** 24px to 32px radius on cards, photo, rating badge and the dark section; pill buttons, phone link and marquee; paper grain and hard 2px rules removed; sticky blurred header.
- **Reviews:** the Pause/Resume button, arrows and helper text are gone. The row scrolls continuously, stops while a visitor touches, holds, hovers or keyboard-focuses it, and continues about a third of a second after they let go. Swiping and arrow keys still work. With reduced motion turned on it does not auto-scroll.
- **Checked:** Playwright at 1440px and 390px, no horizontal overflow, no console errors, auto-scroll, hold and release confirmed by script. Photos were placeholders in that check (the sandbox cannot load Unsplash).
- `tools/auto-shop-generator/build.py` does not produce this version. Edit `mockups/tri-auto/index.html` directly.
- **Follow-up (same day):** removed the section numbers (01 to 04), the 01/02/03 row numbers and the A/B/C card labels; removed the green "Open now" status line from the hero; set every piece of text, including the Tri-Auto wordmark, in Manrope. Today's row is still highlighted in the hours table.

## A C Tires and Moreno's: same refresh (2026-11-10)

Andrew asked for the Tri Auto design changes on the other two sites. Each keeps its own colors and signature element (blue wall and tire for A C Tires; bay banners and '09 for Moreno's).

- Manrope everywhere in sentence case, self-hosted in each site's own `fonts/` folder, so each folder still stands alone.
- Pill buttons, phone link and marquee; 24px to 32px rounded cards, photos, stat tiles, hours rows and dark panels; grain overlay removed; sticky header.
- The green "Open now" status line is removed. Neither site had section numbers.
- Reviews stay as static rounded cards. These sites have only two and three quotes, too few for a rotating row without visible repeats. Add the Tri Auto carousel once more quotes are collected.
- Checked with Playwright at 1440px and 390px: no horizontal overflow, no console errors. Photos were placeholders in that check.
- `tools/auto-shop-generator/build.py` no longer matches any of the three pages. Edit the `index.html` files directly.

## Astryx layer on all three auto shop sites (2026-11-10)

Andrew asked for the three sites to use the Astryx UI values (see `docs/design-system/`). Each page got an "Astryx layer" block at the end of its stylesheet.

- **Neutral palette:** Tri Auto and Moreno's backgrounds moved from warm cream to Astryx's cool gray `#F1F4F7`, with white surfaces, `#0A1317` text, `#4E606F` secondary text and `#CCD3DB` borders. A C Tires keeps its blue; its cream panels became `#F1F4F7` and white. Brand reds, yellows and blues are unchanged.
- **Radius roles:** 12px for small parts (table rows, banners, sign), 20px for cards, 28px for panels and hero photos, pills for buttons. Astryx's own 12px container radius is scaled up for cards because these are marketing pages.
- **Shadows:** Astryx low on cards, high on hover and on the Tri Auto rating badge.
- **Focus ring:** 2px solid, 3px offset.
- **Motion:** 175ms hover feedback, 410ms reveals, easing `cubic-bezier(.24,1,.4,1)`.
- **Type weights:** headings 700 (was 800), quotes and addresses 600, labels 600. Still Manrope; Astryx's default is the system font.
- **Badges:** section labels ("What we fix", "Services", "Find us") are now small pill badges.
- **Not used:** Astryx's React components and its 14px app text sizes.
- Checked with Playwright at 1440px and 390px: no overflow, no console errors, Tri Auto carousel still scrolls, holds and resumes. Photos were placeholders in that check.

## Feed-style look and muted colors on all three sites (2026-11-10)

Andrew asked for the sites to mirror Facebook's UI look and for logos and designs to be less bright with good contrast. Style cues only: no Facebook logo, name, blue brand color or layout is copied, and each shop keeps its own identity.

- **Look:** light gray canvas `#F0F2F5`, white cards, 8px corners (12px on large panels), thin card shadow, white header with a hairline shadow, flat 6px buttons (gray secondary, brand-colored primary), gray pill labels, system font (Segoe UI on Windows). Manrope files remain in each `fonts/` folder but are no longer used.
- **Light sections:** Tri Auto's dark "Why" band and A C Tires' all-blue page became light sections with white cards. A C Tires keeps blue for the hero and visit panels; Moreno's keeps the red '09 panel and dark visit panel.
- **Muted brand colors:** red `#B3261E` on all three (was `#d7261e`, `#d62b1f`, `#c81f25`); Tri Auto stripes `#C8642A` and `#D9A53A`; A C Tires blue `#1E3A8A` and gold `#E9B949`; Moreno's gold `#E9B949`, blue `#1E4A9C`, panel red `#8C1D18`. Logos use the same muted values.
- **Contrast (WCAG ratio, 4.5 needed for normal text):** red on canvas 5.8, red on white 6.5, gray text on canvas 5.1, gray label on chip 4.5, white on A C blue 10.4, dark on gold 10.3, gold '09 on red panel 5.0, white on red 6.5, Moreno's blue on white banner 8.0. Tri Auto's orange logo stripe is 3.9 on white; it is decoration, not text.
- Checked with Playwright at 1440px and 390px: no overflow, no console errors, Tri Auto carousel still works. Photos were placeholders in that check.

## Three different layouts, new hero photos (2026-11-10)

Andrew asked that the sites stop sharing one layout, stay professional and clean, not too vibrant, with good contrast. He also sent `ai-image-handoff.zip`.

- **Rebuilt from scratch** with `tools/auto-shop-generator/build_v2.py`. The stacked override layers from earlier today are gone.
- **Tri Auto:** split hero (text left, photo right), three make tiles, zigzag photo rows, rotating reviews, one visit card.
- **A C Tires:** navy header, wide photo banner, an info bar overlapping it (open late, phone, address), service list beside a sticky heading, navy stats band, hours as a seven-day strip.
- **Moreno's:** profile-style page. Cover photo, a sticky shop card on the left (ratings, call, directions, address, hours) and content cards on the right (headline with banner-colored service chips, services with thumbnails, the '09 family card, reviews list). No top nav.
- **Shared on purpose:** system font, 8px cards, 6px buttons, muted palette, footer note, noindex, today highlighted in hours.
- **Palette:** red `#B3261E` (Moreno's `#A32420`), A C navy `#16295E`, gold `#E9B949`, neutrals near `#F0F2F5` with `#050505` text and gray secondary text around 5:1.
- **Image pack:** the zip held no image files, only four links and notes. Three were viewed in the browser and are now the hero photos: wrench close-up (Unsplash, Bengkel Mobil Matic Bandung) for Tri Auto, tire mounting (Mustafa Sheikhmouss) for A C Tires, clean workshop (Dextar Studio) for Moreno's. The Pexels brake photo was not used because brake work is not confirmed for Tri Auto.
- **Removed:** marquees, the A C Tires spinning tire and yellow badge, Moreno's bay banners over the photo, Manrope font files.
- **Checked:** Playwright at 1440px and 390px, no overflow, no console errors, Tri Auto carousel scrolls, holds and resumes. Photos were placeholders in that check.

## Quality check before cold calls (2026-11-10)

Checked against Google Maps, Birdeye, SureCritic, Yelp and MapQuest on Nov 10, 2026.

| Item | Tri Auto | A C Tires | Moreno's |
| --- | --- | --- | --- |
| Address (Google Maps) | 6108 Schaefer Ave, Chino 91710. Confirmed; Birdeye's "5203 G St" is wrong or old | 301 W California St, Ontario 91762 | 527 E Holt Blvd, Ontario 91761 |
| Phone (Google Maps) | (909) 465-6422 | (909) 391-4636 | (909) 418-6955 |
| Google rating | 4.9, 333 reviews | 4.4, 324 reviews (was 322) | 4.7, 284 reviews |
| Hours (Google Maps) | Mon to Fri 8 to 5. **Changed from 6 PM.** Birdeye still says 6 PM; ask the owner | Mon to Fri 8 to 8, Sat 8 to 7, Sun 8 to 6 | Mon to Fri 8 to 6 |
| Other | Atly lists Toyota, Honda and Lexus only; reviews name Danny | | SureCritic 4.9 from 661 reviews; opened 2009, family owned |

- **Reviews:** all three sites now have the rotating review row. Every card is a short excerpt from a real review and links to it. Tri Auto: six Facebook reviews via Birdeye (Vincent's links, each phrase re-checked on the page). A C Tires: four Yelp reviews linked by Yelp review ID plus one Google review via Birdeye. Moreno's: five SureCritic reviews (text-fragment links to the listing page) and two Yelp reviews by ID. Two Yelp links were opened and showed the right business and review. Earlier quotes that no longer had a findable source link (Kristina G., James S., G O.) were dropped. SureCritic links point at the recent-reviews page, so older reviews will scroll off it over time.
- **Holiday hours:** none of the three shops publishes holiday hours. Google Maps only says Veterans Day hours "might differ". Each site has a Holiday hours note telling visitors to call first. Replace with real hours once an owner provides them.
- **Wording:** removed hedges ("according to reviews", "Hours from public listings", "On the banner / From reviews" tags, building descriptions). Claims that remain need owner sign-off: Tri Auto "prices well below the dealer's" and "Three makes. Nothing else."; A C Tires "Wheels"; Moreno's service list.
- **Footer:** the short "Concept website by Phan-Rodriguez LLC. Not the official site of this business." line stays while the pages are public.
- **Motion:** every block is hidden until scrolled to, then fades in and slides up, with siblings staggered. Skipped when reduced motion is on; without JavaScript everything is visible.
- **Layout:** A C Tires service list and photo column now match in height; Tri Auto visit card columns are vertically centered.
- **Photos:** all 13 Unsplash URLs load (checked in a browser). They are still hotlinked.
- **Tests:** Playwright at 1440px and 390px on all three: no horizontal overflow, no script errors, reveal hides below-the-fold blocks and shows them on scroll, carousels scroll, hold and resume.

## All lead sites rebuilt in the house style (2026-11-10)

Andrew asked for every site in the repo to be redesigned to match Tri Auto, A C Tires and Moreno's, with real photos, and chose to replace the pages on `main`. Vincent's 16 originals are in git history (last commit before the rebuild: `e69ee8b`); each site's own `DESIGN.md` and `screenshots/` still describe the original and are marked superseded.

- **Generator:** `tools/auto-shop-generator/build_leads.py` (imports the shared base from `build_v2.py`). One data entry per site; three layouts rotated so neighbors differ.

| Layout | Sites |
| --- | --- |
| A, split hero and tiles (like Tri Auto) | Alejandros Tree Service, El Rey "Retro Roadside", J C Auto Electric, Muffler Doctor, Sinaloa Tires, With Pride Auto Air |
| B, photo banner and info bar (like A C Tires) | Diesel Injection Service, El Rey, King Tire Shop, Lockworx, Toy Shop Transmissions |
| C, profile page with sticky shop card (like Moreno's) | 43's Mufflers & Brakes, Don Cortez Tire Shop, JC Bumper Repair, Performance Lube & Oil, Tepa Tire |

- **Shared style:** gray canvas, white 8px cards, system font, flat buttons, each shop's own accent color (muted), scroll reveals, today highlighted in hours, Holiday hours note, noindex, concept-site footer.
- **Facts:** names, addresses, phones, hours, ratings, services and quotes were carried over from Vincent's pages (checked by him Nov 9 to 10). No new facts were added and they were not re-verified in this pass. Dropped because they were flagged as unconfirmed: Diesel Injection Service "Since 1951". Wording such as "according to the shop" was removed, so these need owner sign-off: With Pride "more than 40 years", Performance Lube "free car wash with every service", Lockworx "key copies from $1.50".
- **Removed features:** the interactive pieces of the originals (JC Bumper before/after slider, J C Auto fuse-box picker, King Tire clock, Toy Shop gear selector, location sketches, illustrated storefronts).
- **Reviews:** rating tiles link to the Google or Yelp listing. Unnamed "From Google reviews" quotes are kept only where Vincent had them (El Rey, Lockworx, Don Cortez). No rotating review row on these sites because there are no named, linkable reviews yet.
- **Photos (free license, hotlinked, all confirmed loading from the GitHub Pages address):** Pexels IDs 8986100, 6870299, 12596112, 31127615, 7564861, 6720532, 6870311, 30179627, 14006131, 35020122, 28992999, 8985448, 10490631, 8470881, 6870314, 8985660, 31097241, 18101862, 6565048, 10827691, 32662276, 13065690, 4876645, 29181492, 15489247, 6074540, 10490621; Unsplash 1578844251758. The auto ones come from Andrew's `Company_Image_Research.zip`; food, key and tree photos were found on Pexels the same day. They illustrate the service and are not photos of the businesses.
- **From the research zip, not used:** `moreno_logo.png` is not an image (it contains a "request blocked" message). Tepa Tire: the pack flags a dealer listing with different hours (weekdays 7 to 5); the page keeps Google's 8 to 6 daily, so confirm with the owner.
- **Checked:** Playwright at 1440px and 390px on all 16: no horizontal overflow, no script errors, reveals hide below-the-fold blocks, today's hours highlighted. Photos were placeholders in that check.

## Energy layer on all 19 sites (2026-11-10)

Andrew said the sites looked too boring to sell and sent the first Tri Auto version (`tri-auto (1).html`) as the reference for how lively they should feel, while staying professional. The layouts, colors, facts and photos are unchanged; this adds motion and stronger hero treatment through the shared base in `build_v2.py`, so both generators pick it up.

- **Headline:** larger and heavier (800 weight), words rise in one after another on load, with a gold marker highlight under the accent phrase on light heroes.
- **Moving band:** a dark band of the shop's services scrolls under the hero (at the very top on profile-layout sites).
- **Stripes:** three slanted stripes in the shop's accent color, gold and white drop into banner and cover photos, echoing the Tri Auto sign. Split-layout heroes get offset color blocks behind the photo.
- **Rating badge:** a tilted dark badge with the rating counting up, which drifts slightly with the mouse. Ratings elsewhere count up when scrolled into view.
- **Hover:** tiles fill with the accent color, cards lift with an offset accent shadow, list rows slide, the main button fills and its arrow nudges, photos gain saturation.
- **Other:** a thin progress bar across the top while scrolling, section labels in the accent color with a short rule, a soft accent glow behind the top of the page.
- **Astryx values used:** 175ms and 410ms durations, `cubic-bezier(.24,1,.4,1)` easing, 8px radius, low and high shadow roles, scarce emphasis (one primary button per group).
- **Restraint:** no autoplay video or sound, no flashing, stripes fade to 30% on phones so they never fight the text, and every animation is off when the visitor's device asks for reduced motion.
- **Checked:** Playwright at 1440px and 390px on all 19: no horizontal overflow, no script errors, reveals and today-highlight working, A C Tires carousel scrolls, holds and resumes. Photos were placeholders in that check. Two bugs found and fixed during the check: a broken regular expression that stopped the page script, and a class name clash that turned Moreno's headline blue.

## Tri Auto rebuilt by hand; calmer, more varied templates for the rest (2026-11-10, evening)

Feedback relayed by Andrew: the sites looked nice but like a presentation, the same design and stripes repeated on every site, and they did not look as good as Awwwards sites. He asked for simpler navigation, less clutter, different designs per site, and work modeled on https://www.awwwards.com/websites/honorable/.

**Research limits, stated plainly.** Awwwards blocks automated reading, so its pages were not scanned. Search results gave the names of current honorees (Creative Reference Library, ZIRKA Interceptor, Extrafazant, Agrumea Farm, Grids, Mubien, Fitosauna and others). One honoree's live site (mubien.com) was inspected; another (obys.agency) only showed a loader. The patterns below come from that plus general knowledge of award-level sites, not from a full scan.

**Why the template sites fall short of that standard.** Award sites are designed one at a time around their own photography or film, a chosen typeface and a single idea. Ours were 19 pages from one shared stylesheet with stock photos and the system font, restyled several times in one day.

**Tri Auto (`tools/auto-shop-generator/build_tri.py`, hand-designed, no longer built by `build_v2.py`).**
- Type: Archivo (variable width and weight) for display and text, Instrument Serif italic as the accent. Both self-hosted in `mockups/tri-auto/fonts/` under the SIL Open Font License.
- Full-screen photo hero with the headline set on it, navigation and phone on top, rating in the corner. The photo eases back as you scroll.
- One statement paragraph and three facts (hours, address, phone) directly under the hero, so the essentials are found without hunting.
- The three makes as full-width words on hairlines; a photo follows the mouse over each row.
- A dark section with a heading that stays in place while three photo blocks scroll past and wipe in.
- Large serif pull quote, then Vincent's rotating review row (same links).
- The phone number as the closing headline, then address, hours with today highlighted and the holiday note. Outlined wordmark in the footer.
- Navigation: a slim bar with section links and the phone appears after the hero; phones get a fixed Call / Directions / Hours bar.
- The three-stripe motif now appears only in the Tri Auto logo, where it comes from the real sign.
- Checked with Playwright at 1440px and 390px: no overflow, no script errors, all reveals fire, carousel moves, fonts load. Photos were placeholders in that check.

**The other 18 (still templates, so they will not reach the Tri Auto standard).**
- Stripes and the moving band removed (band kept on El Rey and King Tire only). Headlines smaller, sections tighter.
- Three more layouts added, six in total: poster (Diesel Injection, El Rey Retro Roadside, Lockworx), framed photo (Alejandros, JC Bumper, Toy Shop), service desk with an at-a-glance card (Don Cortez, J C Auto Electric, Sinaloa), alongside split, banner and profile.
- Services are shown differently per site: tabs (Diesel, Lockworx, El Rey menu), accordion (J C Auto symptoms, Toy Shop), chips, lists, tiles or two-column items.
- Every site has the phone action bar and an anchor for hours.
- Next step proposed to Andrew: redo the remaining sites one at a time by hand, like Tri Auto, starting with the leads most likely to buy.

## Three more lead sites added to the generator (2026-11-10, night)

Vincent's fourth lead batch went into `build_leads.py` instead of hand-built pages, so the new sites match the house style: County Brake, Alignment & Mufflers Plus (banner layout, service list), Hock's Japanese Car Specialists (profile layout, service list) and J & S Auto Center & Smog (service desk layout, tiles). The generator now builds 19 lead sites; rebuilding left the other 16 byte-identical.

- **Facts:** read from each shop's Google Maps and Yelp pages on Nov 10; details and open questions are in `docs/lead-batch-2026-11-10/BATCH-4.md`. No review quotes or staff names.
- **Photos:** six Pexels free-license stock images, picked from a contact sheet. One with a visible car-maker badge was swapped out.
- **Checked:** Playwright at 1440px and 390px with the real photos loading: no horizontal overflow, no script errors, one h1, no missing images, no motion under reduced-motion. Not checked: keyboard tab order, physical phone, other browsers.


## 2026-11-10 — Lead sheet cleanup and flagship rebuild

**Removed (lead sheet status "not interested"):** Tri Auto, Moreno's Auto Repair, Muffler Doctor. Their folders, landing cards and README rows are gone; the generators skip them. ROYSAUTOREPAIR IN UPLAND and RC Auto concept also declined but never had a site.

**Still in play, rebuilt by `tools/auto-shop-generator/build_flagship.py`:** Lockworx (gave an email), El Rey, Don Cortez, A C Tires, Alejandros Tree Service, Sinaloa Tires, King Tire Shop, 43's Mufflers & Brakes, Tepa Tire.

**On the call list with no site yet (need research first):** Mailo's Auto Repair, Bee Z Auto Care, Quality Auto Complete Auto Repair, Basic Auto Repair, A Tech Automotive.

**Design direction** (from Andrew's Awwwards captures and the honoree sites we could open): giant tight uppercase grotesk headlines mixed with serif italic, one idea per screen, image cards with small captions, almost no decoration. Fonts are Archivo (variable width) and Instrument Serif, self-hosted in each site's `fonts/` folder (SIL OFL).

Each site has its own art direction, set in `ART` in `build_flagship.py`:

| Site | Hero | Type | Palette | Services |
|---|---|---|---|---|
| lockworx | split (type left, photo right) | wide caps | charcoal, blue, key yellow | grouped index on dark |
| el-rey | colour block with tilted photo card | condensed caps | red, navy, gold | giant menu rows with cursor photo |
| don-cortez-tires | centred poster over photo card | wide caps | royal blue | index on dark |
| alejandros-tree-service | split | serif display | forest green | giant serif rows |
| sinaloa-tires | colour block | wide caps | orange, charcoal | index on dark |
| king-tire-shop | full photo | condensed caps | night navy, red | index on dark |
| 43s-mufflers-brakes | centred poster | wide caps | black, rust, yellow | index on dark |
| tepa-tire | split | condensed caps | cobalt, orange | giant rows |
| ac-tires | full photo | wide caps | navy, red | index, linked review carousel |

Shared behaviour: line-by-line headline reveal, scroll reveals, photo wipe-ins, slim nav bar after the hero, today's hours highlighted, holiday-hours note, giant tap-to-call number, footer wordmark sized by script to span the page, mobile Call / Directions / Hours bar, reduced-motion support. Facts are unchanged from `build_leads.py` / `build_v2.py`; nothing new was claimed. Only A C Tires has per-review links; the others show ratings with a link to the listing and short Google excerpts carried over from Vincent's pages.

Tested with Playwright at 1440 and 390 px: no horizontal overflow, no script errors, all reveals fire. Photos could not be loaded in the test sandbox, so check each live page once after deploy.

## Three more lead sites and a sheet sync (2026-11-10, late)

Vincent's fifth batch, again through `build_leads.py`: Mailo's Auto Repair (split layout, two-column services), Bee Z Auto Care (framed photo layout, accordion) and Quality Auto Complete Auto Repair (poster layout, tabs). These were chosen because the Google Sheet's Status column has them down for calls on Nov 11 and they had no mockup. After rebasing onto the flagship rebuild, `build_leads.py` builds 13 sites (the nine flagship sites and Muffler Doctor are skipped); a rebuild reproduces all 13 byte for byte.

- **Sheet sync:** the Status and Notes entries from the Google Sheet (rows 2 to 20) were copied into `leads/West_IE_No_Website_Leads.xlsx`. The mockup columns could not be written back to the Google Sheet from this session; `leads/google-sheet-paste-L2.tsv` is ready to paste at L2.
- **Facts and photos:** Google Maps and Yelp, read Nov 10; six Pexels free-license photos. Details in `docs/lead-batch-2026-11-10/BATCH-5.md`.
- **Checked:** Playwright at 1440px and 390px with real photos: no horizontal overflow, no script errors, one h1, no missing images, no motion under reduced-motion. Not checked: keyboard tab order, physical phone, other browsers.

### 2026-11-10 (evening) — Real linked reviews and tighter spacing

- **Reviews.** Six sites now rotate real customer reviews, each card linking to that exact review on Yelp (by the review's own id): Lockworx (5), 43's (5), A C Tires (4), El Rey (3), Sinaloa (3), Tepa (2). The reviews and ids were read from each shop's MapQuest listing, which shows its Yelp reviews, on 2026-11-10. Excerpts are short and word-for-word.
- **No per-review links found** for King Tire Shop, Don Cortez (Fontana) and Alejandros Tree Service. Those show the rating with a link to the Google/Yelp listing; Don Cortez's two Google excerpts link to the listing. Birdeye pages do not show the Google review text in a normal browser, so Birdeye links were dropped (including the one on A C Tires).
- **Spacing.** Split heroes are now as tall as their content, the "good to know" block is two even columns, the rating sits beside its summary text, sections are closer together, and a Google map fills the space under the address.

### 2026-11-10 (night) — All 21 lead sites on the flagship generator

Sheet re-checked: the only "not interested" rows are still Tri Auto, Moreno's, Roy's Auto Repair, RC Auto concept and Muffler Doctor; none has a site in the repo. The twelve remaining pages (Mailo's, Bee Z, Quality Auto, County Brake, JC Bumper, With Pride, Performance Lube, J & S, J C Auto Electric, Diesel Injection, Toy Shop, Hock's) were rebuilt by `build_flagship.py` from the facts already in `build_leads.py`. `build_leads.py` no longer writes pages; it only holds the facts. These twelve have no per-review links yet.

### 2026-11-10 (late night) — Batch 7: John's Auto Repair and Ceres Collision

Sheet re-read: the "not interested" rows are unchanged (Tri Auto, Moreno's, Roy's Auto Repair, RC Auto concept, Muffler Doctor) and none has a site. Continued down the sheet from the first row without a site.

- **Built:** `johns-auto-repair` (full photo hero, five Yelp reviews linked by review id) and `ceres-collision` (split hero, no per-review links found). Facts come from each shop's MapQuest listing read on 2026-11-10 (address, hours, description, Yelp reviews); Google rating and phone come from the lead sheet. Not checked against Google Maps directly.
- **Ceres Collision phone conflict:** Google (sheet) lists (909) 251-4447; MapQuest lists (909) 349-2880. The site uses the Google number. Confirm on the call.
- **Skipped, with reasons:** Purrfect Auto Services (part of a multi-location chain that has its own website), A-1 Auto Expert (its MapQuest listing shows a Website button; check before building), Prime Truck and Trailer (no listing found to confirm hours or services), Ontario Mills Tire Pros (Tire Pros is a national dealer network; likely has a site).
- **Next rows without a site:** Auto Repair Foreign Domestic (Chino), Star Hi-Tech Auto (Claremont), Jujubuilt (Upland), 2Man Moving Services, Auto Technik Carcare, Diamond Auto Center, Claremont Auto Care, L & R Auto Repair, Freddie's Auto Repair.

### 2026-11-10 (late night) — Prime Truck and Trailer Repair added

Vincent's session added `prime-truck-trailer-repair` to `build_flagship.py` (photo hero, rows) from its Google Maps listing, which batch 7 had not been able to load. Its own Basic Auto Repair and A Tech Automotive pages, built in parallel with the older generator, were dropped in favour of the flagship ones. Extra findings, including a claimed Yelp page with a service list for A Tech, are at the end of `docs/lead-batch-2026-11-10/BATCH-6.md`. Checked with Playwright at 1440px and 390px; tab order and the map were not checked.
### 2026-11-10 — Every site gets its own mix of details

So that no owner looks at another of our sites and sees a copy of theirs, `vary()` in `build_flagship.py` gives each site a different combination, on top of its own hero, type and palette:

- button and card shape (round, square, soft corners)
- label mark (dot, line, square) and logo mark (two dots, bar, none)
- footer wordmark (outlined, solid accent, tone-on-tone, none)
- facts strip (plain columns or a dark band) and statement alignment (left or centred)
- section order (three orders) and review heading size
- visit section colour (dark, accent colour, or light), with accent only used when the text contrast is at least 4.5:1
- services layout (giant rows, index list, or a card grid)

The mix is fixed by the site's position in `SITES`, so rebuilds are stable and adding a site at the end does not change the others. A check in this session confirmed no two of the 25 sites share the same combination.

### 2026-11-10 — Batch 8: Freddie's, Bates, Express Transmissions, Menas, The Auto Clinic

- **Built:** `freddies-auto-repair`, `bates-auto-service`, `express-transmissions`, `menas-brake-suspension`, `the-auto-clinic`. Address, hours, description and Yelp reviews come from each shop's MapQuest listing (read in a browser on 2026-11-10); every listing's phone matches the lead sheet. Google rating and count are the lead sheet's. Not checked against Google Maps directly.
- **Reviews:** four of the five rotate Yelp reviews linked by review id (Freddie's 5, The Auto Clinic 5, Bates 4, Express 3). Menas had no reviews on its listing, so it links to the Google listing.
- **Service lists are thin on purpose** for Freddie's, Bates and The Auto Clinic: the listings name little beyond auto repair and oil changes, so nothing more is claimed.
- **Express Transmissions warranty:** the listing mentions a three-year, 100,000-mile warranty. The site says so and tells visitors to ask for the terms. Confirm with the owner.
- **Held back:** Kikas Tires. MapQuest shows 1589 E Mission Blvd and (909) 203-0801; the sheet shows 1587 and (909) 643-9998. Needs a check before building.
- **How leads are found cheaply:** search DuckDuckGo's HTML page in the browser for "mapquest <name> <address>", take the MapQuest listing id, then read hours, description and review ids from that page.
- Tested with Playwright at 1440 and 390 px: no overflow, no script errors. Photos reuse ids already confirmed loading on other sites; not viewed live.

### 2026-11-10 — Batch 9: seven more lead sites

- **Built:** `auto-technik-carcare`, `diamond-auto-center`, `claremont-auto-care`, `l-r-auto-repair`, `baja-auto-center`, `ie-automotive`, `v-tech-auto-care`. Same sources and checks as batch 8. All seven rotate Yelp reviews linked by review id; only positive reviews are quoted, word for word.
- **Claremont Auto Care address:** the sheet says 3624 Lynoak Dr, Claremont; MapQuest says 3624 Lynoak St, Pomona, CA 91767. The site shows "3624 Lynoak Dr, Pomona, CA 91767". Confirm street suffix and city with the owner.
- **Held back:** Star Hi-Tech Auto (listing text is about a different business and most recent Yelp reviews are negative), Huerta Smog & Repair (four of five recent Yelp reviews are negative; decide whether to pitch), Sergio's Auto Repair & Tires (no hours on its listing).
- **Not yet researched from the High rows:** Auto Repair Foreign Domestic, Jujubuilt, 2Man Moving, AutoTech's, QUINONEZ Mobile, Arredondo's, German and Japanese Auto, Mendiola Diesel, Molinas Tire & Towing, Williams Independent, HVAC Assistance, Rudy's Auto Works, Gil's Tire Shop, Diaz Landscape, Nino's Lawnmower Shop, Valencia Handyman, JR Truck Tire, Japanese Auto Tech, Sal's Auto Care, and everything below row 70.

### 2026-11-10 — Batch 10: seven more lead sites

- **Built:** `japanese-auto-tech`, `german-and-japanese-auto-pro`, `mendiola-diesel-auto`, `molinas-tire-towing`, `williams-independent-auto`, `rudys-auto-works-paint`, `auto-repair-foreign-domestic-vw`. Same sources and checks as batches 8 and 9. Six rotate Yelp reviews linked by review id; Williams had none on its listing and links to Google.
- **Rudy's address:** the listing title and the sheet say 14597 Arrow Route; the listing's description mentions 8265 Juniper Avenue. The site uses 14597 Arrow Route. Confirm with the owner.
- **German and Japanese Auto Pro:** the sheet's name is cut off ("German and Japanese Au..."); the site uses the name on the MapQuest and Yelp listings.
- **Not found on MapQuest:** Sal's Auto Care (search returned a different shop), Gil's Tire Shop (search returned a different shop).
- **Still to research in the High rows:** Jujubuilt, 2Man Moving, AutoTech's, QUINONEZ Mobile, Arredondo's, HVAC Assistance, Diaz Landscape, Nino's Lawnmower Shop, Valencia Handyman, JR Truck Tire, Kikas Tires (address and phone conflict), then rows 70 to 295.

### 2026-11-10 — Photo pass: no photo is used on two sites

Five stock photos had been reused across 9 to 12 sites each. Twenty-seven sites now have their own photos, picked from Pexels searches by trade (mechanic, brakes, tires, oil change, body paint, truck repair, diagnostics, tow truck, exhaust, BMW engine) so the picture matches the business and the section it sits in. Portrait photos are only used in the tall split hero.

- 52 new Pexels photo ids, each loaded in a browser to confirm it resolves, with its orientation. Alt text follows each photographer's own title. The photos themselves were not viewed one by one, so look over each page once.
- `build_flagship.py` now stops the build if any photo appears on two sites (the two El Rey versions are the one exception).
- The photo list, with alt text, is the `PHOTOS` block in `build_flagship.py`.

### 2026-11-12 — Purrfect Auto Service (Montclair)

Built at Andrew's request (`mockups/purrfect-auto-service/`). It had been skipped on 2026-11-10 because the name is used by several locations and may already have a website; confirm that before pitching. Address, hours (Mon–Fri 8–5:30, Sat 8–4:30) and description are from the Montclair shop's MapQuest listing; phone matches the sheet; Google 4.7 from 104 reviews is the sheet's figure. Two positive Yelp reviews are linked by review id. Three of the five most recent Yelp reviews on the listing are negative.

### 2026-11-12 — A-1 Auto Expert (Chino)

Built at Andrew's request (`mockups/a-1-auto-expert/`). Hours (Mon–Fri 8–5) and five Yelp reviews linked by review id come from its MapQuest listing; phone matches the sheet; Google 4.8 from 92 reviews is the sheet's figure. The listing's description describes a different business (a credit-union car-buying service called Auto Expert), so it was not used: the services shown are only what the linked reviews mention (oil changes, brake fluid, quotes). Ask the owner for the full service list. The earlier "Website button" note was not confirmed: no website link was on the listing today.

### 2026-11-12 — Performance Lube & Oil: linked reviews

The site already existed. Added four Yelp reviews linked by review id (from its MapQuest listing, whose phone and daily 8–5 hours match the site). Nothing else changed.

### 2026-11-13 — Build batch 11: the six "Build first" rows from the handoffs

Built by Vincent's session at Vincent's request, with the same generator and look (`build_flagship.py`, `mk()` entries): `jujubuilt-engineered-performance` (row 31), `autotechs` (45), `advance-muffler` (77), `avant-garde-automotive` (86), `advance-tranz` (107), `j-h-automotive-service` (138).

- **Facts** (address, phone, hours, Google and Yelp ratings, services, angle) are from each row's research handoff. Where the handoff says Yelp has more reviews, the Yelp rating leads; both ratings are shown and linked.
- **Reviews:** Yelp reviews linked by review id, read from each shop's MapQuest listing on 2026-11-13; every listing's phone matches the sheet. Only positive reviews are quoted, word for word.
- **Hours shown as "call to confirm"** where the listings disagree or are thin: Jujubuilt (Yelp lists no hours; the 11 AM–11 PM weekday hours are unusual), Advance Tranz (8 or 9 AM opening; the later one is shown), J & H (5 or 5:30 PM closing; the earlier one is shown).
- **Left off on purpose:** Advance Tranz's military discount (Yelp amenity, unconfirmed) and J & H's "45 years at this location" (owner text, unconfirmed). Confirm both on the call.
- **Photos:** twelve new Pexels ids, each loaded and looked at on a contact sheet; none is used on another site. Rebuilding every site to a scratch folder gave byte-identical pages for all existing sites.

### 2026-11-13 — Build batch 12: six more rows from the handoffs

Same session, generator, sources and checks as batch 11: `sergios-auto-repair-tires` (row 44), `kikas-tires` (54), `ninos-lawnmower-shop` (63), `arrow-auto-repair` (71), `moya-auto` (72), `speed-1-smog` (74).

- **Shorter hours shown** where Google and Yelp disagree (per `docs/WORKFLOW.md`), marked "call to confirm": Sergio's, Arrow, Moya (Mon–Thu to 4 PM; Friday 8 AM to noon on both). Nino's shows Google's hours because Yelp has none.
- **Kikas Tires:** Google, Yelp and the sheet agree on 1587 E Mission Blvd and (909) 643-9998, so those are used. MapQuest still shows 1589 and (909) 203-0801 (the conflict noted in batch 8). Confirm on the call. MapQuest has no reviews, so the page links to Google.
- **Speed 1 smog:** the owner's Yelp price ("$30 out the door, pass or don't pay") is left off until confirmed. No reviews on MapQuest; links to Google.
- **Nino's Lawnmower Shop** is not an auto shop: lawn-mower photos, and the service list is only what reviewers mention (mowers, trimmers, blowers, a generator).
- **Ratings:** Sergio's (6 Yelp reviews) and Arrow (9) show Google only, as the handoffs advise.
- **Skipped from the queue for now:** row 34, 2Man Moving (not an auto shop; phone numbers differ between listings) and row 70, Sal's Auto Care by Ramirez (Yelp calls it Ramirez Auto Care; confirm the current name first).

### 2026-11-14 — Build batch 13: rows 75, 79, 81, 85, 87, 92

Same session, generator, sources and checks as batches 11 and 12: `jl-auto-body-repair` (row 75), `tj-auto-repair` (79), `ejs-auto` (81), `roadhaus-automotive-diesel` (85), `m-m-car-pros` (87), `auto-tech-center-pomona` (92). Portfolio and mobile QA passed on all six.

- **Ratings:** JL shows Google only (Yelp 4.0 is well below Google's 4.6), as the handoff advises. The others show both, Google first.
- **EJ's Auto:** no MapQuest listing, so no quoted reviews; the page links to Google and Yelp. The 951 number is the same on Google and Yelp but is not a Fontana area code; confirm it is the shop's line. Thursday opens at 10 AM on both listings.
- **TJ Auto Repair:** Yelp lists no hours, so Google's are shown with "call to confirm".
- **Auto Tech Center:** Yelp calls it "Auto Tech Center CC"; the page uses the sheet's name. Towing (owner text) is left off until confirmed. A reviewer says new staff run the shop now.
- **Roadhaus:** reviewers name a new owner; the "nearly four decades" line is attributed to the shop's Yelp page, not stated as fact.
- **M&M CAR PRO'S:** Yelp lists fontanammauto.com, which is a parked domain (handoff 4). That is a pitch point.

### 2026-11-14 — Build batch 14: rows 93, 94, 96, 97, 98, 101

Same session, generator, sources and checks as batches 11 to 13: `willys-trailer-repair` (row 93), `andys-auto-repair-paint-body` (94), `rc-auto-repair` (96), `sharp-auto-body-paint` (97), `jamacor-industries` (98), `j-and-c-auto-repair` (101).

- **Willy's Trailer Repair** is a trailer shop, not a body shop as the sheet says. Its Yelp page has no reviews, so the page links to Google. Google's daily 7 AM–6 PM hours are shown; Yelp says 24 hours.
- **Andy's:** Yelp's 4.7 from 39 leads. The shorter hours are shown (9 AM opening, Saturday closed) with "call to confirm"; Yelp lists Saturday 9–4.
- **RC Auto Repair:** the "family business since 2005" owner text is left off until confirmed.
- **Sharp Auto Body & Paint:** Yelp calls it Sharp Auto Body & Collision; the page says so. Yelp has no hours, so Google's are shown.
- **Jamacor Industries** is an auto customization shop (wraps, suspension, aftermarket parts), not a body shop. Google rating only; Yelp's rests on one review, quoted once.
- **J And C Auto Repair:** Google rating only (Yelp 4.2 from 5). The alignment machine and "Spanish spoken" come from owner text: alignment is shown with "ask when you call", Spanish is left off.

### 2026-11-14 — Build batch 15: rows 102, 104, 109, 110, 111, 112

Same session, generator, sources and checks as batches 11 to 14: `ts-auto-repair` (row 102), `auto-pros-repair` (104), `joes-fleet-paint` (109), `esparza-auto-body-paint` (110), `highline-auto-service-collision` (111), `normans-auto-repair` (112). Row 108, Lanny Monroe Automotive, was skipped: Yelp calls it Monroe's Automotive & Off Road, so confirm the name first (as with row 70).

- **T&S Auto Repair:** the page uses Yelp's capitalisation; the sheet writes "T&S auto repair".
- **Auto Pros Repair** and **Norman's Auto Repair:** Yelp lists no hours, so Google's are shown with "call to confirm". Service lists are thin on purpose: only what reviewers mention (Auto Pros: quotes honoured, Honda and Acura, a leak). Norman's shows Google's rating only (Yelp has two reviews).
- **Joes Fleet Paint (J&E Truknbus Inc):** medium and heavy duty fleet paint and body. Its Yelp page has no reviews, so it links to Google. Shorter hours shown: Monday to Thursday 8 AM–3:30 PM, Friday 7 AM–3:30 PM.
- **Esparza Auto Body & Paint:** Google's "109 N Vine Ave" is used; Yelp and MapQuest say "109 North Vine St". Confirm the street. The owner text's "2012" and "over 20 years" are left off. Google rating only (Yelp 3.7 from 3).
- **Highline Auto Service & Collision:** same building as Andy's (row 94); the page says Suite B and names Andy's as the neighbour. "Free estimates" is left off until confirmed.

### 2026-11-15 — Build batch 16: rows 117, 119, 123, 128, 130, 131

Same session, generator, sources and checks as batches 11 to 15: `colima-tires` (row 117), `ch-axle-auto-repair` (119), `c-c-auto-repair` (123), `jt-automotive-service` (128), `japanese-auto-care-specialist` (130), `sergios-used-engines-auto-repair` (131).

- **Colima Tires:** the handoff asked for the low reviews to be read because "scam" is a Google topic. The only low review on MapQuest's Yelp feed is a cheap emergency tire that did not last; nothing else negative was found. "At-home services" (a Yelp amenity) is left off until confirmed. Shorter weekend hours shown, with call to confirm.
- **C&H Axle & Auto Repair:** Yelp's 4.6 from 30 leads. Pickup and delivery and the customer shuttle (Yelp amenities) are left off until confirmed. Unit N; row 123 is unit K in the same complex. Shorter hours shown.
- **C & C Auto Repair:** the MapQuest listing at this address is Arrow Auto Repair with another phone, so no reviews are quoted and the page links to Google. The owner's Yelp text says "C & C Auto Repair and Electrical"; the page uses Google's and the sheet's "C & C Auto Repair". Confirm which name is current. Shorter hours shown.
- **JT Automotive Service:** Google's "JT" and "4711 E Arrow Hwy C" are used; Yelp writes "J T" and "Ste C". Ratings rest on few reviews (19 and 8). Yelp reviewers name Guy.
- **Japanese Auto Care Specialist:** Yelp's 4.4 from 25 leads. Neither site lists makes, so the page says "Call to ask about your make". Engine replacement is listed only because a reviewer's Scion had one.
- **Sergios Used Engines & Auto Repair:** Yelp (one review) shows a different phone, (909) 994-7262, and no street address, so no Yelp review is quoted and only Google's 5.0 from 18 is shown. The page uses the sheet's and Google's (442) 356-3081, which is not a local area code. Confirm the phone before sending. "Guaranteed work" is mentioned only as a Google topic, with no terms. Yelp lists no hours; Google's are shown.

### 2026-11-16 — Build batch 17: rows 133, 137, 139, 140, 143, 149

Same session, generator, sources and checks as batches 11 to 16: `dannys-automotive-repair` (row 133), `dexter-auto-care` (137), `angels-body-shop` (139), `bazan-auto-repair` (140), `ruanos-auto-repair` (143), `gc-brothers-auto` (149).

- **Danny's Automotive Repair:** Google and Yelp disagree widely on hours (Google closes Monday; Yelp opens Monday and earlier every day), so Google's shorter hours are shown with "call to confirm". Towing, from the owner's text, is left off until confirmed. The Google listing's "| Car Repair Service" suffix is dropped from the name.
- **Dexter Auto Care:** no MapQuest listing was found, so no reviews are quoted and the page links to Google. Both listings are unclaimed. Yelp lists no hours; Google's are shown.
- **Angel's Body Shop:** the sheet files it as auto repair, but both sites say body shop, so the page does too. Google lists no hours; Yelp's are shown. A Yelp reviewer names Manuel, and another says it can be hard to reach by phone.
- **Bazan Auto Repair:** Google files it as a body shop and the Yelp reviews are about dents and paint, so the page leads with body work and lists general repair with "call to ask". Only Google's 4.8 is shown (Yelp 3.9 from 15). Two one-star Yelp reviews describe a repair that took over a year and a body job dispute; worth knowing before the call. "Insurance handling" (a Google topic) is left off. Yelp lists no hours.
- **Ruano's Auto Repair:** Google places it in a Shell station; confirm it is run separately. Smog checks (a Google topic) are left off until it is confirmed as a licensed station; work trucks are listed because a reviewer brought one in. A reviewer says the shop speaks English and Spanish, also left off until confirmed. Yelp lists no hours.
- **G&C Brothers Auto:** hours agree on both sites. Both ratings are 5.0, Yelp on three reviews. Whether it takes trucks (a Google topic) is not stated on the page.

### 2026-12-07 — Build batch 18: the 27 rows marked Build or Build, Google only (Andrew's session)

Rows 34, 48, 51, 61, 66, 70, 83, 88, 89, 108, 135, 145, 150, 151, 154, 156, 158, 161, 165, 166, 169, 170, 173, 175, 177, 181 and 182, built with the flagship generator. The entries live in `tools/auto-shop-generator/sites_2026_12.py`, which `build_flagship.py` runs after the November entries, so existing sites rebuild byte for byte.

- **Sources.** Facts, hours and ratings come from each row's research handoff. Yelp quotes were read on each shop's Yelp page in a browser on 2026-12-07. A quote links to the exact review when Yelp gives its id (review highlights); otherwise it links to the shop's Yelp page with a text fragment that jumps to the quoted words. Google-only rows show the Google rating with a link to the listing.
- **Generator.** Two optional fields, `call_label` (default "Call the shop") and `addr_label` (default "Address"), for businesses that are not shops. Service-area businesses (movers, handymen, tree and stucco crews) show their area, not a street address, until the owner confirms one.
- **New tools.** `tools/leads/mark_built.py` marks rows as built in the workbook by editing the sheet XML directly (openpyxl rewrites strings in a form `sync.py` cannot read). `tools/leads/add_to_portfolio.py` adds new sites to `index.html` and the README table.
- **Photos.** New Pexels photos for every site, checked against every id already used in the generator; the reuse check passes.

Flags to know before the call:

- **2Man Moving Services:** Google and the sheet give (818) 964-3103, Yelp (747) 340-9007. Recent Yelp reviews include several one-star reports about deposits taken through another company and a former employee booking moves on his own; ask the owner about them before pitching.
- **Sal's Auto Care by Ramirez:** Yelp calls it Ramirez Auto Care. Saturday hours disagree (Google 8–2, Yelp closed), so Saturday shows closed with a note.
- **Lanny Monroe Automotive:** Yelp calls it Monroe's Automotive & Off Road; the page says so. Google has no hours, so Yelp's are shown.
- **The Tech Lab Auto:** Yelp currently shows unusual hours (Monday 9–6, Tuesday 9–12, closed the rest of the week), perhaps a holiday schedule. Google's weekday 9–5 is shown with a note. City: Google says Montclair with ZIP 91762, which is Ontario's.
- **P & E Auto Repair:** Yelp gives (909) 620-1120; the page uses Google's (626) 863-2207. Google rating only (Yelp 3.0 from 2).
- **Excellent Auto Repair** (714), **Elite Auto Body Collision** (951), **Bailon's Auto Repair** (626) and **Affordable Handyman** (951) have non-local area codes; confirm before sending.
- **Panda Plastering, Cal Beaver Tree Service, Handy Joe, Highland Handyman, Affordable Handyman, Eric Ellis, Charlie's Handyman:** service area shown, no street address. Handy Joe and Eric Ellis serve Fontana and Pomona on Yelp while the sheet says Rancho Cucamonga and Claremont.
- **Affordable Handyman (row 175)** is not the Montclair-area Yelp business of the same name or row 241.
- **Ontario Auto Repair:** other shops with similar names sit on the same block; the page tells visitors to look for number 111.

Checked: every new page at 1440 and 390 px with Playwright (no horizontal scroll, no element past the viewport, no script errors), with reduced motion for the screenshots. Photos and maps do not load in the test environment, so they were checked on the live site afterwards.

### 2026-12-07 — Build batch 19: the 38 researched rows marked Low priority (Andrew's session)

Rows 30, 47, 73, 76, 80, 84, 99, 100, 105, 106, 113, 116, 118, 120, 121, 122, 125, 126, 127, 129, 132, 136, 141, 142, 147, 148, 152, 155, 157, 159, 160, 163, 168, 171, 176, 179, 184 and 185. Same generator and checks as batch 18. Not built: row 172 (Merchant Landscape Services, likely a branch of a multi-office company with its own site; row 261 is the same company) and row 180 (On The Go Landscaping: no phone and no address on any listing).

- **Ratings.** The handoffs marked these rows low priority mostly because of weak or conflicting ratings. Each page shows the Google rating with a link to the listing; Yelp is shown only where it is 4.0 or better (Foothill Automotive, All Gear, Don Veverka, Pomona Car Care, T 4 Auto Tech, Claremont Tire). No Yelp quotes yet for this batch: the browser was unavailable when it was built, so the pages link to the listings instead. Add quotes on a later pass.
- **No hours on any listing:** A & A, Don Veverka, So.Cal Automotive, Pomona Car Care, A & V and T 4 Auto Tech show "call for hours".
- **Service areas, not addresses:** Sunrise Concrete, Charlie's On-Site Mobile Mechanic, Ramirez Tree, Jesus Tree, DXM12 Chimney, Calderon, Almazan's, AA Handyman, Mario's Garden and F&R Garcia's.
- **Ask on the call:** SG Mechanics (row 84) shares its phone with GS Auto Body Collision (row 153, not built); Central Truck Body is a parts supplier on Google, not a repair shop; Rudy's Autobody on Juniper is a different business from Rudy's Auto Works and Paint (already built); Fontana Custom Auto Body's Google hours run to 9 PM; Ortega, Ricos, Torres and All Gear have a second phone or name on Yelp; Chino Auto Repair's owner text has smog prices that are left off.
- **Non-local area codes:** Charlie's On-Site (714), Sunrise Concrete (951), Mario's Garden (951) and AA Handyman (424).

Checked: all 38 pages at 1440 and 390 px (no horizontal scroll, nothing past the viewport, no script errors); six desktop screenshots looked at.

## 2026-12-07 — Build batch 20 (8 sites)

Rows 78, 95, 114, 115, 124, 146, 187 and 188, built with the December generator entries in `tools/auto-shop-generator/sites_2026_12.py`. Each got its own palette, hero and photo pair; the generator's photo-reuse check passed. QA: Playwright at 1440 and 390, no horizontal overflow, no page errors.

These were the "check the website first" rows. The domains they list are parked or placeholders (Perfect Image's is a GoDaddy "launching soon" page), so a concept site is still worth showing them.

Flags for the call:
- **General Auto Care (78):** Google hours used (8 AM); Yelp opens at 8:30, noted under the hours table. Yelp's phone (909) 626-5013 differs from the sheet's (909) 391-7173; the page uses the sheet's.
- **Perfect Image (95):** the $399 package from the Yelp owner text is not printed. Yelp's Saturday morning hours are noted; Google says closed.
- **European Transmission Rebuild (114):** 626 phone, not local. Hours use Yelp's (9:30–7, Mon–Sat); Google's longer hours (Sat to 10 PM, Sun mornings) are noted. Same phone as row 144 Empire Mechanic — not built separately.
- **Hi Tech Auto Repair (124):** the Yelp owner text calls it East End Auto Repair; the page says so under the address. Google hours used, Yelp's later closing noted.
- **D L Long Landscaping (146):** no usable hours (Yelp's 12:15 AM–11:15 PM is filler), so the page says to call. Yelp's keyword service list was not copied.
- **Purrfect Auto Service (187, 188):** franchise locations, independently owned. Separate folders (`-pomona`, `-ontario`) so they do not collide with the existing `purrfect-auto-service` (Rio Rancho). The sheet puts 187 in Claremont; both listings say Pomona, which is what the page uses. Yelp's 4.0 leads on both because it rests on more reviews.
- **Don Cortez Tire Services, Ontario (115):** second location of row 4 (`mockups/don-cortez-tires`), so it gets its own page with a pointer to the other shop. Saturday uses Yelp's 8 AM opening.

Not built in this pass, with reasons (so nobody re-checks them):
- 91 Chino Valley Auto Repair — same address as Auto Technik Carcare, which has a site; may be a former business. Hold until someone confirms it still runs.
- 58 HVAC Assistance — unclear who the business is.
- 103, 162, 174 — already have websites.
- 134 Express Brake — its domain redirects to a parts seller; needs a call first.
- 144, 153, 164, 167, 178 — duplicates of other rows or existing sites.
- 172 Merchant Landscape — company site exists.
- 180 On The Go — no phone or address.
- 183 — closed. 186 — car wash with low ratings.
- 5, 7, 10, 11, 12 — marked not interested.

## 2026-12-07 — Build batch 21 (96 sites, built from the sheet's own facts)

These are the rows that had never been researched: rows 62, 64, 82 and 90, plus most of rows 189–295. Most are Low priority with few or no reviews. Neither browser was connected, so nothing was read from Google or Yelp beyond what the lead sheet already holds. The generator entries are at the end of `tools/auto-shop-generator/sites_2026_12.py`. The spec that wrote them lives outside the repo, but each entry is plain `mk()` + `lean()`.

What each page uses, and nothing more:
- **Name, phone and Google rating/count** from the sheet. "Get directions" and "Read the reviews" open the exact Google listing (the sheet's place_id link), not a search.
- **Rating:** the number is shown only when it is 4.0 or better. Below that, the page shows the review count and the link. With no reviews it says "New · On Google Maps". The generator now supports a rating entry with an empty number (`meta_label`, `rev_big`); every existing site rebuilt byte-identical.
- **Address:** shown for shops people drive to (auto, body, parts, mower shops, the landscaping-material yard). Handyman, gardening and landscaping listings mostly give a home address, so those pages say "Comes to you" plus the sheet's area instead of printing the street.
- **Hours:** none on file, so every page says "Call for hours".
- **Services:** only what the Google category or the business name says (Smog, Tire, Tree, Sprinkler, Reglaze, Electric, Janitorial, Fence, Remodeling, Painting, Mobile, Truck and Trailer, Lawn Mower Sales/Repair). Anything else is phrased as a question for the call ("Ask whether they deliver"). There are no review quotes, invented claims or years in business.
- New Pexels photos were added to the pool (gardening, pruning, lawn mowing, carpentry, drills, painting, plumbing, tire change, polishing); the build's reuse check passed.

QA: Playwright at 1440 and 390 for all 96, with no horizontal overflow and no page errors. Spot-checked screenshots for J & V Auto Parts (hidden rating), Valencia Handyman, The Patriot Handyman and Sixtos (mobile).

Flags for the call:
- **Reliable Auto Care (193):** the sheet says Claremont, but 615 E Arrow Hwy sits next to Purrfect's 621 E Arrow Hwy, which both listings put in Pomona. The page uses Pomona.
- **Ben's Auto Care (194):** the sheet writes "9795 Foothill Blvd S"; the page prints 9795 Foothill Blvd. Ask whether the S is a unit.
- **Service areas** come from the sheet's "Area (approx.)" column. Handyman Pros Ontario (242) is filed under Fontana. American Mowing (232) uses Chino Hills, its own name.
- **Inland Empire Landscaping (275):** the Google listing spells it "Inland impire landscaping"; the page uses the normal spelling.
- **Chato's (217)** is Unit 3 at 16624 Ceres Ave, the same building as Mailo's Auto Repair (row 14, different phone). **Arellano's (221)** and **Arrazola (253)** are Suites C and D at 5512 Arrow Hwy, next to All Gear (row 113).
- **Car Care Mechanic Near You (218):** Google's address on Tokay Ave looks residential; the page shows it because the listing does.
- **Complete Auto Repair (205)** has no address on Google; the page asks callers for the location. Row 220 has the same name, no phone and no address, so it was not built separately.
- Non-local area codes: 818 (82), 951 (209, 281), 626 (222, 229, 257, 282), 323 (244, 246), 760 (249), 702 (266), 714 (291), 833 (271), 840 (295).

Not built, with reasons:
- 26 Ontario Mills Tire Pros — 1000 N Ontario Mills Dr now appears in tire-dealer listings as Big Brand Tire & Service (a chain with its own site), with another phone. Confirm before building.
- 195 Express Smog Repair — same address as Diamond Auto Center (row 38), which has a site. Hold like row 91.
- No phone on the sheet, so no tap-to-call: 199, 212, 213, 216, 220, 224, 225, 241, 251, 252, 255, 260, 273.
- 261 Merchants Landscape Services — same company as row 172, which has its own site.
- 5, 7, 10, 11, 12 — marked not interested.

## 2026-12-14 — Security and bug pass on every site, and build batch 22 (7 sites)

### Security
Scanned all 266 mockups, the portfolio page, the outreach page and the repo history.
- **No secrets:** git history has no API keys, tokens, private keys or passwords (pattern search for AWS, Google, GitHub and private-key formats).
- **Content-Security-Policy on every page.** The sites set a `<meta http-equiv="Content-Security-Policy">` tag in `build_flagship.py` and `build_v2.py`, so every rebuild keeps it. The policy allows only the site's own files, Pexels/Unsplash images and the Google Maps embed. It blocks plugins, `<base>` tags, form posts and outside connections, and upgrades any http request to https. Inline scripts and styles are still allowed, so hand edits to a page keep working. The portfolio page and the outreach page have their own tighter policy.
- **Map embeds sandboxed:** the Google Maps iframes now carry `sandbox="allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox"`, so the frame can't navigate the page it sits in.
- **Outreach page:** the QR-code library was loaded from cdnjs with no integrity check. It is now a vendored copy, `leads/outreach/qrcode.js` (qrcode-generator 1.4.4, MIT, from npm). `esc()` now escapes single quotes too, and links built from sheet data only accept http(s), tel, sms or mailto URLs (`safeUrl`). These changes live in `tools/leads/outreach.py`.
- Checked and fine: there are no `target="_blank"` links without `rel="noopener"`, no http:// resources, no `eval`/`document.write`, no forms, and no URL-parameter reads on the sites.
- **Not fixable from the repo:** GitHub Pages sets the response headers, so `frame-ancestors`/clickjacking headers and HSTS are up to GitHub. **The lead data is public:** `leads/` (workbook, `leads.json`, the outreach page with call notes and business emails) and `docs/` are served by GitHub Pages and readable by anyone with the URL. `noindex` keeps search engines out, but it doesn't make the data private. Moving that data to a private repo or to Drive is a decision for Andrew and Vincent.

### Bugs
Ran Playwright at 1440 and 390 on all 268 pages. It checked page and console errors, missing local files, horizontal overflow, duplicate ids, broken in-page anchors, unnamed links or buttons, tel-link format, noindex, today's hours highlight, the reduced-motion rule and small tap targets. Fixed:
- "Read the reviews" was 21px tall on phones on 258 sites. It is now 44px (`.num a`).
- The holiday-hours note listed "Veterans Day, Thanksgiving, Christmas and New Year's Day", which goes stale after November. It now just says hours can change on holidays.
- The El Rey retro page's wordmark linked to `#`; it now links to `#main` (`build_leads.py`).
- On poster heroes, the chip for a hidden rating said only "Google reviews"; it now shows the count.
After the fixes the scan is clean on every page. Photos and the map embed are blocked in the test environment, so they were checked on the live site instead (see below).

### Build batch 22
Re-checked the remaining rows on their Google Maps listings in the built-in browser and built the seven that have a phone:
- Ontario Mills Tire Pros (26): the Google listing is live with the sheet's phone and hours (Mon–Fri 8–6, Sat 8–5, Sun 9–4). Web directories also list that address as a Big Brand Tire store, so ask on the call.
- HVAC Assistance (58): Google category "Air conditioning store", open 24 hours. The sheet files it under Auto Repair; the page treats it as heating and air.
- Chino Valley Auto Repair (91): live listing, not closed. It shares 5260 Las Flores Dr with Auto Technik Carcare, so ask on the call.
- Express Brake (134): Google category "Auto parts store"; Mon–Fri 8–5, Sat 8–3.
- Sierra Car Wash & Detail Shop (186): car wash with Google hours; its 3.0 rating is left to the listing.
- Express Smog Repair (195): Google says it is located in Diamond Auto Center / Propane. Its listed hours look wrong (8 PM–midnight on weekdays), so the page says to call.
- Ramos Mobile Auto Care (199): the sheet had no phone; Google lists (909) 329-6530 and "Open 24 hours", noted on the page as listed.

Still not built, each with a dated note in column P of the workbook (`tools/leads/note_rows.py`):
- No phone on the Google listing: 180, 212, 213, 216, 220, 224, 225, 241, 251, 252, 255, 260, 273.
- Possible duplicates of rows that have sites: 144, 153, 164, 167, 178.
- Has its own website: 103, 162, 174, 172, 261. Closed: 183. Not interested: 5, 7, 10, 11, 12.

## 2026-12-14 — California list started; build batch CA-1 (10 sites, San Bernardino)

Andrew asked for a new statewide list of businesses with no website, with sites built from real research and kept going through the day.
- **New list:** `leads/california/leads.json` is the source. `California_No_Website_Leads.xlsx`/`.csv` are its spreadsheet copies, and `queue.md` holds 115 cities × 15 searches. The search list covers the original five trades plus plumbers, electricians, roofers, painters, cleaners, taquerias, bakeries, barbers, nail and hair salons. The process is in `docs/CALIFORNIA.md`, and the tools are in `tools/leads/ca/`. The new sites are rendered into `tools/auto-shop-generator/sites_ca.py`, which `build_flagship.py` execs after the December file.
- **First search:** "auto repair in San Bernardino, CA" turned up 38 listings with no website button, 28 of them High priority.
- **Research per site:** each Google Maps listing was read in the built-in browser for phone, address, hours, whether it has a website or is closed, review-topic chips and the first reviews. The services, headlines and review text come from those topics, e.g. Vilchez's "fair pricing" (29 reviews) and Sal & Sons' smog checks (24). Staff are named only where reviewers name them: Nick, Ken, Panda. There are no quote rows yet, because the listing showed fewer than four reviews.
- **Photos matched to each shop:** Pexels searches by specialty: battery/electrical for Nicks, oil for Sal & Sons, exhaust for El Caballo, spark plugs for The Pistons, A/C for Vilchez, brake pads for Franklin, a transmission cutaway for A&B. The reuse check passed.
- **Built:** Nicks Auto Repair & Electrical, Sal & Sons Auto Service, El Caballo Auto Repair, The Pistons Auto Repair Center, Bob's Auto and Tire Service, Vilchez Auto Care, Rollings Auto Services, A A Smog & Auto Repair, Franklin Auto Repair, A&B Transmission & Automotive. QA: `tools/qa/bugscan.py` at 1440 and 390 was clean on all 10.
- **Flags:** The Pistons and Bob's use 951 numbers. Franklin's Google hours are open Sunday and closed Saturday, so the page notes them as listed.
- `tools/qa/bugscan.py` and `tools/qa/shot.py` now live in the repo so scheduled runs can use them.

## 2026-12-14 — Build batch CA-2 (2 sites, San Bernardino barbers) and the two-hour schedule

- **Search:** "barber shop in San Bernardino, CA" turned up 56 listings with no Website button on the search card. The list now has 94 leads, 67 of them High priority.
- **Card vs. listing:** of the 5 barbers researched, Guards Down, DoubleZero and Tier One show their own websites on the full listing, so they were skipped with a note. The other two link only a Squire booking page (The Barbers Club) or a Linktree (The Essential Barber Club), so they were built. `docs/CALIFORNIA.md` now says the listing check is the one that counts, and that booking or link pages are not websites.
- **Built:** The Barbers Club (fades, walk-ins and respectful staff are its top review topics) and The Essential Barber Club (attention to detail; reviewers name Steve, who opened it). Their photos come from a Pexels "barber fade" search. QA was clean at 1440 and 390.
- **Flag:** The Barbers Club uses a 951 number.
- **Schedule:** a scheduled task, "California concept sites — build run", now runs every two hours (at :38) on Andrew's computer and follows `docs/CALIFORNIA.md`. It needs the Claude desktop app open for the built-in browser.

## 2026-12-14 — Build batch CA-3 (10 sites, San Bernardino body, tire, landscaping, handyman)

- **Searches:** auto body shop, tire shop, landscaping and handyman in San Bernardino. They added 70 leads with no Website button on the search card (5 body, 44 tire, 5 landscaping, 16 handyman). The list now has 164 leads. The tire search also returned chains with no Website button on the card (Discount Tire, Big Brand, Firestone, Jiffy Lube, Riverside Chevrolet). The listing check should catch their websites before anyone builds them.
- **Research:** 14 listings were read in the built-in browser for phone, address, hours, website, closed status, review-topic chips and the first reviews. Services, headlines and review text come from those topics, for example Ary's "polite staff" (17 reviews), Brian's "friendly staff" (20) and A&N's front-yard, concrete and turf work. Staff are named only where reviewers name them: Brian Jr. (Bates), Alex (Jose's), Manny, Noe (A&N) and Brian. No site has a quote row, because no listing showed four short reviews.
- **Built:** Jaimes Body Shop, O.E.M. Garage, Bates Auto Body, Ary's Tires & Auto Repair, Blessings Tire Shop, Jose's Tire Shop, Manny's Tire Shop, Victor's Tire Shop, A&N Landscaping and Brian's Handyman Services. A&N and Brian's list no street address, so their pages say "Comes to you".
- **Photos:** come from Pexels searches matched to each business: spray guns for O.E.M.'s paint matching, welding and dent work for the body shops, stacked used tires and alignments for Ary's, Jose's and Victor's, tire pressure and fixes for Blessings, alloy wheels for Manny's, a backyard and a roll of turf for A&N, and drywall and a ceiling fan for Brian's. The reuse check passed, and all 20 images loaded in the browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on any of the 10 pages. The only flag was `offRight: DIV.hero-img`, which now also shows on the earlier Vilchez page. It comes from the hero image's intended `inset:-4%` bleed inside a clipped hero (page overflow is 0), so it isn't a bug. The scan could be taught to ignore `.hero-img`.
- **Flags:** O.E.M. Garage uses a 951 number. Bates Auto Body and Guates Tires share 161 W Mill St. Google lists Ary's as "Tire service".
- **Skips:** Bob & Al's Tires shows its own website (bobandaltires.com). Valencia Handyman was dropped by `add_leads.py` because it is already in the West IE list with a site.
- **Researched, still to build:** Guates Tires, Edward Home Repair. Their research is in the leads' notes.

## 2026-12-14 — Build batch CA-4 (11 sites, San Bernardino electricians, cleaners and four earlier leads)

- **Searches:** plumber, electrician, roofing contractor, house painter and house cleaning in San Bernardino. They added 42 leads with no Website button on the search card (0 plumbers, 16 electricians, 6 roofers, 8 painters, 12 cleaners). The list now has 206 leads, 115 of them High priority. Every plumber that loaded (22) shows a Website button. Raw results are in `leads/california/raw/2026-12-14_san-bernardino_*.txt`.
- **Browser changes:** with the pane hidden, the results list stopped at 10–22 cards whatever the script did, so the searches were scrolled with real wheel scrolls in batches. Google listings also dropped their `<h1>`, so `listing_research.js` now waits for the Overview tab and reads the name from it, and each listing needs a tiny screenshot before the snippet or the hidden pane never draws it. `docs/CALIFORNIA.md` has the new steps.
- **Research:** 12 listings were read in the built-in browser. All 12 show no website, a phone and no closed status. Services, headlines and review text come from each listing's topic chips and first reviews, e.g. Marcela's "deep cleaning" (28 reviews), ESC's punctuality (8) and A & M's "trustworthy" (9). Staff are named only where reviewers name them: Alejandra (Sabrina and J), Emma (Maid In Heaven), Natalie, Eric (ESC), Devon (DHAL), Rodrigo (A & M), Dennis/Denny (V & P). No listing showed four short reviews, so there are no quote rows.
- **Built:** Marcela's House Cleaning, Sabrina and J Housekeeping, Maid In Heaven Home Cleaning, Natalie's House Keeping, ESC Electrical, Rivas Electric, Guates Tires, Edward Home Repair, DHAL Services, A & M Auto Service and V & P Auto Repair. The cleaners, electricians, DHAL and Edward have no street number on the listing, so their pages say "Comes to you".
- **Photos:** Pexels searches matched to each business: kitchen and oven cleaning for Marcela's, carpet vacuuming for Sabrina and J's rug work, sinks and mirrors for Maid In Heaven, mopping for Natalie's, a home EV charger and a breaker panel for ESC, a car charging station and an outlet for Rivas, a tire check and tire pressure for Guates' TPMS and patch work, laminate flooring and drilling for Edward, a light fitting and an eaves camera for DHAL, a diagnostic tool for A & M and dashboard A/C controls for V & P. Many auto photos were already used, so those came from deeper in the results. The reuse check passed and all 22 images loaded in the browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported nothing on the 11 pages besides the known intentional `DIV.hero-img` bleed.
- **Fix — older pages kept their look:** the first rebuild changed the palette, hero and details of 20 earlier California pages, because looks were picked by list position and four of this batch's leads sit earlier in the list. Each site now has a `look` number (its build order). `build_ca.py` picks the look from it and renders `sites_ca.py` in that order, which also fixes `build_flagship.vary()`. After the fix every earlier page rebuilt byte-for-byte the same.
- **Flags:** Marcela's is listed at a home address in **Fontana**, not San Bernardino, so its lead's city is now Fontana and its page says "Fontana and nearby". ESC, Rivas and Sabrina and J use 951 numbers; DHAL uses a 714 number. Maid In Heaven's Google hours show Sunday as 12 AM–6 PM, and the page notes the hours are as listed. Google lists A & M as "Mechanic" and Sabrina and J as "Janitorial service". Marcela's and Riverside Disinfecting list "Open 24 hours".
- **Researched, not built:** Riverside Disinfecting Services (no website, 951 number). Its reviews are mostly about commercial disinfecting and the listing shows only two topic chips, so it was left for a later run. Its note is in `leads.json`.
- **Skips:** none this run.

## 2026-12-15 — Build batch CA-5 (8 sites, San Bernardino taquerias and nail salons)

- **Searches:** taqueria and nail salon in San Bernardino (80 and 62 cards loaded). They added 134 leads; the list now has 340. Raw results are in `leads/california/raw/2026-12-15_san-bernardino_{taqueria,nail-salon}.txt`. Three nail results whose names put them in Redlands, Rancho Cucamonga and Chino were left out of the raw file. Bakery and hair salon are still unticked for the next run.
- **Card filter doesn't work for these searches.** Restaurant cards show "Order online" or "Check wait time" and never a Website button, and nail cards showed none either, so `maps_extract.js` returned every card. These 134 leads are unfiltered: chains such as El Torito and Ojos Locos are in the list. The new food leads carry a note saying to check the listing first. In this run, 3 of 13 listings checked had their own website. A faster per-card website check by fetching Google's place data from the page was blocked by auto mode, so it wasn't used.
- **Research:** 13 listings read in the built-in browser. The review-text selectors returned no review bodies on most listings this run (only topic chips), so no page has a quote row; the review text comes from the chips.
- **Built:** Ricos Tacos Latortillera (Instagram only), Gorditas Estilo Aguascalientes (Facebook only), Tacos El Lagunero (Instagram only), Tacos El Calentano, Tacos Arandas (Facebook only), Smiley Nails, Arden Nails (reviewers name Irene) and Hermosa Nails & Spa (Instagram only). Food pages use "Menu" and "Call ahead"; nail pages use "Call the salon".
- **Photos:** Pexels searches matched to each business: hand-pressed tortillas and a grill for Latortillera, gorditas and a comal for Gorditas, birria with consommé and street tacos for El Lagunero, a night taco vendor and al pastor for El Calentano, a grilled burrito and a shrimp cocktail for Arandas, a manicure and nail art for Smiley, a pedicure and a manicure for Arden, and acrylic application and nail painting for Hermosa. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 found nothing on the 8 pages besides the known `DIV.hero-img` bleed. Older California pages rebuilt unchanged.
- **Flags:** Tacos El Lagunero is listed in **Muscoy**, so its lead's city is Muscoy, and it is open only Saturday and Sunday. Gorditas uses a 951 number and shares 999 N Waterman Ave with Mia's Kitchen and Mi Lupita (the page says so). Latortillera shares 499 W Orange Show Rd with Tacos La Baja, and reviewers call it a taco truck. El Calentano opens only in the evening (6–11 PM, until midnight Fri–Sat).
- **Skips:** Tacos and Mariscos Panza Verde (no phone on the listing), Carnitas Michoacan #1 (carnitasmichoacan1.com), Bloom Nails Spa (bloomnailsspaca.com, listed in Colton), Palm Nails (nailsites.com page, listed in Highland), Diamond Nail Shop (listing shows a www-cafe.com page as its website).
- **Researched, not built:** Polish Nail Bar: no website and has a phone, but no hours and only four small topic chips.

## 2026-12-16 — Build batch CA-6 (12 sites, Rialto auto, tire and body)

- **Searches:** bakery and hair salon in San Bernardino (60 and 100 cards loaded), then auto repair and auto body shop in Rialto (64 and 63). They added 144 leads; the list now has 484. Raw results are in `leads/california/raw/2026-12-16_*.txt`. San Bernardino is now fully ticked, and Rialto has its first two searches done.
- **Card filter:** as with taquerias and nails, bakery and hair salon cards never show a Website button, so those 103 leads are unfiltered and need a listing check before building. Left out of the raw files: chains (Cinnabon, Winchell's, Kahala, Great Clips, Supercuts, Cookie Cutters), non-bakery categories (ice cream, deli, coffee, grocery, beauty supply, nail salon) and results with addresses in other cities. The Rialto auto searches did filter correctly. The auto body search mostly returned **Fontana** shops (Ceres Ave, Valley Blvd, Slover Ave and so on); those went in under Fontana from a separate raw file, and add_leads kept 2 of them as new.
- **Research:** 14 Rialto listings read in the built-in browser. All 14 show no website, a phone and no closed status. Few listings returned review bodies (3 at most), so no page has a quote row; review text comes from the topic chips. Staff are named only where reviewers name them: Danny (Landa's), Steve (GST), Alex (DPA), Dave, Pilar and Anthony (Daves), Raul (Headlight Restoration Plus).
- **Built (looks 41–52):** Eddies Auto Repair, Landa's Automotive Repair, GST Auto Service Technicians, Martinez Lube & Tune, Lopez Auto Electrical Repair, Manuel's Tires Wheel & Auto, Hector's Smog Check, DPA Transmissions, Vargas Tires & Wheels, Daves Auto Body, Headlight Restoration Plus and GD Cylinder Head & Auto Repair.
- **Photos:** Pexels searches matched to each shop: a pickup under repair and engine oil for Eddies' truck and oil topics, a customer talk and engine work for Landa's, an engine inspection and a timing belt for GST's leak and tune-up work, oil and wheel bolts for Martinez's oil changes and rotations, blade fuses and a battery for Lopez, a truck alignment and an aftermarket wheel for Manuel's, exhaust pipes and paperwork for Hector's, drivetrain parts and gears for DPA, a tire fix and a tire stack for Vargas, spray painting and a hood polish for Daves' paint and correction work, a headlight and a rotary polisher for Headlight Restoration Plus, and a camshaft and a caliper for GD Cylinder Head. The reuse check passed for all 24.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 found nothing on the 12 pages besides the known `DIV.hero-img` bleed. Older California pages rebuilt byte-for-byte the same. Andrew's computer went offline right after the photo searches, so the usual in-browser check that all 24 images load did not run; the ids were read straight from Pexels result pages. Worth a glance on the live pages.
- **Flags:** Vargas uses a 951 number; Headlight Restoration Plus uses a 661 number. Headlight Restoration Plus (Unit 4) and GD Cylinder Head (#1) share 560 W 1st St. Eddies shares 755 W Rialto Ave with Son's of Ramos Auto Care. Google lists Hector's as "Smog inspection station" and Lopez as "Auto electrical service". GST is closed Mondays; Lopez, GD and Headlight Restoration Plus are weekdays only.
- **Researched, not built:** Bob's Auto Services (only three small topic chips, no review text) and Smog & Tune Technicians (fine to build; left out by the 12-site cap). Their notes are in `leads.json`.
- **Skips:** none this run.

## 2026-12-16 — Build batch CA-7 (10 sites, Rialto tires, body, plumbing, smog)

- **Searches:** tire shop, landscaping and handyman in Rialto (89, 76 and 80 cards loaded). They added 51 leads (35 tire and auto, 8 landscaping and tree, 8 handyman); the list now has 535. Raw results are in `leads/california/raw/2026-12-16_rialto_{tire-shop,landscaping,handyman}.txt`. Rialto now has its first five searches ticked; plumber is next.
- **Card filter stopped working for tire shops.** With the pane hidden, the tire-shop cards showed no Website or Directions buttons at all (only a few "Book online" links), so `maps_extract.js` returned all 89 cards. The landscaping and handyman searches did filter (22 and 28 of 76 and 80). Before writing the raw files, chains (American Tire Depot, Les Schwab, Pep Boys, Valvoline, Walmart, America's Tire, Goodyear, Caliber) and cards on streets in other cities (Sierra Ave, Arrow Blvd, La Cadena Dr, Slover Ave, Cedar/Alder/Linden/Locust Ave, five-digit Valley and Foothill addresses, and Ontario, Rancho Cucamonga, Fontana and San Bernardino addresses in the landscaping and handyman lists) were left out. Treat every tire lead from this run as unfiltered: in this run, 9 of 18 listings checked had their own website.
- **Research:** 18 listings read in the built-in browser. Listings returned at most three review bodies, so no page has a quote row; review text comes from the topic chips. Staff are named only where reviewers name them: Alex (Original), Paco (California Tires #2), Edgar (Handypro).
- **Built (looks 53–62):** Latino's Best Tires, 1st Street Collision, Vallarta Tires Service, Original Tires & Wheels, California Tires & Wheels #2, Sebastian's Custom Wheels & Tires, Handypro Home Service, Hernandez Tire & Wheels, Rialto Tires (Instagram only) and Smog & Tune Technicians (researched in CA-6).
- **Photos:** Pexels searches matched to each business: rows and stacks of used tires for Latino's, front-end damage and a paint buffer for 1st Street's collision and detail work, tire vulcanizing and an outdoor tire repair for Vallarta, an alloy rim and a pressure check for Original's installs and balancing, custom wheels for California Tires, a lifted truck and alloy wheels for Sebastian's, a sink drain and copper fittings for Handypro, tire changes for Hernandez, a mounted tire and a tire pile for Rialto Tires, and exhaust pipes and engine work for Smog & Tune. Most auto body photos in the first search were already used, so 1st Street's came from a "damaged car bumper" search. The reuse check passed, and all 20 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 found nothing on the 10 pages besides the known `DIV.hero-img` bleed. Older California pages rebuilt byte-for-byte the same.
- **Flags:** Handypro has no street address (page says "Comes to you"), is listed as a Plumber and open 24 hours, and its name resembles the HandyPro franchise brand. Hernandez's listing shows only "Rialto, CA 92376", so its page says "Call for directions". California Tires & Wheels #2 shares 510 E Foothill Blvd and its phone with a second listing named "Hello", and has only two topic chips. Rialto Tires' reviews include complaints about changing prices; its rating is 4.1 (Medium). Latino's Best Tires and Edward's Tires use 2700-block E Foothill addresses, which Google lists as Rialto.
- **Skips (own website on the listing):** Rialto Auto & Muffler (rialtoautoandmuffler.com), Rialto Tire Center (trail66offroad.com), A1 Tire & Wheels (a1tiresandwheels.net), SPACE25 Automotive Care (space25auto.com), Commercial Tire Wholesale (commercialtirectcws.com, listed in Bloomington), Sula Auto Body Shop (sulaautobody.com), All Terrain Garage (allterraingarage.com), Full Throttle Performance (fullthrottleperformanceshop.com), Jack Diesel Repair (jackdieselrepair.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). No new leads were left researched but unbuilt.

## 2026-12-17 — CA-8 (searches only; browser went offline, no sites built)

- **Searches:** plumber and electrician in Rialto (63 and 58 cards loaded). They added 13 leads (5 plumbers, 8 electricians); the list now has 548. Raw results are in `leads/california/raw/2026-12-17_rialto_{plumber,electrician}.txt`. Both queue lines are ticked; roofing contractor is next.
- **Left out of the raw files:** Apex Ontario Plumbing (Kline St, Ontario, 840 number), and electrician-search cards on streets in other cities or already listed: M & J Electric & Auto Repair (993 Valley Blvd), Gregg Electric (W Emporia St, Ontario), Alex Auto Electric (5th St, Bloomington) and Lopez Auto Electrical Repair (built in CA-6). `add_leads.py` also dropped Handypro Home Service (built in CA-7) and three electricians it matched as duplicates.
- **Browser offline:** Andrew's computer stopped answering during the roofing-contractor search (the extractor call timed out, then the device dropped off the bridge). Per the run book, no listings were researched and no sites were built from guesses. Roofing contractor in Rialto is still unticked and should be redone from the start.
- **Flags for the next build run:** Spotless Plumber and IE Plumbing Solutions (both High, 951 numbers, no street on the card) have place ids that don't look like Inland Empire ones; check the listing address before building. GGP Electric and Mr Pro Service use 626 numbers. Most of the new electricians are Low priority (1–5 reviews).
- **Built:** none. **Skips:** none (no listings checked).

## 2026-12-18 — Build batch CA-9 (10 sites, Rialto roofing, painting, cleaning and earlier Rialto leads)

- **Searches:** roofing contractor, house painter and house cleaning in Rialto (68, 56 and 60 cards loaded). They added 45 leads (11 roofing, 13 painting, 21 cleaning); the list now has 593. Raw results are in `leads/california/raw/2026-12-18_rialto_{roofing-contractor,house-painter,house-cleaning}.txt`. Taqueria in Rialto is next.
- **Left out of the raw files:** roofing cards in Colton, Fontana and San Bernardino (Colton Reliable, Viza, Assembled, Jure, George & Sons, BRS, American Roofing Repair, Quality Roof Works, Don's Fontana, Express Roofing of Ontario, Keller), a roof-tile maker (Boral), sheet-metal shops, a truss yard with no phone and a water-damage company; painter cards for powder coating, concrete and other-city streets (Diaz, Premium Painter, Bonanza); and cleaning cards for carpet chains, a Fontana address (Home Cleaning Express), a landfill, a commercial-only cleaner and Kika's (no phone). `add_leads.py` dropped Marcela's, Maid In Heaven, Natalie's, Handypro and Valencia Handyman as already listed.
- **Research:** 13 listings read in the built-in browser. Review text was empty on most listings until a second tiny screenshot; `listing_research.js` now waits for the text and expands "More", and `docs/CALIFORNIA.md` says so. With full reviews, 9 of the 10 pages have a scrolling quote row (all quotes under 15 words, first names only). JV Paint CA showed no review text, so its page uses the topic chips.
- **Built (looks 63–72):** CC Motorsports, P & S Truck Center, Spotless Plumber, IE Plumbing Solutions, JV Paint CA, Reyes Pro Paint & Designs, Blissful Cleaning, Rialto Oil Change & Auto Repair, Huerta's Auto Repair and Instaroof. Staff are named only where reviewers name them: Chris (CC), Edgar (P & S), Jason (Spotless), Gilbert (IE Plumbing), Uriel (Reyes), Jose and Cassandra (Blissful), Sergio (Instaroof).
- **Photos:** Pexels searches matched to each business: a motorcycle tire and engine for CC's tire and valve work, truck-engine repair for P & S, a pipe under a kitchen sink and a kitchen faucet for Spotless's leaks and drains, a bathroom faucet and a shower head for IE Plumbing's fixture work, roller painting for JV, roof repair and terracotta tiles for Reyes, an empty room and a vacuum for Blissful's move-out cleans, oil pouring and a dipstick for Rialto Oil Change, coolant and an open engine bay for Huerta's overheating work, and re-roofing and shingles for Instaroof. Most oil-change photos were already used, so Rialto Oil Change's came from deeper in a "motor oil" search. The reuse check passed and all 20 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 10 pages. Flags were the known `DIV.hero-img` bleed and `A.quote` / `BLOCKQUOTE.review-body` on the pages with a quote row; those are the cards of the horizontally scrolling review track (page overflow is 0), and older pages with a track (e.g. 43s Mufflers & Brakes) show the same. Older California pages rebuilt byte-for-byte the same.
- **Flags:** IE Plumbing Solutions has no street address, and its reviewers mention Beaumont and Sun Lakes, so its lead's city is now **Beaumont** and the page says "Beaumont area". Spotless Plumber, JV Paint CA, Reyes Pro Paint, Blissful Cleaning and Instaroof list no street (pages say "Comes to you"); for these the map position is only the search view, so they stay under Rialto. Reyes Pro Paint uses a 213 number, is listed as a "Construction company" and is mostly about roofing; Spotless, IE Plumbing and JV Paint use 951 numbers. Blissful Cleaning lists no hours (page says to call) and is listed as "Janitorial service". P & S is listed as a "Truck parts supplier". Rialto Oil Change is rated 4.1 with several 1-star reviews about upcharges. Spotless, Instaroof and Reyes (weekdays) list "Open 24 hours".
- **Skips (own website on the listing):** Quality Tire Auto Service (qualitytireone.com), Marquez Truck Repair Inc (marqueztruckrepairinc.com), Route 66 Window Tint, Audio & Auto Glass (route66tintnaudio.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Next High-priority candidates are the new Rialto painters and cleaners (mostly Medium) and the remaining Rialto queue searches.

## 2026-12-18 — Build batch CA-10 (10 sites, Rialto taquerias, bakeries and barbers)

- **Searches:** taqueria, bakery and barber shop in Rialto (53, 80 and 61 cards loaded). They added 75 leads (27 food, 13 bakery and donut, 35 barber); the list now has 668. Raw results are in `leads/california/raw/2026-12-18_rialto_{taqueria,bakery,barber-shop}.txt`. Nail salon in Rialto is next.
- **Card filter:** as before, food, bakery and barber cards never show a Website button, so all three searches came back unfiltered. Left out of the raw files: cards on other-city streets (Sierra Ave, Valley Blvd, Merrill Ave 16xxx, Arrow Blvd, Citrus Ave, Cedar Ave/Pl, 16xxx–17xxx Foothill Blvd, Mt Vernon Ave, La Cadena Dr, Washington St, Waterman Ave, N E St, Highland Ave, State St, Rancho Ave, Slover Ave, Cherry Ave, 2838–2878 W Rialto Ave), chains (Chronic Tacos, Alberto's, Viva Villa, Mochinut, Corky's, Yum Yum, Panera, Cinnabon, Stater Bros, Food 4 Less, Cardenas, Supercuts, La Michoacana, IHOP, Coffee Bean), and non-matching categories (coffee shops, a party store, a nightclub, a grocery, a breakfast cafe, manufacturers).
- **Research:** 15 listings read in the built-in browser. **Review text now loads reliably after one real wheel scroll on the panel** (`computer` scroll at (180, 500), 5 ticks, wait 2 s, tiny screenshot), then re-reading the review cards; all 10 pages have a scrolling quote row (quotes under 15 words, first names only). `docs/CALIFORNIA.md` says so.
- **Built (looks 73–82):** Sazon It: Mexican Grill, Speedway Mex Grill, Panaderia Guadalajara, Donut Delicious Coffee Shop, Honeycomb Donuts, Donut Palace (folder `donut-palace-rialto`), Barbershop Legends 2, Kinggdomcutzz Barbershop (theCut booking page only), Five Star Barber Studio (Squire booking page only) and It's About Time Barbershop. Barbers are named only where reviewers name them.
- **Photos:** Pexels searches matched to each business: a molcajete and carne asada for Sazon It, a chili burger and cheese fries for Speedway, conchas and bread rolls for Panaderia Guadalajara, croissant sandwiches and glazed donuts for Donut Delicious, a donut assortment and crumb muffins for Honeycomb, donut holes and iced Thai tea for Donut Palace, a boy's haircut and clippers for Legends 2, a beard trim and a clipper cut for Kinggdomcutzz, a barbershop interior and a boy's trim for Five Star, and a vintage barbershop and a clipper cut for It's About Time. The reuse check passed and all 20 images loaded in the built-in browser.
- **Fix — invisible headline line:** in the palette whose star colour equals its accent (#E0531F), the "block" hero paints h1 line 2 in the background colour, so it disappeared. This hit Sazon It and four older pages (Franklin Auto Repair, Natalie's House Keeping, Eddies Auto Repair, California Tires & Wheels #2). `build_ca.py` now uses the ink colour for that case only; those four pages changed in that one CSS variable and nothing else.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0).
- **Flags:** Speedway Mex Grill: a reviewer mentions "the Riverside Ave location", so there may be other locations; a few recent reviews complain about quality. Panaderia Guadalajara: one 1-star reviewer says it was closed during listed morning hours (page shows Google's hours). Five Star Barber Studio: a "Five Star Barber Shop 2" is listed in Fontana. Barbershop Legends 2: the sister listing Barbershop Legends (1244 W Baseline Rd) was not checked. Panaderia's listing address reads "1149 Riverside Ave"; the page uses N Riverside Ave.
- **Researched, not built:** El Calentano Restaurant (Facebook only, no hours, one hygiene complaint) and Birrieria y Taqueria Los Güeros #6 (Clover ordering page; part of a numbered group that may have a website). Notes are in `leads.json`.
- **Skips (own website on the listing):** SaborYucateco (saboryucatecoca.com), Bridge City Donuts (bridgecitydonuts.com), Enhanced Barberstudio (enhancedbarber.com).

## 2026-12-18 — Build batch CA-11 (12 sites, Rialto nails and hair, Colton auto)

- **Searches:** nail salon and hair salon in Rialto (75 and 90+ cards loaded), then auto repair in Colton (64). They added 89 leads (24 nail, 28 hair and barber, 37 Colton auto, tire, body and smog); the list now has 757. Raw results are in `leads/california/raw/2026-12-18_{rialto_nail-salon,rialto_hair-salon,colton_auto-repair}.txt`. **Rialto is now fully ticked**; Colton has its first search done, and auto body shop in Colton is next.
- **Card filter:** as before, nail and hair cards never show a Website button, so both Rialto searches came back unfiltered (100 and 99 lines); the Colton auto search did filter (54 of 64). Left out of the raw files: cards on other-city streets (Sierra Ave, Citrus Ave, Cypress Ave, Valley Blvd, Arrow Blvd, Merrill Ave, Slover Ave, 15xxx–17xxx Foothill/Baseline, Sierra Lakes Pkwy, Mt Vernon Ave and W Base Line St for Rialto; S Mt Vernon Ave, Inland Center Dr, Mill St, Athol St, Redlands Blvd, Club Way and W Valley Blvd 1600-block for Colton), 2814–2830 W Rialto Ave (as in CA-10), chains (Supercuts, Ulta, Great Clips, Sport Clips, Sola), beauty-supply stores, pet groomers, eyebrow-threading bars, beauty schools, a mall, truck-parts and truck-accessory stores, an ATV shop, and cards with odd place ids or no phone and no reviews.
- **Research:** 14 listings read in the built-in browser; with the panel wheel-scroll from CA-10 every one returned review text, so all 12 pages have a scrolling quote row (quotes under 15 words, first names only). Staff are named only where reviewers name them: Alan and his dad (Orozco), Judith and Raisa (Alys), Oscar, Nelly, Rosie and Elena (Prescilla's), Anabel (Proshop), Emily, Nhu and Nancy (Serena), Jaime (La Cadena), Janet and Ivan (Summer), Lino (Grande), Hernando, Olga, Maria and Maribel (Reny's), Ramona (A Fresh Start).
- **Built (looks 83–94):** Colton Orozco Auto Repair, Alys Beauty Salon, Oscar's Auto Care & Smog Services (folder `oscars-auto-care-smog`), Prescilla's Beauty Salon, Proshop Automotive, Serena Nails (Facebook page only), La Cadena Smog Check, Summer Nails & Spa, Grande Auto Body, Hair By Reny's, Maldonado Tires and A Fresh Start Beauty Salon.
- **Photos:** Pexels searches matched to each business: undercarriage inspections for Orozco, foil highlights and a wet-hair comb for Alys, a car battery and an exhaust for Oscar's battery and smog work, a blonde comb-out and hair dye for Prescilla's, engine work for Proshop's truck and maintenance jobs, nail extensions and acrylic nails for Serena, exhaust pipes for La Cadena, a pedicure and a manicure for Summer, a dented panel and a scratched door for Grande, a haircut-and-beard session and a men's cut for Reny's, a tire repair and used tires for Maldonado, and loc styling for A Fresh Start. Most auto-repair, smog and body-shop photos in the first searches were already used, so several came from second searches ("car fender dent", "tire balancing machine"). The reuse check passed and all 24 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 12 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Older California pages rebuilt byte-for-byte the same.
- **Flags:** A Fresh Start Beauty Salon lists **no hours** (page says to call). Hair By Reny's is listed as "Beauty salon" but is mostly a barber; one reviewer calls it "Remy's Barber & Beauty Services". Oscar's shares 1315 N Mt Vernon Ave with TWL #2 Tire Center. Proshop is weekdays only, and one reviewer says its prices run a bit higher than nearby shops. Prescilla's has a 1-star review saying the in-shop price was higher than the phone quote; Alys has two 1-star reviews about how customers were treated. Maldonado Tires is open seven days. Alys, Prescilla's and Hair By Reny's are listed as "Beauty salon", La Cadena as "Smog inspection station".
- **Skips:** Dorita's Nails (doritasnails.com), Rainbow Nails & Spa (listing shows a placeyes.top directory page as its website, same rule as Diamond Nail Shop's www-cafe.com page).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Next High candidates: the remaining Colton auto leads (Philly Smog Check, Colton Tires, Solis, Trevago, Colton auto electric) and the Rialto barbers and salons from CA-10/CA-11.

## 2026-12-18 — Build batch CA-12 (10 sites, Colton auto, tire, machine shop and handyman)

- **Searches:** auto body shop, tire shop, landscaping and handyman in Colton (13, 55, 89 and 60 cards loaded). They added 12 leads (0 body, 5 tire, 3 landscaping, 4 handyman); the list now has 769. Raw results are in `leads/california/raw/2026-12-18_colton_{auto-body-shop,tire-shop,landscaping,handyman}.txt`. Colton now has its first five searches ticked; plumber is next.
- **Card filter:** the auto body search filtered (7 of 13) but every result was already listed, so it added nothing. The tire-shop cards showed no Website buttons, so that search came back unfiltered (55 lines). The landscaping and handyman searches spread over a very wide map (zoom 2 and 9), so most cards were in other cities. Left out of the raw files: chains (America's Tire, Big Brand, Les Schwab, Jiffy Lube, Walmart, Quick Lane), a truck-accessory store, cards on other-city streets (Arrow Blvd, Sycamore Canyon Blvd, S Iowa Ave, Mill St, Waterman Ave, Foothill Blvd, Cedar Ave, Lilac Ave, 1xxxx Valley/San Bernardino Ave, low-number N Mt Vernon Ave and 5th St in San Bernardino, S Muscott St, Redlands Blvd, Newport Ave in Grand Terrace, Ontario and Fontana streets), a paving contractor, the city's public works office, an irrigation supplier, and cards with no phone, no reviews or far-away place ids.
- **Research:** 17 listings read in the built-in browser; with the panel wheel-scroll every one returned review text, so all 10 pages have a scrolling quote row (quotes under 15 words, first names only). The `maps_extract.js` and `listing_research.js` snippets were loaded into `localStorage` with a `fetch` of the repo's raw GitHub files on google.com; pexels.com blocks that `fetch` (CSP), so the Pexels snippet was pasted in, along with the repo's used-photo id list so the snippet could drop used ids on the page. Staff are named only where reviewers name them: Héctor and his sons (Colton Auto Electric), Pancho (Solis), Marvin (Trevago), Edgar (Amcal), Adolfo and his dad (Fofos), Hector (Arias), Alex (TWL #2), Mingo (Mingo's).
- **Built (looks 95–104):** Colton auto electric & repair, Solis Auto Repair (folder `solis-auto-repair-colton`), Trevago Auto, Philly Smog Check, Colton Tires, Amcal Automotive, Fofos Off-Road, Arias Handyman Services, TWL #2 Tire Center and Mingo's Transmissions. TWL #2 and Mingo's are Medium priority; they were added because the High list for Colton ran out after the skips.
- **Photos:** Pexels searches matched to each business: an alternator repair and engine work for Colton Auto Electric, undercarriage work for Solis, an engine check and a diagnostic tablet for Trevago's troubleshooting, an exhaust pipe and an OBD scanner for Philly Smog, a truck alignment and a tire change for Colton Tires, a piston rod and a crankshaft install for Amcal's machine work, a lifted pickup and an off-road tire for Fofos, a light-fixture install and a power drill for Arias, a pile of used tires and a tire change for TWL #2, and gears and a manual shifter for Mingo's. Most truck-engine, smog and tire photos in the first searches were already used. The reuse check passed and all 20 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Older California pages rebuilt byte-for-byte the same.
- **Flags:** Arias Handyman Services lists **no street** and uses a 951 number, and its listing's map position is in the **Perris/Menifee area**, not Colton; the page says "Comes to you" and the lead stays under Colton (where the search found it) until someone confirms. Fofos Off-Road uses a **714** number. Solis Auto Repair lists **no hours** (page says to call); one 1-star review says the price doubled at pickup. TWL #2 shares 1315 N Mt Vernon Ave with Oscar's Auto Care (built in CA-11) and has three 1-star reviews about chipped rims during patches. Mingo's (462 Fogg St) is next door to Colton auto electric (464 Fogg St) and has mixed reviews (three 1-stars about delays and a failed rebuild). Amcal is listed as "Auto machine shop", Philly Smog as "Smog inspection station", Trevago as "Mechanic". Colton Tires has 1-star reviews about an alignment price and a wrong-size tire.
- **Skips (own website on the listing):** Garcia's Tire Shop (garciastires.com), CJ Tire Shop (cjtireshop.net), Prostop Auto & OFF-ROAD (prostopautooffroad.com), Elite Tires and Auto Repair (elitetires1.com), Jr's Garage, LLC in Rialto (jrsgarage.net).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). The remaining Colton leads are mostly Medium and Low (J & F Auto Repair, Fender Benderz, Toro's Auto); the next run should start with plumber, electrician and roofing contractor in Colton.

## 2026-12-18 — Build batch CA-13 (10 sites, Colton trade searches, Redlands/mountain painters and cleaners, Rialto barbers and salons)

- **Searches:** plumber, electrician, roofing contractor, house painter and house cleaning in Colton (38, 38, 38, 37 and 36 cards loaded). They added 20 leads (2 plumbing, 4 electrical, 1 roofing, 5 painting, 8 cleaning); the list now has 789. Raw results are in `leads/california/raw/2026-12-18_colton_{plumber,electrician,roofing-contractor,house-painter,house-cleaning}.txt`. Colton now has ten searches ticked; taqueria is next.
- **Card filter:** the trade searches opened at a very wide map (zoom 8–10), so most cards were in other cities. Left out of the raw files: cards on Grand Terrace streets (Vivienda Ave, Van Buren St, Pascal Ave, 12xxx Mt Vernon Ave), Ontario, Riverside, San Bernardino and Rialto streets (Kline St, Philadelphia St, Vine St, Ontario Blvd, G St, Lugo Ave, Norman Rd, Lassen Ave, Clifford Ave, Arrowhead Ave, 6th St, W Rialto Ave), Apex Ontario Plumbing (840 number, as in CA-8), a power plant (Colton Power LP), a drywall contractor, dry cleaners, Dianas house (no phone), and painter cards with far-away place ids and no reviews. `add_leads.py` dropped IE Plumbing Solutions, JV Paint CA and Natalie's House Keeping as already built.
- **Research:** 20 listings read in the built-in browser; with the panel wheel-scroll every built page has a scrolling quote row (quotes under 15 words, first names only). The `maps_extract.js` and `listing_research.js` snippets were loaded with a `fetch` of the raw GitHub files on google.com; the Pexels snippet was pasted in, and the used-photo check was done in the shell.
- **Built (looks 105–114):** Christina's Housekeeping, Redlands Painting, Robinson Painting, Stars Home Sweet Home Cleaning (folder `stars-home-sweet-home-cleaning`), Abs BarberStudio 8.0 (Acuity booking page only), Blessed Nation Barber Studio (Setmore booking page only), T-Nails & Spa, Loan's Beauty & Barber Shop, Maggi's Beauty and Barber Salon and Barbershop Legends. Staff are named only where reviewers name them: Christina (Christina's), Steve (Redlands), Johnny (Robinson), Star (Stars), Karlos, Kevin, Danny, Leo and Lionel (ABBS), Danny, Alexis, Lex, Ivan and Mario (Blessed Nation), Tom, Lee and Jacqueline (T-Nails), Loan (Loan's), Martha, Denise and Perla (Maggi's), Chris, Benji, Franco, JD and Firme (Legends).
- **Photos:** Pexels searches matched to each business: a wooden cabin interior and bed-making for Christina's cabin and rental cleans, exterior wall painting and a painter on a ladder for Redlands, blue kitchen cabinets and a paint-swatch fan for Robinson's cabinet and colour work, a gloved kitchen-counter clean and a glass shower for Stars, a boy's haircut and precise styling for ABBS, a clipper cut and a young man's trim for Blessed Nation, polka-dot and geometric nail art for T-Nails' custom designs, scissor and clipper cuts for Loan's men's and women's cuts, colour application and a dye shelf for Maggi's colour work, and a straight razor and a clipper cut for Legends. The reuse check passed and all 20 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Older California pages rebuilt byte-for-byte the same.
- **City changes (from the listing, not guesses):** Christina's Housekeeping → **Lake Arrowhead** (pin and reviewers in Lake Arrowhead, Crestline, Running Springs; page says "Lake Arrowhead area"). Redlands Painting → **Redlands** (pin and reviewers in Redlands and the mountains). Robinson Painting → **Redlands** (service-area pin near Lakeview; the only reviewer who names a place has a Craftsman home in Redlands — confirm). T-Nails & Spa → **Bloomington** (listing address 1061 Bloomington Ave, Bloomington 92316).
- **Flags:** Stars Home Sweet Home Cleaning has no street and a useless service-area pin (zoom 8, off the Orange County coast); no reviewer names a place, so it stays under Colton and the page says "Comes to you". Loan's is closed Sundays on Google, but a reviewer says it opens Sundays 10 AM–6 PM; the page shows Google's hours. Barbershop Legends shares its name with Barbershop Legends 2 (CA-10) but the listing doesn't say they're related, and a reviewer says it's cash only. Low reviews: Redlands Painting (1-star, 100-year-old building), Maggi's (1-star, highlights), Blessed Nation (2-star, uneven cut), T-Nails (2 and 1 star), Legends (2-star). Maggi's is listed as "Beauty salon", Christina's as "Cleaners".
- **Researched, not built:** Gent's Barbershop Rialto (Squire booking page only, but a reviewer mentions "the other gents barbershops", so it may belong to a group with a website; same rule as Los Güeros #6).
- **Skips:** New Era Barber Studio (newerabarberstudios.com), King of Kings Barber Shop (kingofkingsbarbershop.net), Lucien Nail & Spa (luciennailspa.com), L&S African hair braiding (lsafricanhairbraiding.com), A Cut Above The Rest Rialto (haircutsrialto.com) — own websites; Inland Empire Tire Services (no phone on the listing); Sunrise Nails & Spa (the listing is in Upland, not Rialto).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Remaining High candidates are the Rialto barbers and salons (Royal Hair Salon, Blendz, Flight fadez, EMPIRE CUTZ, Minor Goods, IT GIRL SUITES, RARE IE, Bridge City Barbers); the next run should start with taqueria, bakery and barber shop in Colton.

## 2026-12-20 — Build batch CA-14 (11 sites, Colton taquerias, donuts and barbers)

- **Searches:** taqueria, bakery and barber shop in Colton (102, 52 and 122 cards loaded). They added 71 leads (33 food, 6 bakery and donut, 32 barber and salon); the list now has 860. Raw results are in `leads/california/raw/2026-12-20_colton_{taqueria,bakery,barber-shop}.txt`. Colton now has 13 searches ticked; nail salon and hair salon are next, then Redlands.
- **Card filter:** as before, food and barber cards never show a Website button, so all three searches came back unfiltered. Left out of the raw files: cards on other-city streets (Barton Rd in Grand Terrace, 18xxx–19xxx Valley Blvd and Cedar Ave/Pl in Bloomington, S Riverside Ave, Foothill Blvd, Baseline Rd and W Rialto Ave in Rialto, Palmyrita Ave in Riverside, low-number N Mt Vernon Ave, S E St, Orange Show Rd, Hospitality Ln, Mill St, Waterman Ave and Highland Ave in San Bernardino, Redlands Blvd in Loma Linda), chains (Del Taco, El Pollo Loco, Alberto's, Jack in the Box, Baker's, La Michoacana, Walmart, Food 4 Less, Stater Bros, Cinnabon, Mochinut, Hammer & Nails), wholesale bakeries (Rise Baking, Maple Lane on W B St, Mrs Redd's), non-matching categories (an Irish pub, a Pakistani restaurant, a brewery, a mall, a grocery, burger places, a diner, barber-supply stores), and cards with far-away place ids, no reviews or no address.
- **Research:** 15 listings read in the built-in browser. The snippets were loaded with a `fetch` of the raw GitHub files on google.com; the Pexels snippet was pasted in. **Review text:** after `listing_research.js` opens the Reviews tab, two panel wheel-scrolls (5 ticks each, 2 s wait, tiny screenshot) and a short reader that clicks "More" and reads the `.jftiEf` cards returned 10 full reviews every time. All 11 pages have a scrolling quote row (quotes under 15 words, first names only).
- **Holiday hours:** this run fell in Christmas week. Where Google marked a day "Hours might differ", the shown hours are the regular ones and were used. Where it showed **"Holiday hours"** (La Tapatia and Kings Court, Thursday and Friday), the regular hours were not visible, so those days say "Call to check" and the page carries a note. Re-check both after the holidays.
- **Built (looks 115–125):** Hall of Fades Barbershop (Instagram only), Primecut Barbershop, Empire Barber Studio (Booksy only), 25/8 Hitters Barber Studio, Colton Barber Shop, Capillusculture Barbershop, Liz's Barber & Beauty (Instagram only, folder `lizs-barber-beauty`), Kings Court Barber Shop (Vagaro only), El Taquito (folder `el-taquito-colton`), La Tapatia Taqueria y Mariscos and Donut Star Colton. All High priority. Staff are named only where reviewers name them: Eddie, Sergio, Bryan, Fernando, Omar, Ray (Hall of Fades), Rasheed/Rashid, Mohammad, Jamal (Primecut), Eddie, Kevin, Jason (Empire), Alan, Angel, Diego, Adam, Mario, JC (25/8), Patty, Angie, Eddie (Colton Barber Shop), Romeo, Nelson, Isaac, Johnathan (Capillusculture), Liz, Rosy, Miriam (Liz's), Gilberto, Danny (Kings Court).
- **Photos:** Pexels searches matched to each business: a beard line-up and a clipper-and-comb cut for Hall of Fades, a beard trim and a modern shop interior for Primecut, a modern fade and a clipper styling for Empire's fades and designs, a boy with braids and a razor shave for 25/8, a classic barber chair and a pool table for Colton Barber Shop, two boys' haircuts for Capillusculture, a hair-dye application and a boy's cut for Liz's, a smiling boy in the chair and a beard trim for Kings Court, a split burrito and a plated stuffed pepper for El Taquito, a stack of corn tortillas and a Mexican seafood dish for La Tapatia, and iced coffee and a ham-and-cheese croissant for Donut Star. The reuse check passed and all 22 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 11 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Older California pages rebuilt byte-for-byte the same.
- **Flags:** 25/8 Hitters uses a **760** number; reviewers mention a weekday price special (left off the page). Colton Barber Shop's listing zip is **92346** (page shows it as listed), its website field is only a google.com search link, and it has three 1-star reviews. Capillusculture shares Unit H at 1040 S Mt Vernon Ave with MO' CUTZ (also on the list). Liz's (1035 S Mt Vernon Ave H) is across the street from it. La Tapatia: a reviewer hears of a similar place in Fontana. Donut Star is listed open 24 hours; a reviewer says it closed for a while and reopened, and two 1-star reviews are about a late-night staff member. Empire has two 1-star reviews about cuts. El Taquito's listing says it offers delivery (not claimed on the page).
- **Skips (own website on the listing):** Manuelita's Mexican Food (manuelitasmexican-food.com), Churrito Loco (eatchurritoloco.com; a chain with a Moreno Valley location), M.s. Donuts (msdonutscolton.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Remaining Colton High candidates: Tacos El Callejon, El Rey "Express", Cabeza estilo Sinaloa, Hijas de Villa, Al Coyote, Los Portales Meat Market #2, El Pollo Dorado, J & J Donuts, Crown Cuts, Colton Cut, Private Millionaires, Xclusive Blendz, Judith's, Uri's, 3D studio by dhany, Vara's. Next run: nail salon and hair salon in Colton.

## 2026-12-20 — Build batch CA-15 (10 sites, Colton nails and hair, Redlands auto)

- **Searches:** nail salon and hair salon in Colton (62 and 112 cards loaded), then auto repair in Redlands (80). They added 41 leads (8 nail, 15 hair and barber, 18 Redlands auto, tire, smog and glass); the list now has 901. Raw results are in `leads/california/raw/2026-12-20_{colton_nail-salon,colton_hair-salon,redlands_auto-repair}.txt`. **Colton is now fully ticked**; Redlands has its first search done, and auto body shop in Redlands is next.
- **Card filter:** as before, nail and hair cards never show a Website button, so both Colton searches came back unfiltered and carry no phone on the card. Left out of the raw files: cards on other-city streets (Barton Rd in Grand Terrace, 12139 Mt Vernon Ave, Riverside Ave, Foothill Blvd, Baseline Rd and W Rialto Ave in Rialto, Colton Ave in Redlands, low-number N/S Mt Vernon Ave, S E St, Waterman Ave, Hospitality Ln, Mill St, 4th/2nd/9th St and Commercenter E in San Bernardino, Rancho Ave, Pepper Ave 505 S, Ellen St, Camino Real, 1220 E Washington St unit A2 (place id from outside Colton)), Valley Blvd 993 (place id outside the area), chains (Supercuts, Sally Beauty), beauty-supply stores, eyebrow-threading bars, waxing studios, med spas, pet groomers, a banquet hall, a cafe, an Irish pub and a mall; for Redlands, the Loma Linda cards (24xxx–25xxx Redlands Blvd, E Central Ave) and Quick Lane at Raceway Ford (Sycamore Canyon Blvd, Riverside). `add_leads.py` dropped repeats already on the list (Liz's, Capillusculture, Empire, Hall of Fades, Primecut, Colton Barber Shop, Crown Cuts, Colton Cut, Judith's, Vara's and others).
- **Research:** 10 listings read in the built-in browser, all in Redlands. The snippets were loaded with a `fetch` of the raw GitHub files on google.com; the Pexels snippet was pasted in, and the used-photo check was done in the shell. With two panel wheel-scrolls after `listing_research.js` opens the Reviews tab, every listing returned 10 full reviews, so all 10 pages have a scrolling quote row (quotes under 15 words, first names only, no reviewer used twice on a page).
- **Holiday hours:** Google marked Thursday and Friday (Christmas Eve, Christmas) "Hours might differ" on every listing; the regular hours shown were used, and the pages' standard holiday-hours line covers it.
- **Built (looks 126–135):** The Tune Up Clinic (folder `the-tune-up-clinic-redlands`), Kellems Automotive, Foreign Auto Tech, Redlands Auto Repair Pros, Tomas Smog, Gary's Viking Tire & Auto (folder `garys-viking-tire-auto`), Simply Toyota, J & C Transmissions Shop (folder `j-c-transmissions-redlands`), Redlands Muffler and Brake Services (folder `redlands-muffler-brake`) and Atlas Auto Glass. All High priority with a phone. Staff are named only where reviewers name them: Taylor, Rick (Tune Up Clinic), Elias, Blue (Kellems), Ricky, Jacob (Pros), Robert, Jaime (Tomas), Ray, Mike (Viking), Joe (Simply Toyota), Roman, Alex (J & C), Sam, Gus (Atlas).
- **Photos:** Pexels searches matched to each business: an oil-filter change and a dipstick check for the Tune Up Clinic's oil changes, a diagnostic check and a car A/C control for Kellems' diagnostics and A/C work, a classic BMW in a repair garage and a BMW engine block for Foreign Auto Tech, a brake-part finish and an oil-level check for the Pros' brakes and oil work, a vehicle inspection and alloy wheels for Tomas's smog and wheel sales, a tire rack and a wheel being cleaned for Viking, a Toyota engine and two mechanics at an engine for Simply Toyota, a manual gear shifter and gears for J & C, a workshop weld and catalytic converters for Redlands Muffler, and windshield fitting and repair for Atlas. Most tire-repair, exhaust and alignment photos in the first searches were already used. The reuse check passed and all 20 images loaded in the built-in browser.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Older California pages rebuilt byte-for-byte the same.
- **Flags:** Tomas Smog: a reviewer says it is **under new management** (Robert, owner); two 1-star reviews (a smog result the DMV says it never received, a truck that failed twice) and one 4-star saying it costs a little more than nearby stations. It is next door to J & C Transmissions (524 and 526 Texas St). Simply Toyota (1195 W Park Ave) is next door to Redlands Muffler (1165 W Park Ave); Simply Toyota has a 2-star review about $120 of extra work done without asking. Kellems, Foreign Auto Tech, Redlands Auto Repair Pros and J & C each have one 1-star review (fuel pump, A/C, a bumper on the smog shop's steps next door, an uncooperative manager). Atlas Auto Glass lists **no hours** (page says to call) and is listed as "Auto repair shop". The Tune Up Clinic is open seven days. Gary's Viking is listed as "Tire shop", Tomas as "Smog inspection station", Redlands Muffler as "Muffler shop".
- **Skips:** none this run (no listing checked showed a website, a closure or a missing phone).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Remaining High candidates: Pit Stop (Redlands), the new Colton nail and hair leads (Mar Nails Studio, Lee's Nail & Spa, Jennifer Hair & Nails, Isabella's Hair Design, NV361 Salon; phones must come from the listing), and the Colton food and barber leads listed in CA-14. Next run: auto body shop, tire shop and landscaping in Redlands.

## 2026-12-20 — Build batch CA-16 (11 sites, Redlands body/tire/landscaping/handyman searches, Colton nails, hair, barbers and food)

- **Searches:** auto body shop, tire shop, landscaping and handyman in Redlands (29, 28, 28 and 28 cards loaded). They added 8 leads (1 body, 4 tire, 1 landscaping, 2 handyman); the list now has 909. Raw results are in `leads/california/raw/2026-12-20_redlands_{auto-body-shop,tire-shop,landscaping,handyman}.txt`. Redlands now has five searches ticked; plumber is next.
- **Card filter:** the body-shop and handyman cards filtered; tire cards showed no Website buttons, so that search came back unfiltered. Landscaping and handyman opened at a very wide map (zoom 8). Left out of the raw files: Highland and San Bernardino streets (27xxx E 3rd St, 2424 E 3rd St, 25xxx E Baseline St, Cypress St, Sepulveda Ave, Ironwood St, Eucalyptus Dr, N Waterman Ave, E 9th St), Loma Linda (25xxx Redlands Blvd, E Central Ave), Yucaipa Blvd, 1350 E Washington St (Colton), chains (American Tire Depot, Discount Tire, Big Brand, Firestone, Pep Boys, Jiffy Lube, Walmart, Quick Lane, Ramona Tire, Tire Pros), a landscape-supply store, and handyman cards with far-away place ids. `add_leads.py` dropped Nicks Old Car Specialty (already on the list from CA-15) and A&N Landscaping and Brian's handyman services (already built under San Bernardino, Dec 14).
- **Research:** a quick website check (listing's website/phone fields) on 18 listings, then 11 full reads in the built-in browser. The Redlands tire leads mostly had websites, so the run took the remaining High leads from Colton (CA-14/CA-15). With `listing_research.js` plus two panel wheel-scrolls and the `.jftiEf` reader, every listing returned 10 reviews; all 11 pages have a scrolling quote row (quotes under 15 words, first names only).
- **Built (looks 136–146):** Pit Stop (Redlands, folder `pit-stop-redlands`), Mar Nails Studio (Instagram only), Lee's Nail & Spa (folder `lees-nail-spa-colton`), Jennifer Hair & Nails, Isabella's Hair Design, Private Millionaires Barber Studio, Colton Cut Barber Shop (Instagram only), Crown Cuts (folder `crown-cuts-colton`), Judith's Barber & Beauty Salon, Hijas de Villa and El Pollo Dorado & Mexican Food (folder `el-pollo-dorado-colton`). All High priority with a phone from the listing. Staff are named only where reviewers name them: Marisol, Jocelyn (Mar), Sara/Sarah (Lee's), Richie, Christine (Jennifer), Isabel, Rosie (Isabella's), Fabian, Rob, Sebastian (Private Millionaires), Ruben, Eddie (Colton Cut), Judith, Veronica (Judith's), Yesenia (Hijas de Villa).
- **Photos:** Pexels searches matched to each business: a dashboard warning light and an engine check for Pit Stop, false-nail tips and gradient nails for Mar's acrylic overlays and designs, a toenail polish and a spa pedicure for Lee's, a haircut and a manicure for Jennifer's hair-and-nails, a colouring treatment and a wet cut for Isabella's, a stylish cut and a fresh fade profile for Private Millionaires, a fade and a smiling boy in the chair for Colton Cut, a client cut and a trim for Crown Cuts, a smiling child's haircut and a stylist with scissors for Judith's, fish tacos and guacamole for Hijas de Villa, and a rotisserie chicken and husk tamales for El Pollo Dorado. Every oil-change photo in the first search was already used. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 11 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). No older page changed.
- **Flags:** Private Millionaires: the listing shows no website, but a 1-star reviewer mentions "the website and instagram" — confirm before outreach. Crown Cuts lists **no hours** (page says to call). Jennifer Hair & Nails is listed as "Nail salon" but does hair too, and has several 1-star reviews (a long colour job, crooked nails, a slow pedicure). Pit Stop: a reviewer says it changed owners; another calls it "AST Pit Stop"; its 1-stars are about truck rentals and a 2020 repair, and a 2-star says the mechanics are not ASE certified. Lee's: a 4-star says pedicure tubs have no liners. Hijas de Villa: the listing address reads "2671 Reche Canyon Rd #92324" (page uses the street only); a reviewer mentions new owners; the listing says it offers no-contact delivery (not claimed on the page). El Pollo Dorado lists a drive-through and delivery (delivery not claimed); it is next door to Isabella's (1606/1628 E Washington St). Lee's shares the 1705 E Washington St plaza with Al Coyote. Judith's is closed Tuesdays. Holiday weeks: Thursday and Friday showed "Hours might differ"; regular hours were used.
- **Researched, not built:** Los Portales Meat Market #2 (Instagram only, but a numbered location of a group that may have a website; same rule as Los Güeros #6).
- **Skips:** own websites on the listing — S&A Tires and Wheels (syatiresandwheels.com), Buy Any Tires Depot (tireboom.com), Discount Auto and Tire (discountautoandtireservice.com), Pruetts Precision Alignment (pruettsalignment.com), NV361 Salon (nv361salon.com), Xclusive Blendz Club (xclusiveblendzclub.netlify.app), 3D studio by dhany (3dstudiobydhany.com); Econo Lube N' Tune & Brakes (franchise chain).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Remaining Colton High candidates: Tacos El Callejon, El Rey "Express", Cabeza estilo Sinaloa, Al Coyote, La Sexy Michelada, El Paraíso Sinaloense, Mariscos el Camarón Loco #3, Neighborhood Market, J & J Donuts, Uri's, Hip Hop Barber, Vara's (food and salon listings need a phone from the listing). Next run: plumber, electrician and roofing contractor in Redlands.

## 2026-12-21 — Build batch CA-17 (11 sites, Redlands plumber/electrician/roofing/painter/cleaning searches, Colton food, hair and barbers)

- **Searches:** plumber, electrician, roofing contractor, house painter and house cleaning in Redlands (51, 38, 36, 29 and 36 cards loaded; none reached the end of the list). They added 33 leads (6 plumbing, 12 electric, 4 roofing and construction, 3 painting, 8 cleaning); the list now has 942. Raw results are in `leads/california/raw/2026-12-21_redlands_{plumber,electrician,roofing-contractor,house-painter,house-cleaning}.txt`. Redlands now has ten searches ticked; taqueria is next.
- **Map centre:** a plain search opened at zoom 8 near Las Vegas. Adding `/@34.0556,-117.1825,13z` to the end of the search URL kept the results around Redlands. Do the same for each city.
- **Left out of the raw files (streets in Highland, San Bernardino or Loma Linda; the first will come up in Highland's own searches):** Always Ready Plumbing (27035 10th St), RC Electric (27210 E 3rd St), Skyline Painting (7813 Boxwood Ct), Laura's Cleaning (29135 Palm View Ln), Inland Empire Electric (24735 Redlands Blvd), Michael A Jedrysek Electric (25417 Van Leuven St), MJ Roofing (727 E Norman Rd), Beautiful Homes Painting (1200 Coulston), Paint Your Home Professional (2742 Conejo Dr), Clean House Inland Empire (24747 6th St), Forever Spring (888 E Rialto Ave). `add_leads.py` dropped Redlands Painting, Robinson Painting and Brian's handyman services (already built).
- **Built (looks 147–157):** Richards Best Plumbing, Family Electric (folder `family-electric-redlands`), The Don Solutions, 4 Life Cleaning Solutions, Advantage Window & Solar (folder `advantage-window-solar`), Vara's Beauty Salon, Tacos El Callejon, Hip Hop Barber & Beauty, Uri's Beauty & Barber, El Paraíso Sinaloense (Instagram only) and J & J Donuts & Ice Cream. All High priority with a phone from the listing, and all have a scrolling quote row. Staff are named only where reviewers name them: Richard, Miguel (Family Electric), Vinh (The Don), Dorian (4 Life), Jay, Blake (Advantage), Socorro (Vara's), Blanca, Dominique, Florence, Alan, Unc (Hip Hop), Uri, Ernesto, Mike (Uri's).
- **Photos:** Pexels searches matched to each business: a wall water heater and an old exposed pipe for Richards, a home car charger and a pendant light for Family Electric, a kitchen mid-renovation and floor tiling for The Don, an office being swept and a desk wiped for 4 Life, solar panels and a window being cleaned for Advantage, foil color work for Vara's, steak tacos and salsa bowls for El Callejon, a razor edge-up and a fade for Hip Hop, two vintage barber chairs for Uri's, a Mexican soup and a tortilla on the grill for El Paraíso, glazed donuts and ham and cheese croissants for J & J. All 22 were looked at and loaded in the built-in browser before use; ids 7455910 and 7455911 no longer load, so don't pick them. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 11 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Family Electric uses the `block` hero because its red second line was hard to read on the dark photo hero. No older page changed.
- **Flags:** Richards Best: several reviewers call it **A&R Plumbing**, so confirm the trading name; no street on the listing, so Redlands comes from the search only. The Don Solutions has a **470 (Georgia) number**, is listed as "Construction company" and was found in the roofing search, but no reviewer mentions roofing, so the page doesn't either. Family Electric and The Don list residential streets, so the pages say "Comes to you". Tacos El Callejon showed **holiday hours for Thursday and Friday** (Dec 24–25), so those two days say "Call to check"; read them again after the holidays. The other listings showed "Hours might differ" for those days and the hours shown were used. Uri's: older reviews use earlier shop names (Polly's, Rosie's Beauty Hut) and earlier staff, left off the page. 1- or 2-star reviews: Vara's (a 50-minute wait), Hip Hop (unanswered phone, an unhappy cut), Uri's (a woman's cut), El Callejon (an off-tasting taco, foil in a torta), El Paraíso (small portions, a $14 card charge, staff manners), J & J (service one morning).
- **Researched, not built:** El Rey "Express" Mexican Grill (links only a Toast ordering page, but a reviewer saw an "Under New Management" sign, another says the name changed, and no hours were read; check again first).
- **Skips:** own websites on the listing — Sea Bright Solar (its contact link goes to solar4ca.com), Cabeza estilo Sinaloa (taculichicabezaderesestilosinaloaca.com), Al Coyote (alcoyotemexicanrestaurant.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Remaining Colton High candidates: La Sexy Michelada, Chulas Tacos, Mariscos el Camarón Loco #3, Neighborhood Market. New Redlands Medium candidates: Quality plumbing company, Adams Family Plumbing, Discount Plumbing, Golden HQ Cleaning (424 number), Wishy Washy Wash House. Next run: taqueria, bakery, barber shop, nail salon and hair salon in Redlands.

## 2026-12-21 — Build batch CA-18 (11 sites, Redlands taqueria/bakery/barber/nail searches)

- **Searches:** taqueria, bakery, barber shop and nail salon in Redlands (46, 46, 46 and 58 cards loaded; none reached the end of the list). They added 124 leads; the list now has 1,066. Raw results are in `leads/california/raw/2026-12-21_redlands_{taqueria,bakery,barber-shop,nail-salon}.txt`. Only hair salon is left for Redlands. Food, barber and nail cards show no website button at all, so many of these leads will turn out to have a site; the listing check decides.
- **Left out of the raw files:** national and regional chains, bars and cafes that don't fit the search, and results on streets outside Redlands (Loma Linda, San Bernardino, Highland, Mentone, Yucaipa). The Loma Linda ones include 24940–25655 Redlands Blvd and 25526–25749 Barton Rd. Highland's come up in its own searches.
- **Built (looks 158–168):** El Nayar Bakery, Patio Barber Shop, Mr. J's Donut House, Josephine Nails, Yummy Donuts & Sub, HIS Barber Shop, Good Glaze Donuts, Talia's Nail and Spa, Stay Sharp Barbershop, Magic Place Beauty & Barber and Ben's Nails. All High priority with a phone from the listing, and all have a scrolling quote row. Staff are named only where reviewers name them.
- **Photos:** Pexels searches matched to each business (conchas and tamale making, boxed donuts, Thai tea with boba, croissant sandwiches, vintage chairs, beard trims, boys' haircuts, clipper fades, a polish color fan, French tips, pedicures). All 22 were looked at in the built-in browser before use; id 5484947 doesn't load, so don't pick it. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 11 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Josephine Nails uses the `poster` hero because its palette's rating star is near-black and vanished on the dark photo hero. No older page changed.
- **Flags:** El Nayar: several recent 1- and 2-star reviews of the tamales (dry, little meat), mostly at Christmas. Ben's Nails showed Friday as closed for Christmas, so Friday says "Call to check"; read it again after the holidays. The other listings showed "Hours might differ" for Dec 24–25 and the hours shown were used. Patio: a reviewer found the door locked three times during posted hours. Stay Sharp has an 840 number, which is the newer local overlay of 909. HIS: a reviewer met the owner in Covina, so ask whether there is a second shop. Talia's: one 1-star about a pedicure visit with a child. Mr. J's, Yummy and Good Glaze list delivery (not claimed on the pages).
- **Researched, not built:** Huicho's Tacos (a bit.ly menu/order link that was not opened, and recent 1-star reviews), Pretty Nails (four of the first ten reviews are 1-star, one about unsterilized tools).
- **Skips:** own websites on the listing — Best Little Barber Shop (sites.google.com/blbsredlands.com), El Tepeyac Restaurant (eltepeyacca.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6); the Colton and Redlands candidates listed under CA-17. New Redlands High candidates to check: Jenny's Donuts, Abelinos Mexican Food, Taco Shack, Best Nails & Hair, Angel's Nails, DestiNails, D.S.A Nails, Anays Barbershop. Next run: hair salon in Redlands, then the Highland searches.

## 2026-12-22 — Build batch CA-19 (10 sites, Redlands hair salon, Highland auto/body/tire)

- **Searches:** hair salon in Redlands (52 cards loaded), then auto repair, auto body shop and tire shop in Highland (29, 20 and 22). They added 45 leads (27 Redlands hair and barber, 18 Highland auto, body and tire); the list now has 1,111. Raw results are in `leads/california/raw/2026-12-22_{redlands_hair-salon,highland_auto-repair,highland_auto-body-shop,highland_tire-shop}.txt`. **Redlands is now fully ticked**; Highland has three searches done, landscaping is next. Highland searches used `/@34.1283,-117.2087,13z`.
- **Card filter:** hair and tire cards showed no Website buttons (unfiltered, as before); auto repair and body shop filtered. Left out of the raw files: chains (Supercuts, Great Clips, Sola Salons, Quick Lane, Jiffy Lube, Firestone, Big Brand), HAIRAJUKU (606 N Eureka St, place id from outside the area), and San Bernardino streets: 2416–2424 E 3rd St (The Best Auto Repair, Eurotek, Acosta's, Mauro's), 1666 and 2625 E Highland Ave (The pistons, Jump Start, B&L), low-number W/E Highland Ave, N Lugo Ave, Carpenter St, Osbun Rd, Waterman Ave, N Sierra Way and 148 E Baseline St.
- **Research:** a quick website check on 14 Highland High leads, then 10 full reads in the built-in browser (listing snippet, two panel wheel-scrolls, `.jftiEf` reader). Every page has a scrolling quote row (quotes under 15 words, first names only).
- **Built (looks 169–178):** A1 Auto Repair & Smog (folder `a1-auto-repair-smog-highland`), JC's Auto Repair (`jcs-auto-repair-highland`), Locky's Service Garage, All Stars Auto Care Services (`all-stars-auto-care`), Advanced Car Care (`advanced-car-care-highland`), Jay's Auto Body & Repair (`jays-auto-body-repair`), Manuel's Tires Highland (`manuels-tires-highland`), Peta's Car Care, Gma General Collision and America New Tires. All High priority with a phone from the listing. Staff are named only where reviewers name them: Andy (A1), Johnny/JC (JC's), Locky, Ali (All Stars), Jerry (Advanced), Jay, Manuel and Gabriel (Manuel's).
- **Photos:** Pexels searches matched to each business: soap suds and an oil dipstick for A1's free car wash and oil changes, a tread gauge and an engine check for JC's, a cluttered workshop and a hoisted engine for Locky's, a camshaft and an engine bay for All Stars' rebuilds, a shock absorber and a phone diagnostic readout for Advanced Car Care, a scratched panel and a polisher for Jay's, a tire inspection and stacked tires for Manuel's, a Jeep on a lift and engine-part welding for Peta's, a body technician and panel polishing for GMA, a tire alignment and a car on a lift for America New Tires. Most smog, exhaust, brake, paint-spray and tire-repair photos in the first searches were already used. All 20 loaded in the built-in browser; id 9416 does not load, so don't pick it. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). No older page changed.
- **Holiday hours:** A1 showed **holiday hours (closed) for Friday Dec 25**, so Friday says "Call to check"; read it again after the holidays. The other listings showed "Hours might differ" for Dec 24–25 and the hours shown were used.
- **Flags:** Gma General Collision has a **760 number**, no review topics, one misplaced review about a pool and a suite, and a 1-star about a hood returned 15 months later; it shares 27236 E 3rd St with All Stars (Bldg C). **All Stars and Peta's list no hours** (pages say to call). Peta's: reviewers say it mostly services Sheriff's and county public-safety vehicles and may be booked 3+ months out; the page says to ask how far out they are booking. America New Tires: a 1-star says it has a **new owner** and the good reviews date from when George ran it; another says a rim was damaged. Advanced Car Care: one review names Steve and Ryan and calls it "Advance Auto Shop" (left off). Jay's: a 1-star says the entrance is round the back and hard to find, so the page says so. 1-star reviews: A1 (a tire bead job), JC's (a smog test with the engine light on, a costly repair), Locky's (3 hours, no fix), All Stars ($60 plate-light quote), Manuel's (a tire plug, a $550 brake quote). Jay's, Royal Coach and GMA are neighbours on E 3rd St.
- **Skips (own website on the listing):** Plus 1 Performance (plus1tire.com), East Highland Auto Tech (easthighlandautotech.com), TSR Automotive (tsrautoperformance.com), Tire and Auto Depot (tireautodepot.com).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Highland Medium leads: Alvarez Auto Services & Tires, D & T Auto Repair, Ray's Auto Repair, Royal Coach Auto Body, Zapata Tire. New Redlands hair High candidates (phones must come from the listing): Luxe 22, Hairmony, Solace & Sage, Rooted, The Wild Hair, Troux Studio, J Randall, HM Salon and others, plus the CA-17/CA-18 lists. Next run: landscaping, handyman and plumber in Highland.

## 2026-12-22 — Run CA-20 (no sites built: built-in browser went offline; Highland landscaping/handyman/plumber/electrician searches, 9 listings researched)

- **Browser:** the built-in browser on Andrew's computer answered for the Maps searches and all listing reads, then stopped responding at the first Pexels search ("device did not respond", then "not connected to the bridge") and its tools dropped out of the session. Per the run book, no pages were built: photos have to be picked and looked at in the browser. Everything researched is saved in each lead's `note` (status still `new`), so the next run only needs the Pexels step, the specs and the build.
- **Searches:** landscaping, handyman, plumber and electrician in Highland (56, 41, 38 and 30 cards loaded, `/@34.1283,-117.2087,13z`). They added 15 leads (10 landscaping, 1 handyman, 2 plumbing, 2 electric); the list now has 1,126. Raw results are in `leads/california/raw/2026-12-22_highland_{landscaping,handyman,plumber,electrician}.txt`. Highland has seven searches ticked; roofing contractor is next.
- **Card filter:** left out cards on San Bernardino streets (low-number W/E streets, N D St, N F St, N Arrowhead Ave, S Pershing Ave, E Rialto Ave, W Highland Ave, E Highland Ave 1110, Sepulveda Ave, Sonora St, Camellia Dr, Del Rey Dr, E Mill St, N Colorado Ave, E 9th St 1180), Redlands (Mulvihill Ave, Hartzell Ave), E 5th St 24969, Eucalyptus Dr, Ironwood St 5958, Shauna Dr, a small-engine shop, and service-area cards whose place ids point far outside the area (Underestimated Landscaping, Handy Amos, Jg home services, The Handy Guyz, Dad And Son, Ayala, Josh's, Lp plumbing, Emergency Rooter, Ready Set Plumbing). `add_leads.py` dropped A&N Landscaping, Brian's handyman, Edward home repair, Richards Best, RC Electric, Shawn's Electric, Abe's Landscaping and others already on the list.
- **Website checks (listing):** 26 listings. The Redlands hair and nail High leads nearly all have sites, so the run moved to barbers, food and Highland leads.
- **Researched, ready to build (all High, phone from the listing; quotes below are reviewers' own words, first names only, under 15 words):**
  - Rocket 88 Gentlemen's Barbershop (Redlands, 19 E Citrus Ave #205). Old-school shop, music, shaves. Quotes: Marcelo "The best hair cut and shave of my life."; Christopher "She is very friendly and I love the vibe"; Richard "greeted by the sound of old music and smiles."; John "great, old-school barbershop environment, good music, complementary beverages". Photo ideas: straight-razor shave, vintage barbershop.
  - Wilson's Classic Barber Shop (Redlands, 109 Cajon St). Cash only (11), appointment only (6). Quotes: chris "A truly traditional men's barbershop still exists!"; Emmitt "very skilled and friendly barbers"; M "takes his time and does absolute quality work."; Erick "it's a good ol' fashioned barber shop."; William "We're in and out within an hour". Photo ideas: flat top / classic men's cut, barber pole.
  - The Empire Barber Company (Redlands, 217 E State St; Booksy page only). Quotes: Erika "Good vibes great service"; Chloe "Everyone here is genuine and nice."; Lacedupkris "Everyone in this shop is super nice and welcoming!"; Esther "Scott was thorough and helpful." Photo ideas: straight-razor beard line-up, barbershop interior.
  - Anays Barbershop & Salon (Redlands, 1263 Brookside Ave; theCut page only; open 7 days). Quotes: ismael "Guero the Barber is top-tier."; Da "I left feeling sharp and refreshed."; Lucio "Best barbershop in town and the staff is friendly and really cool!"; john "Simple clean and the place has a nice set up. Cuts are great."; C "Great prices, friendly staff, awesome customer service". Photo ideas: a toddler's first haircut, a fade.
  - SolyArt Barbershop (Redlands, 800 E Lugonia Ave D; Facebook page only). Quotes: Abraham "This is your classic, hometown little Barbershop...love this place!"; Jerrod "Great place for a fade and beard trim! Soly hooks it up"; Hyrum "David hooked me up with a great cut."; Vince "Fast, friendly and reliable service". Photo ideas: beard trim, clipper fade.
  - Jenny's Donuts (Redlands, 1711 W Lugonia Ave #105). Vegan donuts are the story (vegan options 40, vegan donuts 29; not the donut holes, ham/bacon items or croissants, per reviewers). Quotes: Ivo "Friendly staff and delicious donuts!"; Mike "Great donuts and wonderful staff."; Kyle "One of the few places out here where I can get crullers!"; Drake "All the donuts are vegan except the donut holes."; Ben "The iced coffee latte is strong". Photo ideas: old-fashioned/glazed donuts, ham and cheese croissant.
  - La Sexy Michelada (Colton, 889 E Valley Blvd). Live music (13), micheladas (11), seafood. Quotes: Kevin "This place is a hidden gem."; Anahi "Got the aguachiles and they were really good and spicy!"; Chris "The Asada nachos were excellent!!"; Jesse "The food was delicious and drinks were on point!" Photo ideas: michelada, aguachile/ceviche.
  - D & T Auto Repair (26035 E Baseline St Ste 3; listing says San Bernardino 92410, on the Highland side; Mon–Fri only). George named by many reviewers. Quotes: Lexi "If he quotes you a price, it'll be what he says of less, never more."; Teddy "they fixed my car quickly and at a fair price."; Caroline "They do great work and the price is affordable."; Mary "good old fashioned good people"; Lynda "His prices are fair". Photo ideas: mechanic under a car, engine repair.
  - Highland Nursery and Topiary (Highland, 26686 Base Line St; **951 number**; category "Plant nursery", found in the landscaping search). Quotes: Carmen "They had lots of beautiful palms to choose from."; Richard "They have a good variety of trees and plants for a small nursery."; Jeanette "Everyone here is polite and very informative."; Kim "they are very helpful and friendly". Photo ideas: avocado or fruit trees in boxes, potted palms. Don't claim delivery (one reviewer had trees delivered).
- **Flags:** **Always Ready Plumbing services 24 hours** (27035 10th St, Highland, 909-723-0339, 5.0 from 58) is reviewed as "A&R Plumbing" with Richard, Jay and Robert, the same as **Richards Best plumbing** (built in CA-17, 909-716-8645). It looks like a second listing of the same business, so it is marked skipped; ask Richard which name and number to use. Rocket 88 and Wilson's are a few doors apart downtown (19 E Citrus / 109 Cajon). Empire Barber Co: two 1-stars about walk-ins and closing early. La Sexy Michelada: a reviewer mentions a $5 card charge. Holiday weeks: every listing showed "Hours might differ" for Dec 24–25; use the regular hours.
- **Skips:** own websites on the listing — Top Nails Spa, Crystal Nails & Spa RDL, Ace Nails And Spa, DestiNails, Hairmony Salon & Spa, Luxe 22 salon, Abelinos Mexican Food, Neighborhood Market (menu site), No Cap Barbershop, Bladez N Shearz, DTR Cuts, Citrus Barber Corp. (786 number), Revive Salon & Barber. Chulas Tacos: no phone on the listing. Always Ready Plumbing: likely duplicate (above). Mariscos el Camarón Loco #3: numbered location, left for a check of the other locations.
- **Tip for next run:** clicking cards from a results page (`feed_research.js`-style) doesn't work while the pane is hidden: the listing never draws. Navigate to each listing's `maps` URL with a tiny screenshot instead. Listings that redirect (Jenny's, La Sexy Michelada) need a second tiny screenshot before the snippet.
- **Next run:** build the nine above first (looks 179–187), then roofing contractor, house painter and house cleaning in Highland.

## 2026-12-22 — Build batch CA-21 (10 sites: the nine CA-20 leads plus Carlos Gutierrez Construction; Highland roofing/painter/cleaning searches)

- **Browser:** the built-in browser answered for the whole run (Pexels, Maps searches and listing reads). The snippets were stored with a `fetch` of the raw GitHub files on google.com and pasted in on pexels.com.
- **Searches:** roofing contractor, house painter and house cleaning in Highland (38, 28 and 36 cards loaded, `/@34.1283,-117.2087,13z`). They added 7 leads (1 construction, 1 painting, 5 cleaning; only Carlos Gutierrez Construction is High); the list now has 1,133. Raw results are in `leads/california/raw/2026-12-22_highland_{roofing-contractor,house-painter,house-cleaning}.txt`. Highland has ten searches ticked; taqueria is next.
- **Card filter:** left out San Bernardino streets (S Lugo Ave, E Norman Rd, W 33rd St, Kendall Dr, W 6th St, Camellia Dr, N Glenview Ave, N Arrowhead Ave, Leroy St, Conejo Dr, E 34th St, Sonora Dr, N F St, N D St, Wall Ave, E Lynwood Dr, E Rialto Ave, E Highland Ave 1677), 2692 Highland Ave Spc 131, dry cleaners (Highland & Palm, Mc Cleaners 7, Town & Country), and cards whose place ids point far away (ABACHERLI, Sugar & Shine). `add_leads.py` dropped Skyline Painting, Clean House Inland Empire, Robinson Painting and Redlands Painting (already on the list).
- **Built (looks 179–188):** D & T Auto Repair (folder `d-t-auto-repair`), La Sexy Michelada, Jenny's Donuts (`jennys-donuts-redlands`), The Empire Barber Company (`empire-barber-company-redlands`; not the Colton Empire Barber Studio), Anays Barbershop & Salon, SolyArt Barbershop, Rocket 88 Gentlemen's Barbershop (`rocket-88-barbershop`), Wilson's Classic Barber Shop, Highland Nursery and Topiary (`highland-nursery-topiary`) and Carlos Gutierrez Construction. All High priority with a phone from the listing, and all have a scrolling quote row (quotes under 15 words, first names only). The Empire Barber Company and Anays were re-read for one more quote each (Michael; Eric and Daniel). Lexi's D & T quote was dropped (15 words).
- **Photos:** Pexels searches matched to each business: a straight-razor beard shave and a vintage barber chair for Rocket 88, a barber pole and a classic cut for Wilson's, a razor beard trim and a bearded client's styling for Empire, a boy's haircut and a clipper cut for Anays (kid-friendly), a beard trim and a clipper cut for SolyArt, assorted donuts and a ham and cheese croissant for Jenny's, a michelada and an aguachile for La Sexy Michelada, two mechanics under cars for D & T, young palms and potted citrus trees for the nursery, a concrete trowel finish and a backyard pool patio for Carlos Gutierrez. All 20 loaded in the built-in browser. Ids 34241984, 34241981 and 34241969 (cruller photos) don't load at the usual jpeg URL, and 6306955 shows a price sign, so don't pick them. Most beard-trim, fade, kid-cut, croissant and under-car photos in the first searches were already used. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 10 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). No older page changed.
- **Flags:** Carlos Gutierrez Construction lists **"Open 24 hours" Mon–Sat** (Sunday closed); the page shows that as listed and says to call for an estimate. Its address is on a residential street, so the page says "Comes to you"; its pin sits nearer San Bernardino than central Highland. One 1-star (a pool contractor's job: cement over old planters, loose pavers). Highland Nursery has a **951 number** and is listed as "Plant nursery"; delivery is not claimed. D & T: listing says San Bernardino 92410 (Highland side). Jenny's: reviewers say the donut holes, ham/bacon items and croissants are not vegan; the page says so; delivery not claimed. La Sexy Michelada: a reviewer mentions a $5 card charge (not on the page). Empire Barber Co: two 1-stars about walk-ins and closing before 7 PM; the page says to call about walk-ins. Wilson's and Rocket 88 are a few doors apart downtown. Holiday weeks: every listing showed "Hours might differ" for Dec 24–25; regular hours were used.
- **Skips:** none this run. The six Low cleaning/painting leads were not researched.
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Highland Medium leads (Alvarez Auto Services & Tires, Ray's Auto Repair, Royal Coach Auto Body, Zapata Tire) and the Redlands/Colton candidates in CA-17–CA-20. Next run: taqueria, bakery, barber shop and nail salon in Highland.

## 2026-12-22 — Build batch CA-22 (11 sites, Highland taqueria/bakery/barber/nail searches)

- **Browser:** the built-in browser answered for the whole run. The snippets were stored on google.com with a `fetch` of the raw GitHub files; `pexels_extract.js` was pasted in on pexels.com. A small website-check snippet (name, category, address, phone, website, closed) was stored as `localStorage.__qc` for the quick checks, and a review-card reader as `__rv` for after the two panel wheel-scrolls.
- **Searches:** taqueria, bakery, barber shop and nail salon in Highland (52, 52, 60 and 52 cards loaded, `/@34.1283,-117.2087,13z`). They added 50 leads (14 food, 7 bakery/donut, 13 barber/hair, 16 nail); the list now has 1,183. Raw results are in `leads/california/raw/2026-12-22_highland_{taqueria,bakery,barber-shop,nail-salon}.txt`. Highland has fourteen searches ticked; only hair salon is left, then Loma Linda.
- **Card filter:** food and barber/nail cards showed no Website buttons (unfiltered). Left out of the raw files: San Bernardino streets (low-number E/W Highland Ave, 1xxx–2xxx E Highland Ave, N Waterman Ave, N/S E St, N Sierra Way, Del Rosa Ave/Dr, Sterling Ave 23xx, N Palm Ave 2130, Mt Vernon Ave, W Base Line St, E 9th St, Inland Center Dr, Orange Show Rd), Redlands (Orange St, Barton Rd, W Colton Ave, San Bernardino Ave 27471, Alabama St, Lugonia Ave, Redlands Blvd), chains (Great Clips, Crumbl, Cinnabon, Winchell's, See's), casino venues (Serrano Vista Cafe, Serrano Spa), sports bars, a produce market and cards with no address. `add_leads.py` dropped Gentlemen's Barbershop By Sol, Juanito's Tacos, Pancho's Kitchen and Taqueria El Tacocho (already on the list).
- **Research:** a quick website check on 20 listings, then 11 full reads (listing snippet, two panel wheel-scrolls, review reader). Every page has a scrolling quote row (quotes under 15 words, first names only).
- **Built (looks 189–199):** Blessings Barber Shop (folder `blessings-barber-shop-highland`), Chop & Stach Barber (`chop-stach-barber-highland`; Facebook page only), ECS Barber + Beauty (`ecs-barber-beauty-highland`), In Style Nail Spa (`in-style-nail-spa-highland`; Facebook page only), Slayy Nails Beauty Bar (Instagram only), Kute Nails (`kute-nails-highland`), Kim's Studio Nails (`kims-studio-nails-highland`), Surreal Salon & Day Spa, Christy's Donuts (`christys-donuts-highland`), 3D Donut (`3d-donut-highland`) and Carnitas La More. All High priority with a phone from the listing. Staff are named only where reviewers name them: Obed (Blessings), Marcus, Moe, Jon, Kim (Chop & Stach), Elizabeth (ECS), Ann/Anh, Lucy (In Style), Gwen, Serena (Slayy), Lena (Kute), Kim (Kim's), Helen, Lorraine, Lynda, Jennifer, Deborah (Surreal).
- **Photos:** Pexels searches matched to each business: a fresh fade and a boy's barbershop cut for Blessings (kid-friendly), a classic barber and a vintage chair for Chop & Stach, foil highlights and a curly cut for ECS, long acrylics and a pedicure for In Style, pink nail art and a pedicure treatment for Slayy, a pedicure and a gloved manicurist for Kute, a gel manicure and an eyebrow treatment for Kim's, a senior woman's trim and a facial for Surreal, iced donuts and an iced mocha for Christy's, glazed donuts and a chocolate glazed donut for 3D Donut (cash only), pulled-pork tacos and a torta for Carnitas La More. All 22 were looked at and loaded in the built-in browser (images.pexels.com doesn't load in the cloud container, so `shot.py` shows the photo boxes empty). Id 39886104 (labelled apple fritters) shows Italian fritters, so it wasn't used. Most fade, beard, kid-cut and nail-polish photos in the first searches were already used. The reuse check passed.
- **QA:** `tools/qa/bugscan.py` at 1440 and 390 reported no errors and nothing missing on the 11 pages; flags were only the known `DIV.hero-img` bleed and the scrolling quote-track cards (page overflow 0). Carnitas La More's first h1 ("by the pound or taco") wrapped to three lines and claimed sales by the pound, which the listing doesn't show; it now reads "Carnitas tacos / and tortas." No older page changed.
- **Flags:** **Slayy Nails has a 951 number.** **Surreal Salon & Day Spa and "Serené salon" (nail salon, 4.6 from 23) share the same phone and address**, so Serené is marked skipped as a likely second listing; ask which name to use. **Chop & Stach:** a reviewer says it is under new management, and a 1-star says Sam and Kim Sandoval no longer run it; the Facebook page is "Chop Stach Vintage Barber". **3D Donut is cash only** (12 reviews; the page says so). Carnitas La More's listing shows a GrubHub ordering ad (not a website); one review places it in Riverside (wrong). Christy's lists delivery (not claimed). Kute Nails: a 3-star says the shop changed owners (from Crissy). 1-star reviews: Blessings (ringworm after a visit, a poor blend; a 2-star turned away a woman's fade), In Style (hygiene, a $90 set that chipped), Kim's (a bleeding cuticle, bumps after a lip wax), Kute (an over-filed manicure). Neighbours: Kute Nails (Ste B) and Carnitas La More (Ste F) at 26498 E Baseline St, Kim's and Manna Dounuts at 7955 Webster St. Holiday weeks: every listing showed "Hours might differ" for Dec 24–25; regular hours were used.
- **Researched, not built:** Sharp Image Barbers (4110 E Highland Ave): its listing's website link goes to a `usayx.top` page that looks auto-generated; confirm with the shop before building.
- **Skips (own website on the listing):** Boss'd Up Barber-Beauty Salon (haircutshighland.com), Four Brothers Morgan Barber Shop (fourbrothersmorganshighland.com), Trendsetter Salon and Day Spa (trendsettersalon.net), Curiel Hair Salon (curielhairsalon.com). Serené salon: likely duplicate (above).
- **Still to build:** Bob's Auto Services (thin listing, from CA-6). Highland High leads not yet checked: Donut Town Highland (Facebook page only, checked), Manna Dounuts and El Potrero (no website on the listing, checked), Fuego Cravings, Taco Joe's, Tacos LA Doña VIP, Cheliz, Rosa Maria's, Mi Cocina, Cuca's, Mariscos Espinoza, The Chocolate Bar; plus the Medium leads and the Redlands/Colton candidates in CA-17–CA-21. Next run: hair salon in Highland, then auto repair, auto body and tire shop in Loma Linda.
