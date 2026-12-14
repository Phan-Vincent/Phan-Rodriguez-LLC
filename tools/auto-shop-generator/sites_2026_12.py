# Build batches from December 2026 (Andrew's session). Run inside build_flagship.py, which execs this file after the
# November entries, so mk(), _two(), _ALT, GM, YB, PX, V and SITES are already defined.
#
# Sources: facts, hours and both ratings come from the research handoff for each row (Google Maps and Yelp, read in a
# browser in November 2026). Yelp quotes were read on each shop's Yelp page in a browser on 2026-12-07. A quote links to
# the exact review by its id when Yelp shows one (a "review highlight"); otherwise it links to the shop's Yelp page with
# a text fragment that jumps to the quoted words. Only positive reviews are quoted, word for word.
# Photos: Pexels free-license photos; alt text follows the photographer's own title.


def _yf(biz, rows):
    """rows: (name, quote, hrid or None). Without an id the link opens the Yelp page at the quoted words."""
    out = []
    for n, q, h in rows:
        url = V.yelp(biz, h) if h else frag(YB + biz, q.strip("…").split("…")[0].strip()[:80])
        out.append((n, "Yelp review", q, url, "Yelp"))
    return V.track(out)


def svc_area(folder, area, city):
    """Service-area business: show the area, not a street address, until the owner says otherwise."""
    s = SITES[folder]
    s["addr"] = f"{area}<br>{city}"
    s["addr_label"] = "Service area"
    s["footer"] = f"{s['short']} · {city}"
    s["find"] = s.get("find") or "Works at your home or business. Call to book a visit."


def lean(folder, place, rating, n, area=None):
    """Sheet-only sites (batch 21): link the exact Google listing; show the rating only when it is 4.0 or better."""
    s = SITES[folder]
    s["maps"] = place
    many = "s" if n != 1 else ""
    if rating and n and float(rating) >= 4.0:
        s["ratings"] = [(f"{float(rating):.1f}", f"Google · {n} review{many}", place)]
        s["rev_text"] = f"Rated {float(rating):.1f} on Google. Open the listing to read what customers wrote."
    elif n:
        s["ratings"] = [("", "Google reviews", place)]
        s["meta_label"], s["rev_big"] = f"Google · {n} review{many}", str(n)
        s["rev_text"] = "Open the Google listing to read what customers wrote."
    else:
        s["ratings"] = [("", "On Google Maps", place)]
        s["meta_label"], s["rev_big"] = "On Google Maps", "New"
        s["rev_text"] = "No Google reviews yet. The listing has the map and the phone number."
    if area:
        svc_area(folder, *area)


def quotes(folder, biz, rows):
    SITES[folder]["track"] = _yf(biz, rows)
    SITES[folder]["extra_js"] = V.CAROUSEL_JS
    SITES[folder].pop("rev_text", None)


_ALT.update({
    7464687: "Two movers in uniform carrying boxes in a bright new home", 20706506: "Movers loading boxes into a truck on a sunny day",
    7019610: "Close-up of truck tires in a garage awaiting maintenance", 6720515: "Auto mechanic working in a vehicle repair garage",
    8478259: "Auto mechanic performing engine maintenance on a car", 4116224: "Mechanic doing maintenance on a car engine",
    34357281: "Car tires stacked with an alloy wheel on top", 13746776: "A man repairing a tire outdoors",
    34261459: "A man repairing a flat tire on a blue truck", 8660855: "A mobile tire repair truck stocked with tires and machinery",
    8985967: "Mechanic in a blue coverall in an auto repair shop", 13065691: "A mechanic in gloves pouring oil into a car engine",
    3807517: "Mechanic checking a car engine in a garage", 8478228: "Mechanic inspecting a car's engine bay and battery",
    6870324: "Smiling auto mechanic inspecting a car", 4315574: "A mechanic working on a car engine with tools",
    18136808: "A car frame being painted white in an automotive shop", 37809560: "A young mechanic polishing a red car in an auto shop",
    21831854: "Mechanic working on vintage trucks", 474: "Mechanic working beneath a classic car in a garage",
    33814734: "Interior of an auto repair shop with cars being serviced", 10490610: "Mechanic checking the engine oil of a car in a garage",
    4116231: "Mechanics repairing cars in an automotive workshop", 8478206: "Mechanic working on a car engine outdoors",
    8985465: "Mechanic in blue overalls inspecting an engine", 7565170: "Mechanic working on a turbocharger in a repair shop",
    8985971: "Mechanic in a blue coverall standing in a repair shop", 13065700: "Gloved hand pouring engine oil into a vehicle",
    8986138: "A white SUV raised on a lift in an auto repair shop", 41253528: "Hand replacing an oil filter under the hood",
    17992463: "Painted car body in an industrial spray booth", 11139244: "Hands using a buffing machine to polish a car",
    6870319: "Mechanic in blue coveralls inspecting car brakes", 4489749: "Mechanic examining a car's undercarriage",
    8478233: "Close-up of a mechanic working on a car engine", 21831855: "Man examining a car engine under the hood",
    6870313: "Mechanic running engine diagnostics in a garage", 8985707: "Mechanic checking a car's oil with a dipstick",
    4488644: "Mechanic working in a garage lit by neon lights", 8478201: "Close-up of hands working on a car engine",
    14916714: "Texture of a gray stucco wall", 4691571: "Close-up of a gray stucco wall",
    34674271: "Arborist in safety gear climbing a tree with a chainsaw", 7509490: "A man pruning tree branches under a clear blue sky",
    38524262: "A handyman installing an outdoor light under a roof overhang", 5691503: "Craftsman using a cordless screwdriver",
    17063686: "Handyman on a ladder with a tool belt, repairing outdoors", 7640990: "Open toolbox with tools and a light bulb",
    5767799: "Handyman on a ladder doing renovation work", 8447885: "Close-up of a utility belt filled with tools",
    6728926: "Gardener mowing a lawn with a push mower", 24595771: "Man trimming a hedge with an electric trimmer",
    5691663: "Man holding a drill while renovating an interior", 5768284: "Man installing a new wooden window with a screwdriver",
})

_ALT.update({8985511: "Mechanic in a blue coverall inspecting a car engine", 34357288: "Stacked car tires showing their tread", 13746772: "Black and white photo of a worker with tools and tires",
             3807277: "A mechanic inspecting a car engine with a flashlight", 8478223: "Close-up of a mechanic working on a car engine", 6870320: "Auto mechanic in blue coveralls with a clipboard",
             14231684: "Person polishing a black car with a buffing machine", 17429096: "Mechanic working on the wheel of an off-road vehicle", 8985970: "White car being serviced in a well-equipped garage",
             12555016: "Mechanics working on a vehicle engine", 5233261: "Worker's hands polishing a car's hood", 6870304: "Mechanic in a blue uniform inspecting car brakes",
             8985519: "Mechanic using a wrench on a car engine", 41253519: "A mechanic checking a car's oil level with a dipstick", 8478232: "A mechanic in overalls fixing a car engine outdoors"})

# ---- Build batch 18, 2026-12-07: the 27 researched rows marked Build or Build, Google only ----

mk("2man-moving-services", dict(hero="photo", ink="#0F1B2D", bone="#F2F4F7", acc="#C2410C", star="#F5B83D", h1="9.4vw", stretch="84%", svc="index", mark="2Man Moving", word="2Man", wordsz="34vw"),
   "2Man Moving Services", "Movers · Ontario and the Inland Empire", ("Moving at 2 AM?", "Someone answers."), "Local, in-state and long-distance moves from Ontario, with packing and storage. The phone is answered 24 hours a day, every day of the week.",
   "(818) 964-3103", "Serving the Ontario area<br>Ontario, CA", "2Man+Moving+Services+Ontario+CA", ["Open 24 hours"] * 7, ("4.8", 85),
   [("Moves", [("Local moves", "Apartments, houses and offices around the Inland Empire."), ("In-state moves", ""), ("Out-of-state moves", "")]), ("Around the move", [("Packing", "Boxes packed and furniture wrapped before it goes on the truck."), ("Storage", "Ask about storage when you book.")])],
   (7464687, 20706506), svc_title="Packed, moved, stored.", svc_nav="Moves", call_label="Call 2Man", about_label="The movers")
_two("2man-moving-services", ("4.8", "Google · 85 reviews", GM + "2Man+Moving+Services+Ontario+CA"), ("4.7", "Yelp · 259 reviews", YB + "2man-moving-services-ontario-4"))
quotes("2man-moving-services", "2man-moving-services-ontario-4", [("Stephanie R.", "Great experience. Professionals!", None), ("Stephen M.", "Amazing team! Everyone involved was very helpful…", None), ("Maribel H.", "Excellent service prompt delivery very helpful and efficient.", None), ("Crystal R.", "…they got everything into their huge truck, and they have a lift gate.", None)])
svc_area("2man-moving-services", "Serving the Ontario area", "Ontario, CA")

mk("quinonez-mobile-svc", dict(hero="block", ink="#16181D", bone="#F3F1EC", acc="#B45309", star="#F2B33D", h1="8.8vw", stretch="80%", svc="rows", rowsz="6.6vw", mark="Quinonez", word="Quinonez", wordsz="19vw"),
   "Quinonez Mobile Svc", "Truck and trailer repair · Cherry Ave, Fontana", ("Trucks and trailers,", "fixed on Cherry."), "Truck and trailer repair on Cherry Avenue in Fontana, open six days. Google reviewers call the mechanics knowledgeable. Call to ask whether the job can be done where your rig is.",
   "(909) 900-0476", "8640 Cherry Ave<br>Fontana, CA 92335", "Quinonez+Mobile+Svc+8640+Cherry+Ave+Fontana+CA", wkh("8:00 AM – 6:00 PM", "7:00 AM – 2:00 PM"), ("4.7", 65),
   [("", [("Trailer repair", "The repair Google reviewers mention most."), ("Truck repair", "Call with the make and what it is doing."), ("Mobile or in the shop", "Ask on the call whether they come to you.")])],
   (7019610, 6720515), about_label="The shop")

mk("arredondos-auto-repair", dict(hero="poster", ink="#1C1917", bone="#F5F2EC", acc="#9F1239", star="#E9B13B", h1="9.6vw", stretch="86%", svc="index", mark="Arredondo's", word="Arredondo's", wordsz="16vw"),
   "Arredondo's Auto Repair", "Auto repair · Merrill Ave, Fontana", ("Honest people.", "Fair prices."), "Auto repair on Merrill Avenue in Fontana, open weekdays. On Google, the same words keep coming up: honest mechanic, honest people, fair pricing.",
   "(909) 355-9122", "15441 Merrill Ave<br>Fontana, CA 92335", "Arredondo%27s+Auto+Repair+15441+Merrill+Ave+Fontana+CA", wkh("8:00 AM – 5:00 PM"), ("4.3", 61),
   [("", [("Auto repair", "Tell them what the car is doing and when it started."), ("Diagnosis", "Find the problem first, then talk price."), ("Quotes", "Ask for the price before the work starts.")])],
   (8985511, 4116224), svc_title="Bring it to Merrill Ave.")

mk("gils-tire-shop", dict(hero="split", ink="#111827", bone="#F4F4F1", acc="#0F766E", star="#FACC15", h1="8.4vw", stretch="82%", svc="index", mark="Gil's Tire Shop", word="Gil's", wordsz="30vw"),
   "Gil's Tire Shop", "Tires · W Holt Ave, Pomona", ("Flat on a Sunday?", "Gil's is open."), "Tires and tire repair on West Holt Avenue in Pomona, open 10 to 6 every day of the week, Sundays included. Google reviewers call the crew helpful.",
   "(626) 626-3354", "1281 W Holt Ave<br>Pomona, CA 91768", "Gil%27s+Tire+Shop+1281+W+Holt+Ave+Pomona+CA", ["10:00 AM – 6:00 PM"] * 7, ("4.5", 50),
   [("", [("Tire repair", "Nail, screw or slow leak. Roll in."), ("Tires", "Call with your tire size to ask what is in stock."), ("Seven days", "Open Saturday and Sunday, same hours as the week.")])],
   (34357288, 13746772), svc_title="Tires, every day.")

mk("jr-truck-tire-road-service", dict(hero="photo", ink="#141414", bone="#F4F1EA", acc="#CA8A04", on_acc="#141414", star="#141414", h1="9.4vw", stretch="80%", svc="rows", rowsz="6.4vw", mark="JR Truck Tire", word="JR", wordsz="40vw"),
   "JR Truck Tire Road Service", "Truck tires · Emerald Ave, Fontana", ("Truck tire down?", "Call any hour."), "Truck tire service from Emerald Avenue in Fontana, answering 24 hours a day, every day. Speed and honesty are what Google reviewers mention most.",
   "(909) 279-9573", "8835 Emerald Ave<br>Fontana, CA 92335", "JR+Truck+Tire+Road+Service+8835+Emerald+Ave+Fontana+CA", ["Open 24 hours"] * 7, ("4.9", 48),
   [("", [("Truck tire service", "Flats, blowouts and replacements for trucks."), ("Road calls", "Tell them where the truck is when you call."), ("Around the clock", "Listed as open 24 hours, seven days.")])],
   (34261459, 8660855), about_label="The service")

mk("sals-auto-care", dict(hero="split", serif=True, ink="#1F1B16", bone="#F5F1E8", acc="#7C2D12", star="#D9A441", h1="8.6vw", svc="index", mark="Sal's Auto Care", word="Sal's", wordsz="30vw"),
   "Sal's Auto Care by Ramirez", "Auto repair · Mission Blvd, Montclair", ("Ask for Sal.", "He'll tell you straight."), "Auto repair and maintenance on Mission Boulevard in Montclair. One Yelp reviewer has been a customer since 2002, and the word reviewers use most is honest.",
   "(909) 590-5014", "4421 Mission Blvd<br>Montclair, CA 91763", "Sal%27s+Auto+Care+4421+Mission+Blvd+Montclair+CA", wkh("8:00 AM – 5:00 PM"), ("4.9", 45),
   [("", [("Routine maintenance", "Service and check-ups for the cars you keep for years."), ("Honest diagnosis", "Two reviewers were sent to the dealer when the repair was covered by warranty."), ("Repairs", "Diesels included. Call with the year, make and model.")])],
   (8985967, 13065691), svc_title="Straight answers first.",
   hours_note="Google lists Saturday 8 AM–2 PM; Yelp lists Saturday as closed.")
_two("sals-auto-care", ("4.9", "Google · 45 reviews", GM + "Sal%27s+Auto+Care+4421+Mission+Blvd+Montclair+CA"), ("4.9", "Yelp · 14 reviews", YB + "ramirez-auto-care-montclair"))
quotes("sals-auto-care", "ramirez-auto-care-montclair", [("Spiros", "I've been a customer since 2002!", None), ("Mushi M.", "Most honest mechanic I've ever met.", None), ("Liz D.", "…Sal was very honest and upfront with us from the beginning.", None), ("steve w.", "This place is great!!!! Great work good price", None)])

mk("ontario-japan-auto", dict(hero="block", ink="#18181B", bone="#F4F4F2", acc="#B91C1C", star="#F59E0B", h1="9.8vw", stretch="82%", svc="index", mark="Ontario Japan Auto", word="Japan Auto", wordsz="17vw"),
   "Ontario Japan Auto", "Japanese car repair · E 4th St, Ontario", ("Japanese cars,", "known inside out."), "Japanese car repair on East 4th Street in Ontario, open six days. Google reviewers single out knowledgeable staff, honest work and a quick turnaround.",
   "(909) 941-8855", "2215 E 4th St<br>Ontario, CA 91764", "Ontario+Japan+Auto+2215+E+4th+St+Ontario+CA", wkh("8:00 AM – 6:00 PM", "8:00 AM – 12:30 PM"), ("4.6", 36),
   [("", [("Air conditioning", "A/C work comes up in the reviews."), ("Oil changes", ""), ("Repairs", "Hoses, leaks and the like. Call with the year and model.")])],
   (3807277, 8478223), svc_title="Honda to Toyota.", svc_text="Call to ask about your make before you come in.")

mk("pro-auto-service", dict(hero="poster", ink="#0F172A", bone="#F1F5F9", acc="#1D4ED8", star="#FBBF24", h1="10.4vw", stretch="80%", svc="rows", rowsz="6.6vw", mark="Pro Auto Service", word="Pro Auto", wordsz="21vw"),
   "Pro Auto Service", "Auto repair · E Holt Ave, Pomona", ("Know-how,", "six days a week."), "General auto repair on East Holt Avenue in Pomona, open Monday to Saturday. Google reviewers point to knowledgeable mechanics, friendly staff and quick work.",
   "(909) 302-2054", "836 E Holt Ave<br>Pomona, CA 91767", "Pro+Auto+Service+836+E+Holt+Ave+Pomona+CA", ["8:00 AM – 5:00 PM", "8:00 AM – 5:30 PM", "8:00 AM – 5:30 PM", "8:00 AM – 5:30 PM", "8:00 AM – 5:30 PM", "8:00 AM – 4:00 PM", "Closed"], ("4.6", 33),
   [("", [("General repair", "Call with the year, make and model."), ("Diagnosis", "Describe the noise, the light or the leak."), ("Maintenance", "Ask what your car is due for.")])],
   (6870320, 4315574))

mk("omar-auto-body-paint", dict(hero="photo", ink="#1A1614", bone="#F6F1EA", acc="#A16207", star="#F2C14E", h1="9.6vw", stretch="78%", svc="index", mark="Omar Auto Body", word="Omar", wordsz="34vw"),
   "Omar Auto Body Paint And Repair", "Body and paint · Ceres Ave, Fontana", ("Bumpers, paint", "and the rest."), "A family-owned body and paint shop on Ceres Avenue in Fontana. Google reviewers mention bumper repair, trucks, and being kept in the loop while the work is done.",
   "(909) 685-3183", "16522 Ceres Ave, Ste 3 & 4<br>Fontana, CA 92335", "Omar+Auto+Body+Paint+And+Repair+16522+Ceres+Ave+Fontana+CA", wkh("8:00 AM – 5:00 PM", "8:00 AM – 12:00 PM"), ("4.8", 33),
   [("Body", [("Bumper repair", "The job reviewers mention most."), ("Body repair", "Dents and damage, cars and trucks.")]), ("Paint", [("Paint", "From a panel to more. Ask for a quote."), ("Trucks", "Mentioned by reviewers. Call with the size.")])],
   (14231684, 37809560), svc_title="Body work and paint.", about_label="The shop")

mk("lanny-monroe-automotive", dict(hero="split", ink="#1B1E1A", bone="#F2F1EA", acc="#3F6212", star="#D4A72C", h1="8.2vw", stretch="84%", svc="rows", rowsz="6.4vw", mark="Monroe Automotive", word="Monroe", wordsz="26vw"),
   "Lanny Monroe Automotive", "Auto repair · Loma Pl, Upland", ("Father and son.", "Lifelong mechanics."), "Lanny Monroe and his son Larry run an auto repair shop on Loma Place in Upland. Yelp reviewers bring daily drivers, classic trucks, a Bronco and a Corvette.",
   "(909) 946-3900", "8428 Loma Pl<br>Upland, CA 91786", "Lanny+Monroe+Automotive+8428+Loma+Pl+Upland+CA", wkh("8:00 AM – 5:00 PM"), ("4.8", 24),
   [("", [("Repairs and maintenance", "Only what the vehicle needs, reviewers say."), ("Classic trucks", "A reviewer's '72 Chevy got a 700R4 transmission swap."), ("Leaks, belts and pulleys", "Mentioned on a Bronco and a Corvette.")])],
   (17429096, 474), find="Yelp lists the shop as Monroe's Automotive & Off Road.",
   hours_note="Google lists no hours; these are Yelp's.")
_two("lanny-monroe-automotive", ("4.8", "Google · 24 reviews", GM + "Lanny+Monroe+Automotive+8428+Loma+Pl+Upland+CA"), ("4.9", "Yelp · 19 reviews", YB + "monroes-automotive-and-off-road-upland"))
quotes("lanny-monroe-automotive", "monroes-automotive-and-off-road-upland", [("Vince B.", "Lanny and his son Larry Monroe are very skilled and knowledgeable…", None), ("J B.", "Larry is an honest mechanic. That's a rare thing.", None), ("Brandon B.", "The installation was clean, complete, correct, and worked perfect the first time.", None), ("Kris c.", "Great service, fair prices, but honest guys.", None), ("Rey L.", "Knowledgeable, timely & friendly service.", None)])

mk("ontario-auto-repair", dict(hero="block", ink="#132026", bone="#EFF3F2", acc="#0E7490", star="#F4B740", h1="9.4vw", stretch="84%", svc="index", mark="Ontario Auto Repair", word="Ontario", wordsz="21vw"),
   "Ontario Auto Repair", "Auto repair · W California St, Ontario", ("An honest mechanic", "on California Street."), "General auto repair at 111 West California Street, open weekdays and Saturday mornings. Google reviewers rate it 4.9 and call the mechanic honest.",
   "(909) 391-6811", "111 W California St<br>Ontario, CA 91762", "Ontario+Auto+Repair+111+W+California+St+Ontario+CA", wkh("8:00 AM – 5:00 PM", "8:00 AM – 2:00 PM"), ("4.9", 18),
   [("", [("General repair", "Call with the year, make and model."), ("Oil changes", ""), ("Questions answered", "Reviewers say the mechanic takes time to explain.")])],
   (8985970, 10490610), find="Look for number 111. Other shops on this block have similar names.", svc_title="Small jobs and big ones.")

mk("excellent-auto-repair", dict(hero="poster", serif=True, ink="#1E1B2E", bone="#F4F2F6", acc="#5B21B6", star="#EAB308", h1="9.4vw", svc="rows", rowsz="6.6vw", mark="Excellent Auto", word="Excellent", wordsz="18vw"),
   "Excellent Auto Repair", "Auto repair · Brooks St, Montclair", ("Suite B on Brooks.", "Honest repairs."), "Auto repair in Suite B on Brooks Street in Montclair, open weekdays and Saturday mornings. Rated 4.7 on Google, where honesty is what reviewers mention.",
   "(714) 944-7508", "4392 Brooks St, Ste B<br>Montclair, CA 91763", "Excellent+Auto+Repair+4392+Brooks+St+Montclair+CA", wkh("8:00 AM – 5:00 PM", "9:00 AM – 2:00 PM"), ("4.7", 14),
   [("", [("Auto repair", "Call with the year, make and model."), ("Diagnosis", "Start by describing what the car is doing."), ("Saturday mornings", "Open 9 to 2.")])],
   (12555016, 8478206))

mk("elizalde-auto-repair", dict(hero="photo", ink="#101828", bone="#F2F4F7", acc="#B42318", star="#FDB022", h1="9.8vw", stretch="80%", svc="index", mark="Elizalde Auto", word="Elizalde", wordsz="19vw"),
   "Elizalde Auto Repair", "Auto and transmission repair · Ceres Ave, Fontana", ("Ask for Mikey.", "He'll take care of you."), "Auto and transmission repair in Suites 4 and 5 on Ceres Avenue in Fontana, open six days. Yelp reviewers rate it 5.0 and mention same-day fixes.",
   "(909) 827-9808", "16566 Ceres Ave, Ste 4 & 5<br>Fontana, CA 92335", "Elizalde+Auto+Repair+16566+Ceres+Ave+Fontana+CA", wkh("8:30 AM – 6:00 PM", "8:30 AM – 6:00 PM"), ("4.0", 12),
   [("Everyday", [("Tune-ups", ""), ("Brakes", ""), ("A/C", ""), ("Oil changes", "A Mercedes owner skipped the dealer for this one.")]), ("Bigger jobs", [("Transmissions", "A reviewer's Scion had a swap done the same day."), ("Radiators and cooling", ""), ("Alternators and starters", ""), ("Suspension and shocks", ""), ("Engine rebuilds", "")])],
   (8985465, 7565170), svc_title="Tune-up to rebuild.",
   hours_note="Google lists 8:30 AM–7 PM; Yelp lists 8:30 AM–6 PM.")
_two("elizalde-auto-repair", ("5.0", "Yelp · 7 reviews", YB + "elizalde-auto-repair-fontana"), ("4.0", "Google · 12 reviews", GM + "Elizalde+Auto+Repair+16566+Ceres+Ave+Fontana+CA"))
quotes("elizalde-auto-repair", "elizalde-auto-repair-fontana", [("Jorge R.", "Excellent service, Honest Work, Fast Turn around, reasonable prices.", None), ("Loretta S.", "I have been going here for years, great service and affordable prices.", None), ("Rosa S.", "…Mike and his crew were honest, professional and very knowledgeable.", None), ("Manuel L.", "100% recommended!!!!", None), ("Kristina F.", "…great prices for quality work.", None)])

mk("master-auto-repair", dict(hero="split", ink="#1C1917", bone="#F4F1EA", acc="#9A3412", star="#F2B33D", h1="8.6vw", svc="index", mark="Master Auto Repair", word="Master", wordsz="24vw"),
   "Master Auto Repair", "Auto repair · Arrow Route, Fontana", ("A fair price,", "the first time."), "Auto repair on Arrow Route in Fontana, open weekdays and rated 5.0 on Google. Price comes up more than anything else: reviewers say the shop saved them money.",
   "(909) 838-4589", "15614 1/2 Arrow Route<br>Fontana, CA 92335", "Master+Auto+Repair+15614+Arrow+Route+Fontana+CA", wkh("8:00 AM – 5:00 PM"), ("5.0", 10),
   [("", [("Auto repair", "Call with the year, make and model."), ("Second opinions", "Bring the quote you were given elsewhere."), ("Maintenance", "")])],
   (8985971, 13065700), svc_title="Bring the other quote.", find="The address is a half lot: 15614 1/2 Arrow Route.")

mk("j-j-auto-service-center", dict(hero="split", serif=True, ink="#1D2228", bone="#F3F2EE", acc="#155E75", star="#E2A93B", h1="9.8vw", svc="rows", rowsz="6.6vw", mark="J & J Auto", word="J & J", wordsz="32vw"),
   "J & J Auto Service Center", "Auto repair · Holt Blvd, Montclair", ("Twelve years", "with Jimmy."), "Oil changes, brakes, transmission service, A/C and tune-ups inside Montclair Auto Center on Holt Boulevard. Yelp reviewers have brought their cars to Jimmy for more than ten years.",
   "(909) 625-5777", "5533 Holt Blvd<br>Montclair, CA 91763", "J+%26+J+Auto+Services+Center+5533+Holt+Blvd+Montclair+CA", ["8:00 AM – 4:30 PM"] * 4 + ["8:00 AM – 4:00 PM", "Closed", "Closed"], ("4.4", 10),
   [("", [("Oil changes", ""), ("Brakes", "A reviewer came here after a quick-lube shop's brake check."), ("Transmission service", ""), ("A/C service", ""), ("Tune-ups", "")])],
   (8986138, 41253528), find="Inside Montclair Auto Center.",
   hours_note="Google lists weekdays 8 AM–5 PM; Yelp lists shorter hours, shown here.")
_two("j-j-auto-service-center", ("4.4", "Google · 10 reviews", GM + "J+%26+J+Auto+Services+Center+5533+Holt+Blvd+Montclair+CA"), ("5.0", "Yelp · 3 reviews", YB + "j-and-j-auto-service-center-montclair-2"))
quotes("j-j-auto-service-center", "j-and-j-auto-service-center-montclair-2", [("S K.", "He's a great mechanic, and very honest.", None), ("Bryant F.", "Jimmy and Juilo have worked on all of our vehicles…", None), ("Lauren H.", "My aunt has been going here for years and I can finally see why.", None)])

mk("elite-auto-body-collision", dict(hero="poster", ink="#0B1220", bone="#EEF2F6", acc="#0F4C81", star="#F2C14E", h1="9vw", stretch="84%", svc="index", mark="Elite Auto Body", word="Elite", wordsz="32vw"),
   "Elite Auto Body Collision", "Body and collision · Ceres Ave, Fontana", ("Collision repair,", "priced right."), "Body and collision repair in Unit 1 on Ceres Avenue in Fontana, open six days. Rated 5.0 on Google, where price is what reviewers mention most.",
   "(951) 531-6535", "16534 Ceres Ave, Unit 1<br>Fontana, CA 92335", "Elite+Auto+Body+Collision+16534+Ceres+Ave+Fontana+CA", wkh("8:00 AM – 5:30 PM", "10:00 AM – 3:00 PM"), ("5.0", 10),
   [("", [("Collision repair", "Call with the damage and the vehicle."), ("Body work", ""), ("Paint", "Ask for a quote before the work starts.")])],
   (5233261, 11139244), svc_title="Back to how it looked.")

mk("p-e-auto-repair", dict(hero="photo", ink="#14211C", bone="#F1F4F1", acc="#166534", star="#F4C430", h1="10vw", stretch="82%", svc="rows", rowsz="6.4vw", mark="P & E Auto", word="P & E", wordsz="32vw"),
   "P & E Auto Repair", "Auto repair · Rio Rancho Rd, Pomona", ("Quick repairs.", "Fair prices."), "Auto repair in Rio Rancho Towne Center, open six days. Google reviewers mention quick repairs and fair pricing: brakes, batteries and electrical, engine and exhaust work.",
   "(626) 863-2207", "45 Rio Rancho Rd, Ste 1C<br>Pomona, CA 91766", "P+%26+E+Auto+Repair+45+Rio+Rancho+Rd+Pomona+CA", wkh("8:00 AM – 6:00 PM", "8:00 AM – 3:00 PM"), ("4.9", 8),
   [("", [("Brakes", ""), ("Batteries and electrical", ""), ("Engine repair", ""), ("Exhaust", ""), ("Diagnosis", "Describe what the car is doing.")])],
   (6870304, 4489749), find="In Rio Rancho Towne Center, Suite 1C.")

mk("mm-ac-service-auto-repair", dict(hero="split", ink="#0C2A3A", bone="#EEF6F8", acc="#0369A1", star="#F2B632", h1="8vw", svc="index", mark="M&M A/C & Auto", word="M&M", wordsz="32vw"),
   "M&M A/C Service & Auto Repair", "A/C and auto repair · E Holt Ave, Pomona", ("A/C blowing warm?", "Start here."), "Auto repair on East Holt Avenue in Pomona, with air-conditioning service in the name. Open weekdays and Saturday until 2.",
   "(909) 767-3008", "1152 E Holt Ave<br>Pomona, CA 91767", "M%26M+A%2FC+Service+%26+Auto+Repair+1152+E+Holt+Ave+Pomona+CA", wkh("8:00 AM – 5:00 PM", "8:00 AM – 2:00 PM"), ("4.6", 8),
   [("", [("A/C service", "Call and describe what the air is doing."), ("Auto repair", "Call with the year, make and model."), ("Saturdays", "Open 8 to 2.")])],
   (8478233, 21831855), svc_title="Cold air, running engine.")

mk("the-tech-lab-auto", dict(hero="poster", ink="#111827", bone="#F3F4F6", acc="#4338CA", star="#F59E0B", h1="9.6vw", stretch="82%", svc="index", mark="The Tech Lab Auto", word="Tech Lab", wordsz="20vw"),
   "The Tech Lab Auto", "Auto repair · E State St, Montclair", ("Run by Abel.", "Explained first."), "Auto repair, maintenance and diagnostics on East State Street. Yelp reviewers name the owner, Abel, and say the work and the price are explained before anything starts.",
   "(909) 238-8464", "4747 E State St, Ste D<br>Montclair, CA 91762", "The+Tech+Lab+Auto+4747+E+State+St+Montclair+CA", wkh("9:00 AM – 5:00 PM"), ("4.6", 7),
   [("", [("Diagnostics", "Leaks, warning lights, overheating."), ("Maintenance", "Oil changes and check-ups."), ("Quotes", "A reviewer got a written quote the same day."), ("Tires and parts", "Yelp lists tires and parts too. Ask what is in stock.")])],
   (8985519, 41253519), svc_title="Know what you're paying for.",
   hours_note="Google lists weekdays 9 AM–5 PM; Yelp lists different hours this week.")
_two("the-tech-lab-auto", ("5.0", "Yelp · 8 reviews", YB + "the-tech-lab-auto-montclair-2"), ("4.6", "Google · 7 reviews", GM + "The+Tech+Lab+Auto+4747+E+State+St+Montclair+CA"))
quotes("the-tech-lab-auto", "the-tech-lab-auto-montclair-2", [("Robert M.", "Abel is very attentive and knowledge about different cars…", None), ("Mia R.", "Very honest and up front about what my car needs…", None), ("Riak R.", "Excellent service and super quick too.", None), ("Brianna D.", "Everytime the service is 10/10.", None)])

mk("bailons-auto-repair", dict(hero="block", ink="#1F1A17", bone="#F6F2EC", acc="#B45309", star="#F2C14E", h1="9.8vw", stretch="80%", svc="rows", rowsz="6.6vw", mark="Bailon's", word="Bailon's", wordsz="22vw"),
   "Bailon's Auto Repair", "Auto repair · W State St, Montclair", ("Open till 6.", "Saturdays too."), "Auto repair on West State Street in Montclair, open weekdays until 6 and Saturdays until 4. Rated 5.0 on Google.",
   "(626) 626-3961", "5437 W State St<br>Montclair, CA 91763", "Bailon%27s+Auto+Repair+5437+W+State+St+Montclair+CA", wkh("9:00 AM – 6:00 PM", "9:00 AM – 4:00 PM"), ("5.0", 7),
   [("", [("Car repair", "Call with the year, make and model."), ("After work", "Open until 6 on weekdays."), ("Saturday", "Open 9 to 4.")])],
   (4488644, 8478232))

mk("panda-plastering", dict(hero="photo", ink="#1C1B19", bone="#F5F3EF", acc="#57534E", star="#E0B04A", h1="10vw", stretch="80%", svc="index", mark="Panda Plastering", word="Panda", wordsz="30vw"),
   "Panda Plastering and Stucco", "Lath, plaster and stucco · Fontana", ("Patch it.", "Match it."), "Lath, plaster and stucco for homes and businesses, from a small patch to a whole-house re-stucco. Yelp reviewers name Nestor and say the new stucco matched the old.",
   "(909) 409-6680", "Serving Fontana<br>Fontana, CA", "Panda+Plastering+and+Stucco+Fontana+CA", wkh("7:00 AM – 4:00 PM"), ("4.7", 12),
   [("New work", [("New stucco", "Residential and commercial."), ("Stucco siding", ""), ("Fireplaces and chimneys", "")]), ("Repairs", [("Re-stucco", "Old finish to smooth new stucco."), ("Patching", "Where a door or a board came out."), ("Color and texture matching", "The hardest part, a reviewer says.")])],
   (14916714, 4691571), svc_title="New, re-done or patched.", svc_nav="Services", call_label="Call Panda", about_label="The crew",
   hours_note="Google lists weekdays 7 AM–4 PM; Yelp lists 7 AM–5 PM every day.")
_two("panda-plastering", ("4.3", "Yelp · 54 reviews", YB + "panda-plastering-fontana"), ("4.7", "Google · 12 reviews", GM + "Panda+Plastering+and+Stucco+Fontana+CA"))
quotes("panda-plastering", "panda-plastering-fontana", [("Lauri S.", "Nestor is professional, polite and his quote was a good value…", "g6qYbk55TJ94rLGp3HugLg"), ("Douglas H.", "Arrived on time. Did excellent work. Left the worksite spotless.", None), ("Ashlyn T.", "They matched the stucco nicely…", None), ("Nikki C.", "Fair price and the guys did a great job.", None)])
svc_area("panda-plastering", "Serving Fontana and nearby", "Fontana, CA")

mk("cal-beaver-tree-service", dict(hero="split", serif=True, ink="#132A1E", bone="#F2F3EC", acc="#2F6B3F", star="#D7B44A", h1="8.4vw", svc="rows", rowsz="6.6vw", mark="Cal Beaver", word="Cal Beaver", wordsz="16vw", about_label="Tree care"),
   "Cal Beaver Tree Service", "Tree service · Fontana", ("Trimmed, removed,", "cleaned up."), "Tree trimming, tree removal and stump grinding for homes and businesses around Fontana. Yelp reviewers name Daniel and say the yard was left cleaner than before.",
   "(909) 821-1590", "Serving Fontana<br>Fontana, CA", "Cal+Beaver+Tree+Service+Fontana+CA", wkh("7:00 AM – 6:00 PM", "6:00 AM – 7:00 PM", "Call to confirm"), ("4.9", 7),
   [("", [("Tree trimming", "One reviewer had twelve trees trimmed at the quoted price."), ("Tree removal", "Including an invasive jujube and its hedge."), ("Stump grinding", "Ground down with nothing left behind."), ("Clean-up", "Reviewers say the crew cleans up, neighbors' yards included.")])],
   (34674271, 7509490), svc_nav="Services", call_label="Call Cal Beaver",
   hours_note="Google lists 24 hours every day; Yelp lists weekdays 7 AM–6 PM and Saturday 6 AM–7 PM.")
_two("cal-beaver-tree-service", ("4.8", "Yelp · 24 reviews", YB + "cal-beaver-tree-service-fontana"), ("4.9", "Google · 7 reviews", GM + "Cal+Beaver+Tree+Service+Fontana+CA"))
quotes("cal-beaver-tree-service", "cal-beaver-tree-service-fontana", [("LoriO K.", "…one of the best tree trimming businesses in the Inland Empire.", "oureQveRhZlq1gwgst4B-w"), ("Deborah C.", "Daniel and team are so professional and the trees they trimmed look fabulous!", None), ("Linda H.", "Did what I wanted in record time, terrific people, cleaned it all up.", None), ("Bonni B.", "Daniel came promply at 7 AM and did the big job…", "jYRCUGNZauz4Ven3w8Tr0A"), ("Richard T.", "…charged what he quoted me for trimming 12 trees.", None)])
svc_area("cal-beaver-tree-service", "Serving Fontana and nearby", "Fontana, CA")

mk("handy-joe", dict(hero="poster", ink="#172033", bone="#F2F4F8", acc="#C2410C", star="#F5B83D", h1="10vw", stretch="84%", svc="index", mark="Handy Joe", word="Handy Joe", wordsz="17vw", about_label="The handyman"),
   "Handy Joe", "Handyman · Fontana", ("Small jobs,", "done right."), "Small home repairs and installs around Fontana: ceiling fans, light fixtures, doors, shelves, TV mounts and furniture assembly. Reviewers name Jose and say he shows up on time.",
   "(909) 775-4134", "Serving Fontana<br>Fontana, CA", "Handy+Joe+Fontana+CA", wkh("9:00 AM – 5:00 PM"), ("5.0", 7),
   [("Install", [("Ceiling fans and light fixtures", "One reviewer had two fans in by lunch."), ("TV mounts and shelves", ""), ("Furniture assembly", "")]), ("Fix", [("Doors", "Including a shower door."), ("Plumbing and electrical repairs", "Small ones. Describe it when you text."), ("Sprinklers and fountains", "")])],
   (38524262, 5691503), svc_title="Text Joe the job.", svc_text="Send your name, city and the project by text, and the owner says he usually replies within about 15 minutes.", call_label="Call Joe", svc_nav="Jobs")
_two("handy-joe", ("5.0", "Yelp · 9 reviews", YB + "handy-joe-fontana"), ("5.0", "Google · 7 reviews", GM + "Handy+Joe+Fontana+CA"))
quotes("handy-joe", "handy-joe-fontana", [("Steve R.", "Jose showed up right on time…", None), ("Adam N.", "He did an excellent and quality job on my door repair!", None), ("Jacob M.", "He arrived on time and also communicated when he was in route.", None), ("Misty R.", "…was completely upfront and honest about how much it would cost.", None), ("Frank Sanchez ..", "Handy Joe offers great quality service & responsiveness.", None)])
svc_area("handy-joe", "Serving Fontana and nearby", "Fontana, CA")

mk("highland-handyman", dict(hero="block", ink="#1A2421", bone="#F1F4F2", acc="#0F766E", star="#F2B33D", h1="9.2vw", stretch="80%", svc="rows", rowsz="6.4vw", mark="Highland Handyman", word="Highland", wordsz="19vw", about_label="The handyman"),
   "Highland Handyman", "Handyman · Rancho Cucamonga", ("Electrical, plumbing", "and the odd job."), "Home repairs in Rancho Cucamonga, rated 5.0 on Google. Reviewers mention electrical work and plumbing most, and say the work is on time and trustworthy.",
   "(909) 354-7780", "Serving Rancho Cucamonga<br>Rancho Cucamonga, CA", "Highland+Handyman+Rancho+Cucamonga+CA", wkh("7:00 AM – 5:00 PM", "8:00 AM – 3:00 PM"), ("5.0", 12),
   [("", [("Electrical work", "The job Google reviewers mention most."), ("Plumbing", ""), ("Home repairs", "The list of small things you've been putting off.")])],
   (17063686, 7640990), call_label="Call Highland", svc_nav="Services")
svc_area("highland-handyman", "Serving Rancho Cucamonga", "Rancho Cucamonga, CA")

mk("affordable-handyman-rancho", dict(hero="photo", ink="#231A12", bone="#F7F2EA", acc="#B45309", star="#F2C14E", h1="9.8vw", stretch="80%", svc="index", mark="Affordable Handyman", word="Affordable", wordsz="16vw", about_label="The handyman"),
   "Affordable Handyman", "Handyman · Rancho Cucamonga", ("On time,", "and cleaned up."), "A handyman in Rancho Cucamonga, open Monday to Saturday. Google reviewers mention punctuality most, then quality work, reliability, fair pricing and a clean job site.",
   "(951) 295-7983", "Serving Rancho Cucamonga<br>Rancho Cucamonga, CA", "Affordable+Handyman+Rancho+Cucamonga+CA", wkh("7:00 AM – 7:00 PM", "7:00 AM – 7:00 PM"), ("4.4", 7),
   [("", [("Home repairs", "Describe the job when you call."), ("Fair quotes", "Fair pricing comes up in the reviews."), ("Clean-up", "Reviewers mention a clean job site.")])],
   (5767799, 8447885), svc_title="Shows up. Cleans up.", call_label="Call now", svc_nav="Services")
svc_area("affordable-handyman-rancho", "Serving Rancho Cucamonga", "Rancho Cucamonga, CA")

mk("eric-ellis-yard-handyman", dict(hero="split", ink="#1B2616", bone="#F3F4EC", acc="#4D7C0F", star="#E3B23C", h1="8.2vw", svc="index", mark="Eric Ellis", word="Eric Ellis", wordsz="17vw", about_label="Eric"),
   "Eric Ellis Yard and Handyman Services", "Yard work and handyman · Pomona", ("Yard work,", "and everything else."), "Yard work, landscaping, garage clean-outs, paving, painting and small jobs around the house, in Pomona and nearby. Reviewers say Eric shows up when he says he will.",
   "(909) 242-9675", "Serving Pomona<br>Pomona, CA", "Eric+Ellis+Yard+and+Handyman+Services+Pomona+CA", wkh("7:00 AM – 5:00 PM", "7:00 AM – 5:00 PM"), ("5.0", 6),
   [("Yard", [("Yard work", "Weeds, palms and regular clean-ups."), ("Landscaping", "Planting trees and digging."), ("Sprinkler repair", "")]), ("Around the house", [("Garage clean-outs", ""), ("Painting", ""), ("Paving and small jobs", "")])],
   (6728926, 24595771), svc_title="Outside and in.", call_label="Call Eric", svc_nav="Services")
_two("eric-ellis-yard-handyman", ("5.0", "Google · 6 reviews", GM + "Eric+Ellis+Yard+and+Handyman+Services+Pomona+CA"), ("5.0", "Yelp · 4 reviews", YB + "eric-ellis-yard-and-handyman-services-pomona"))
quotes("eric-ellis-yard-handyman", "eric-ellis-yard-and-handyman-services-pomona", [("John V.", "Eric is the best!!! Very well priced and such a hard worker.", None), ("Jay J.", "My yard has never looked better…", None), ("Macho O.", "Eric is fantastic.", None), ("Lori B.", "…he has repaired the sprinklers planted trees dug holes…", None)])
svc_area("eric-ellis-yard-handyman", "Serving Pomona and nearby", "Pomona, CA")

mk("charlies-handyman-service", dict(hero="poster", serif=True, ink="#1F1D1A", bone="#F6F3EE", acc="#1E40AF", star="#EAB308", h1="9vw", svc="rows", rowsz="6.4vw", mark="Charlie's Handyman", word="Charlie's", wordsz="20vw", about_label="Charlie"),
   "Charlie's Handyman Service", "Handyman · Rancho Cucamonga", ("Drywall to", "a whole remodel."), "Drywall repair, painting, furniture assembly and bigger remodeling jobs around Rancho Cucamonga. Rated 5.0 on Yelp, where reviewers call Charlie polite, patient and a perfectionist.",
   "(909) 541-7484", "Serving Rancho Cucamonga<br>Rancho Cucamonga, CA", "Charlie%27s+Handyman+Service+Rancho+Cucamonga+CA", wkh("8:00 AM – 5:00 PM", "8:00 AM – 3:00 PM"), ("5.0", 26),
   [("", [("Drywall repair", "A reviewer's garage got drywall repairs and paint."), ("Painting", ""), ("Furniture assembly", ""), ("Walls and remodels", "From a front-yard privacy wall to a whole condo.")])],
   (5691663, 5768284), call_label="Call Charlie", svc_nav="Services",
   hours_note="Google lists no hours; these are Yelp's.")
SITES["charlies-handyman-service"]["ratings"] = [("5.0", "Yelp · 26 reviews", YB + "charlies-handyman-service-rancho-cucamonga"), ("4.3", "Google · 6 reviews", GM + "Charlie%27s+Handyman+Service+Rancho+Cucamonga+CA")]
quotes("charlies-handyman-service", "charlies-handyman-service-rancho-cucamonga", [("Felipe B.", "…integrity, perfectionist and great quality of work.", None), ("Elizabeth F.", "He was polite, knew his business and offered a great price!", None), ("Patricia C.", "…we've never been disappointed.", None), ("L J.", "Working with Charlie was super easy.", None), ("Hank S.", "He arrived on time and was very polite…", None)])
svc_area("charlies-handyman-service", "Serving Rancho Cucamonga", "Rancho Cucamonga, CA")

# ---- Build batch 19, 2026-12-07: the researched rows marked Low priority (Google rating shown; Yelp linked only where it is 4.0 or better) ----
_ALT.update({8986174: 'Black and white photo of a car with its hood open in a repair shop', 3855223: 'Mechanic in workwear choosing metal sockets', 34337558: 'An empty car workshop with tools and machinery', 8985728: 'Mechanic in a blue jumpsuit sitting on a tire', 15489246: 'White car being serviced by a mechanic in a garage', 29785581: 'A workbench with hand tools in a garage', 8985923: 'Black and white image of a car in a garage among tools', 833320: 'Red brake caliper and disc brake', 7019374: 'Wrenches and metal parts on a workbench', 41253517: 'Close-up of a dipstick checking the engine oil level', 13065699: 'Mechanic pouring engine oil into a car engine', 8985459: 'Mechanic in blue overalls holding an engine oil container', 13065697: 'Mechanic pouring engine oil into a car engine', 32152037: "Mechanic inspecting a car's underside in a garage", 12558900: 'House with palm trees and a landscaped garden', 32416206: 'A garden path between green hedges', 8986047: 'Mechanic in gloves working on an engine cylinder', 33146279: 'An old toolbox with wrenches and sockets on a workbench', 4480507: 'Auto shop with a covered car and equipment', 37809561: 'Young man using a polisher on a red car', 7019377: 'Mechanical tools laid out in a toolbox', 7565157: 'Worker handling camshafts and a cylinder head', 6728925: 'Close-up of a person mowing a lawn with a gas mower', 11364122: 'A person using a lawn mower in a sunny garden', 7564866: "Mechanic's hands using tools to repair an engine", 8651900: 'Close-up of a rusty car brake system', 8986044: 'An organized tool kit with wrenches, pliers and sockets', 8985702: 'Mechanic in blue coveralls and gloves inspecting an engine', 7019370: 'Mechanic adjusting valve springs in a workshop', 3817825: 'A mechanic repairing machinery in a well-equipped workshop', 16243257: 'A workshop with tools, welding equipment and storage', 19541291: 'Metal tools organized in a toolbox', 40689135: "Mechanic repairing a car's brakes in an outdoor workshop", 6106506: 'A busy auto repair workshop filled with tools and parts', 4480505: 'A vintage red car being restored in a workshop', 4489735: 'Dimly lit garage filled with car repair tools and machinery', 11349961: 'Car polishing tool in use on a red car', 17429097: 'Tow truck loading a white pickup', 35089307: 'An arborist climbing a tall bare tree', 18355077: 'Arborist using safety gear to prune trees', 4116201: 'Car being repaired in a garage with tools around', 7540627: 'Wrenches on a textured workshop surface', 8985913: 'An organized workbench in an auto repair shop', 4489762: 'Bearded mechanic in striped overalls repairing an engine', 34581908: 'A person operating a wood chipper to manage tree branches', 38936344: "A gardener's hands trimming bushes with pruning shears", 4116228: 'Old car engine on a workshop table with tools', 16243260: 'Wrenches hanging on a workshop wall', 7019607: 'Close-up of a truck chassis and tires', 5578887: 'Close-up of large truck tires', 10497629: 'Tools and machinery on a workshop workbench', 29198153: 'Vintage car with its hood open being repaired in a garage', 13543563: 'Tall brick chimneys on a rooftop under a clear sky', 16172158: 'A brick chimney surrounded by greenery', 20872011: 'Auto repair workshop with organized tools and machinery', 4480461: 'Tools arranged in an auto repair workshop', 8478261: 'Mechanic doing engine maintenance on a car outdoors', 3807297: "Mechanic inspecting a red car's engine in a garage", 4162016: 'Close-up of a lawn mower cutting fresh green grass', 38936338: 'A gardener in a blue uniform trimming hedges', 29348624: 'Row of stacked truck tires', 9576099: 'Stacked industrial tires showing tread', 40582859: 'A gardener trimming bushes in a garden', 33529055: 'A walkway lined with green hedges', 8478265: 'Mechanic in blue overalls working on an engine outdoors', 8986139: 'A mechanic fixing a car in a repair shop, black and white', 4480531: 'A toolset organized in a workshop', 8478268: 'Close-up of a mechanic repairing a car engine outdoors', 5691544: 'Worker in a checkered shirt drilling a window frame', 5691521: 'Handyman in uniform mounting a window frame', 32427439: 'Gardener trimming a green hedge outdoors', 11400230: 'Close-up of a grass cutter trimming grass', 3806252: 'Rows of stacked tires in a warehouse', 16023877: 'Black and white photo of stacked tires in a garage', 24595769: 'A man shaping a garden hedge with an electric trimmer', 4920293: 'Man using a grass cutter to trim a garden'})
mk('star-hi-tech-auto', {'hero': 'block', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '9.4vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Star Hi-Tech', 'word': 'Star Hi-Tech', 'wordsz': '28vw'},
   'Star Hi-Tech Auto', 'Auto repair · E Arrow Hwy, Pomona', ('Skip the dealer.', 'Open at 7 AM.'), 'Engine, electrical and general repair on East Arrow Highway in Pomona, open from 7 AM six days a week. Google reviewers call it an honest alternative to the dealership.',
   '(909) 399-9330', '609 E Arrow Hwy<br>Pomona, CA 91767', 'Star+Hi-Tech+Auto+609+E+Arrow+Hwy+Pomona+CA', ['7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', 'Closed'], ('4.4', 89),
   [('', [('Engine repair', 'Mentioned in Google reviews.'), ('Electrical repair', ''), ('Maintenance', 'Call with the year, make and model.')])],
   (8986174, 3855223), svc_title='Dealer work, minus the dealer.')
mk('huerta-smog-repair', {'hero': 'poster', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.0vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Huerta', 'word': 'Huerta', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Huerta Smog & Repair', 'Smog and repair · W Holt Ave, Pomona', ('Smog check due?', "Huerta's on Holt."), 'Smog checks and repair on West Holt Avenue in Pomona, open six days. Google reviewers mention friendly staff and honest mechanics.',
   '(909) 865-9383', '1703 W Holt Ave<br>Pomona, CA 91768', 'Huerta+Smog+%26+Repair+1703+W+Holt+Ave+Pomona+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 4:00 PM', 'Closed'], ('4.3', 66),
   [('', [('Smog checks', 'Bring your DMV notice.'), ('Oil changes', ''), ('Transmission repair', 'Including leak inspection.'), ('Routine maintenance', '')])],
   (34337558, 8985728))
mk('hytech-auto-repair', {'hero': 'photo', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Hytech', 'word': 'Hytech', 'wordsz': '38vw'},
   'Hytech Auto Repair', 'Auto repair · Mango Ave, Fontana', ('Good value.', 'Honest work.'), 'Auto repair on Mango Avenue in Fontana, open six days. Value and honesty are what Google reviewers keep coming back to, along with respectful staff.',
   '(909) 356-4600', '8060 Mango Ave<br>Fontana, CA 92336', 'Hytech+Auto+Repair+8060+Mango+Ave+Fontana+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 3:00 PM', 'Closed'], ('4.4', 43),
   [('', [('Auto repair', 'Call with the year, make and model.'), ('Quotes', 'Ask for the price before the work starts.'), ('Saturdays', 'Open 8 to 3.')])],
   (15489246, 29785581))
mk('ortega-smog-repair', {'hero': 'split', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '6.9vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Ortega', 'word': 'Ortega', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Ortega Smog & Repair', 'Smog and repair · Arrow Blvd, Fontana', ('Smog, oil, brakes', 'and engine swaps.'), 'Smog checks and general repair in Unit C on Arrow Boulevard in Fontana. The owner lists engine swaps, transmission service and electrical work; Google reviewers mention oil changes and honesty.',
   '(909) 434-0575', '16375 Arrow Blvd, Unit C<br>Fontana, CA 92335', 'Ortega+Smog+%26+Repair+16375+Arrow+Blvd+Fontana+CA', ['8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 3:00 PM', 'Closed'], ('4.6', 39),
   [('Everyday', [('Smog checks', ''), ('Oil changes', ''), ('Brakes', ''), ('Batteries, lights and electrical', '')]), ('Bigger jobs', [('Transmission service', ''), ('Engine swaps', 'Listed by the owner.')])],
   (8985923, 833320), find='Yelp lists the shop as Ortega Auto Repair & Mufflers.', svc_title='Smog to swaps.')
mk('sanchez-auto-electric', {'hero': 'poster', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '7.9vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Sanchez', 'word': 'Sanchez', 'wordsz': '38vw', 'serif': True},
   'Sanchez Auto Electric', 'Auto electrical · E 2nd St, Pomona', ('Electrical trouble?', 'Bring it to Sanchez.'), 'Auto electrical work on East 2nd Street in Pomona: batteries, charging and wiring problems, plus brakes, engine work, A/C and diagnosis. Open six days.',
   '(909) 623-2374', '809 E 2nd St<br>Pomona, CA 91766', 'Sanchez+Auto+Electric+809+E+2nd+St+Pomona+CA', ['8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 2:00 PM', 'Closed'], ('4.3', 38),
   [('Electrical', [('Batteries and charging', ''), ('Wiring and electrical faults', 'Lights, starters, things that work one day and not the next.')]), ('Also', [('Brakes', ''), ('Engine repair', ''), ('A/C', ''), ('Diagnosis', '')])],
   (7019374, 41253517))
mk('sg-mechanics-auto-repair', {'hero': 'photo', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'SG Mechanics', 'word': 'SG', 'wordsz': '38vw'},
   'SG Mechanics Auto Repair', 'Auto repair · Foothill Blvd, Fontana', ('Car trouble', 'on Foothill?'), 'General auto repair in Suite C on Foothill Boulevard in Fontana, open weekdays and Saturdays until 2:30. Google also lists GS Auto Body Collision at this number, so ask about body work when you call.',
   '(909) 452-6061', '15867 Foothill Blvd, Ste C<br>Fontana, CA 92335', 'SG+Mechanics+Auto+Repair+15867+Foothill+Blvd+Fontana+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 2:30 PM', 'Closed'], ('4.4', 35),
   [('', [('Car repair', 'Call with the year, make and model.'), ('Body work', 'Ask on the call.'), ('Saturdays', 'Open 8 to 2:30.')])],
   (13065699, 8985459))
mk('foothill-automotive', {'hero': 'split', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '7.1vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Foothill Automotive', 'word': 'Foothill', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Foothill Automotive', 'Auto repair · E Foothill Blvd, Pomona', ('Upfront on cost.', 'Careful with the car.'), 'Engine repair, oil changes and maintenance on East Foothill Boulevard in Pomona, open six days. Google reviewers talk about cost, quality work and trust.',
   '(909) 392-4661', '377 E Foothill Blvd<br>Pomona, CA 91767', 'Foothill+Automotive+377+E+Foothill+Blvd+Pomona+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 2:00 PM', 'Closed'], ('4.3', 27),
   [('', [('Engine repair', ''), ('Oil changes', ''), ('Maintenance', 'Ask what your car is due for.')])],
   (13065697, 32152037))
_two("foothill-automotive", ("4.3", "Google · 27 reviews", GM + "Foothill+Automotive+377+E+Foothill+Blvd+Pomona+CA"), ("4.3", "Yelp · 20 reviews", YB + "foothill-automotive-pomona"))
mk('sunrise-concrete', {'hero': 'block', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '8.3vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Sunrise Concrete', 'word': 'Sunrise', 'wordsz': '38vw'},
   'Sunrise Concrete', 'Concrete and backyards · Rancho Cucamonga', ('Backyard remodels,', 'set in concrete.'), 'Concrete patios, stamped and textured concrete, brick and backyard remodels around Rancho Cucamonga. Backyard remodels and artificial turf are what Google reviewers mention most.',
   '(951) 275-2929', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Sunrise+Concrete+Rancho+Cucamonga+CA', ['8:00 AM – 3:00 PM', '8:00 AM – 3:00 PM', '8:00 AM – 3:00 PM', '8:00 AM – 3:00 PM', '8:00 AM – 3:00 PM', 'Call to confirm', 'Closed'], ('4.3', 27),
   [('Concrete', [('Patios', ''), ('Stamped and textured concrete', ''), ('Brick and masonry', '')]), ('Backyards', [('Backyard remodels', 'The job Google reviewers mention most.'), ('Artificial turf', ''), ('Landscaping', '')])],
   (12558900, 32416206), svc_title='Patio to whole backyard.', call_label='Call Sunrise', svc_nav='Services', hours_note='Google lists weekdays 6 AM–6 PM and Saturday 5 AM–6 PM; Yelp lists weekdays 8 AM–3 PM.')
svc_area("sunrise-concrete", "Serving Rancho Cucamonga and nearby", "Rancho Cucamonga, CA")
mk('a-a-auto-repair', {'hero': 'photo', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '8.3vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'A & A Auto', 'word': 'A & A', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'A & A Auto Repair', 'Auto repair · W Holt Blvd, Ontario', ('An honest mechanic', 'on Holt Boulevard.'), 'Auto repair in Unit 1 on West Holt Boulevard in Ontario. Google reviewers call it an honest mechanic doing great work. Neither listing shows hours, so call before you come.',
   '(909) 391-0080', '1141 W Holt Blvd, Unit 1<br>Ontario, CA 91762', 'A+%26+A+Auto+Repair+1141+W+Holt+Blvd+Ontario+CA', None, ('4.4', 25),
   [('', [('Auto repair', 'Call with the year, make and model.'), ('Diagnosis', 'Describe what the car is doing.')])],
   (8986047, 33146279))
mk('fontana-custom-auto-body', {'hero': 'split', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '7.9vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Fontana Custom', 'word': 'Custom', 'wordsz': '38vw'},
   'Fontana Custom Auto Body', 'Auto body · Slover Ave, Fontana', ('Bumper damage?', 'Bring it to Slover.'), 'Auto body repair in Unit B on Slover Avenue in Fontana. Google reviewers recommend it, and bumper work is what they mention by name.',
   '(909) 695-6606', '15770 Slover Ave, Unit B<br>Fontana, CA 92337', 'Fontana+Custom+Auto+Body+15770+Slover+Ave+Fontana+CA', ['8:00 AM – 6:00 PM', '8:30 AM – 9:00 PM', '8:30 AM – 9:00 PM', '8:30 AM – 9:00 PM', '8:30 AM – 9:00 PM', '8:30 AM – 9:00 PM', '8:30 AM – 9:00 PM'], ('4.5', 24),
   [('', [('Bumper repair', 'The job reviewers mention.'), ('Body repair', 'Call with the damage and the vehicle.'), ('Paint', 'Ask for a quote.')])],
   (4480507, 37809561), hours_note="These are Google's listed hours, which run late for a body shop.")
mk('all-gear-transmission', {'hero': 'block', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.0vw', 'stretch': '86%', 'svc': 'index', 'mark': 'All Gear', 'word': 'All Gear', 'wordsz': '38vw'},
   'All Gear Transmission & Differential', 'Transmissions · Arrow Hwy, Montclair', ('Slipping gears?', 'Open till 7.'), 'Transmission and differential repair in Suite F on Arrow Highway in Montclair, open weekdays until 7 and Saturdays 10 to 4. Rated 4.6 on Yelp.',
   '(909) 204-2154', '5512 Arrow Hwy, Ste F<br>Montclair, CA 91763', 'All+Gear+Transmission+%26+Differential+5512+Arrow+Hwy+Montclair+CA', ['9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '10:00 AM – 4:00 PM', 'Closed'], ('4.3', 21),
   [('', [('Transmission repair', ''), ('Transmission replacement', ''), ('Differentials', 'In the name. Call with the vehicle.'), ('Leak inspection', '')])],
   (7019377, 7565157), svc_title='Gears and diffs.', hours_note='Yelp lists weekdays from 9 AM and Sundays 10 AM–4 PM; Google lists Sunday closed.')
_two("all-gear-transmission", ("4.6", "Yelp · 10 reviews", YB + "all-gear-transmission-and-differential-montclair"), ("4.3", "Google · 21 reviews", GM + "All+Gear+Transmission+%26+Differential+5512+Arrow+Hwy+Montclair+CA"))
mk('sierra-lawnmower-service', {'hero': 'poster', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '8.3vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Sierra Lawnmower', 'word': 'Sierra', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'Sierra Lawnmower Service', 'Mower repair · Sierra Ave, Fontana', ("Mower won't start?", 'Bring it in.'), 'Lawn mower repair and a mower store on Sierra Avenue in Fontana, family run since 1987. Google reviewers call it a ma-and-pa shop with a quick turnaround. Closed Tuesdays.',
   '(909) 355-8507', '7695 Sierra Ave<br>Fontana, CA 92336', 'Sierra+Lawnmower+Service+7695+Sierra+Ave+Fontana+CA', ['9:00 AM – 4:00 PM', 'Closed', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 2:00 PM', 'Closed'], ('4.2', 83),
   [('', [('Lawn mower repair', 'The top topic in Google reviews.'), ("Won't start", 'Bring it in instead of guessing, the owner says.'), ('Mowers and parts', 'Ask what is in the store.')])],
   (6728925, 11364122), svc_title='Fixed and back on the lawn.', about_label='The shop')
mk('ricos-auto-repair-smog', {'hero': 'split', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '7.5vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Ricos', 'word': 'Ricos', 'wordsz': '38vw'},
   'Ricos Auto Repair & Smog', 'Auto repair and smog · Arrow Blvd, Fontana', ('Priced fair,', 'foreign or domestic.'), 'Complete repair for foreign and domestic cars on Arrow Boulevard in Fontana, open six days. Pricing is the top topic in Google reviews, and reviewers mention a transmission swap.',
   '(909) 574-1511', '16178 Arrow Blvd<br>Fontana, CA 92335', 'Ricos+Auto+Repair+%26+Smog+16178+Arrow+Blvd+Fontana+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 3:00 PM', 'Closed'], ('4.2', 72),
   [('Upkeep', [('Scheduled maintenance', ''), ('Diagnosis', ''), ('Electrical', ''), ('A/C', '')]), ('Repair', [('Brakes and suspension', ''), ('Transmissions', 'Including swaps.'), ('Engines', '')])],
   (7564866, 8651900), svc_title='The whole car.', find='Yelp lists it as Ricos Auto Repair and Service; ask whether smog checks are done here.')
mk('charlies-onsite-mobile-mechanic', {'hero': 'block', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '7.1vw', 'stretch': '82%', 'svc': 'rows', 'mark': "Charlie's Mobile", 'word': 'On-Site', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   "Charlie's On-Site Mobile Mechanic", 'Mobile mechanic · Chino', ("Car won't start?", 'The mechanic comes to you.'), 'A mobile mechanic around Chino, listed as open 24 hours. Google reviewers mention starters, batteries, a quick diagnosis and fair pricing.',
   '(714) 390-8782', 'Serving Chino<br>Chino, CA', 'Charlie%27s+On-Site+Mobile+Mechanic+Chino+CA', ['Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours'], ('4.0', 56),
   [('', [('Starter replacement', ''), ('Batteries', ''), ('Diagnosis where the car is', 'At home, at work or in a parking lot.'), ('Quick repairs', '')])],
   (8986044, 8985702), call_label='Call Charlie', svc_title='Fixed where it sits.')
svc_area("charlies-onsite-mobile-mechanic", "Serving Chino and nearby", "Chino, CA")
SITES["charlies-onsite-mobile-mechanic"]["find"] = "A mobile service: tell Charlie where the car is when you call."
mk('cr-automotive', {'hero': 'poster', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '9.4vw', 'stretch': '86%', 'svc': 'index', 'mark': 'C R Automotive', 'word': 'C R Auto', 'wordsz': '38vw'},
   'C R Automotive', 'Auto repair · W Holt Ave, Pomona', ('Friendly people,', 'honest mechanics.'), 'General repair and A/C work on West Holt Avenue in Pomona, open six days. Friendly staff is the top topic in Google reviews, followed by honest mechanics and quality work.',
   '(909) 469-6678', '1715 W Holt Ave<br>Pomona, CA 91768', 'C+R+Automotive+1715+W+Holt+Ave+Pomona+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 4:00 PM', 'Closed'], ('4.2', 56),
   [('', [('A/C repair', 'Mentioned in Google reviews.'), ('General repair', ''), ('Maintenance', '')])],
   (7019370, 3817825))
mk('tune-tech-pomona', {'hero': 'photo', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Tune Tech', 'word': 'Tune Tech', 'wordsz': '37vw'},
   'Tune Tech', 'Smog and repair · W Holt Ave, Pomona', ('Smog check', 'and a tune-up.'), 'Smog checks, oil changes and general repair on West Holt Avenue in Pomona. Smog is the top topic in Google reviews.',
   '(909) 622-5131', '402 W Holt Ave<br>Pomona, CA 91768', 'Tune+Tech+402+W+Holt+Ave+Pomona+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 2:00 PM', 'Closed'], ('4.1', 54),
   [('', [('Smog checks', ''), ('Oil changes', ''), ('Batteries and electrical', ''), ('Brakes', ''), ('Engine and exhaust', '')])],
   (16243257, 19541291), hours_note='Google lists Saturday until 4 PM; Yelp lists 2 PM.')
mk('fontana-suspension-auto-repair', {'hero': 'block', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '8.4vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Fontana Suspension', 'word': 'Suspension', 'wordsz': '33vw', 'rowsz': '6.6vw'},
   'Fontana Suspension and Auto Repair', 'Suspension and repair · Foothill Blvd, Fontana', ('Riding rough?', 'Start with suspension.'), 'Suspension and auto repair in Unit A on Foothill Boulevard in Fontana, open weekdays until 6 and Saturdays until 4.',
   '(909) 320-7757', '17474 Foothill Blvd, Unit A<br>Fontana, CA 92335', 'Fontana+Suspension+and+Auto+Repair+17474+Foothill+Blvd+Fontana+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 4:00 PM', 'Closed'], ('4.0', 34),
   [('', [('Suspension', 'Clunks, pulling, a rough ride.'), ('Engine and general repair', ''), ('Call first', 'Describe the problem and the vehicle.')])],
   (40689135, 6106506))
mk('chino-auto-repair', {'hero': 'poster', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Chino Auto Repair', 'word': 'Chino', 'wordsz': '38vw'},
   'Chino Auto Repair', 'Smog and repair · Riverside Dr, Chino', ('Failed smog?', 'Fix it here.'), 'Smog checks for cars and trucks, and repairs for failed smog tests, inside the ARCO on Riverside Drive in Chino. The owner lists ASE-certified, state-licensed technicians and computer diagnostics.',
   '(909) 548-6300', '5715 Riverside Dr<br>Chino, CA 91710', 'Chino+Auto+Repair+5715+Riverside+Dr+Chino+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', 'Closed', 'Closed'], ('4.2', 33),
   [('Smog', [('Smog checks', 'Cars, trucks and SUVs.'), ('Failed smog repair', '')]), ('Repair', [('Computer and electrical diagnostics', 'Domestic and foreign.'), ('Brakes, batteries and A/C', '')])],
   (4480505, 4489735), find='Inside the ARCO station.', svc_title='Pass the next one.')
mk('rudys-autobody-juniper', {'hero': 'photo', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '9.7vw', 'stretch': '86%', 'svc': 'rows', 'mark': "Rudy's Autobody", 'word': "Rudy's", 'wordsz': '38vw', 'rowsz': '6.6vw'},
   "Rudy's Autobody", 'Body and frame · Juniper Ave, Fontana', ('Frame damage?', 'Straightened right.'), 'Body and frame repair on Juniper Avenue in Fontana, for foreign and domestic cars. The owner lists insurance claims, towing and an EZ Liner II frame machine for unibody and full-frame work.',
   '(909) 822-3553', '8265 Juniper Ave<br>Fontana, CA 92335', 'Rudy%27s+Autobody+8265+Juniper+Ave+Fontana+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', 'Closed', 'Closed'], ('4.2', 22),
   [('', [('Frame repair', 'Unibody and full frame, on an EZ Liner II.'), ('Body repair', 'Bumpers and rear-end damage.'), ('Insurance claims', 'Handled at the shop, the owner says.'), ('Towing', 'Ask when you call.')])],
   (11349961, 17429097), hours_note='Google lists 8 AM–5 PM; Yelp lists 7 AM–5 PM.', find="Not the Rudy's Auto Works on Arrow Route.")
mk('ramirez-tree-service', {'hero': 'split', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '6.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Ramirez Tree', 'word': 'Ramirez', 'wordsz': '38vw'},
   'Ramirez Tree Service', 'Tree service · Ontario and Rancho Cucamonga', ('Palm trees,', 'trimmed and cleaned up.'), 'Palm tree trimming, tree work, shrubs and yard clean-up around Ontario and Rancho Cucamonga, listed as open 24 hours. Palm trimming is what Google reviewers mention most.',
   '(909) 230-3103', 'Serving Ontario and Rancho Cucamonga<br>Ontario, CA', 'Ramirez+Tree+Service+Ontario+CA', ['Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours'], ('4.0', 19),
   [('', [('Palm tree trimming', 'The job Google reviewers mention most.'), ('Tree trimming', ''), ('Shrubs', 'Pruning and planting.'), ('Clean-up', 'Front yards and back.')])],
   (35089307, 18355077), call_label='Call Ramirez', svc_nav='Services', about_label='The crew')
svc_area("ramirez-tree-service", "Serving Ontario and Rancho Cucamonga", "Ontario, CA")
mk('don-veverka-auto-services', {'hero': 'poster', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '8.0vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Don Veverka', 'word': 'Veverka', 'wordsz': '38vw', 'serif': True},
   'Don Veverka Auto Services', 'Auto repair · E 9th St, Upland', ('A small shop', 'with five-star reviews.'), 'Auto repair and maintenance on East 9th Street in Upland, rated 4.9 on Google and 5.0 on Yelp. Neither listing shows hours, so call before you come.',
   '(909) 946-9150', '1462 E 9th St<br>Upland, CA 91786', 'Don+Veverka+Auto+Services+1462+E+9th+St+Upland+CA', None, ('4.9', 18),
   [('', [('Maintenance', ''), ('Repairs', 'Call with the year, make and model.')])],
   (4116201, 7540627), find='Yelp lists the shop as Don Veverka Automotive.')
_two("don-veverka-auto-services", ("4.9", "Google · 18 reviews", GM + "Don+Veverka+Auto+Services+1462+E+9th+St+Upland+CA"), ("5.0", "Yelp · 7 reviews", YB + "don-veverka-automotive-upland"))
mk('sas-star-smog-check', {'hero': 'photo', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '9.4vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'SAS Smog Check', 'word': 'SAS', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'SAS Star Certified Smog Check', 'Smog inspection · E 4th St, Ontario', ('STAR smog check,', 'six days a week.'), 'A smog inspection station on East 4th Street in Ontario, open Monday to Saturday 9 to 6. If your DMV notice says STAR station, ask about it on the call.',
   '(909) 638-5067', '2209 E 4th St<br>Ontario, CA 91764', 'SAS+Star+Certified+Smog+Check+2209+E+4th+St+Ontario+CA', ['9:00 AM – 6:00 PM', '9:00 AM – 6:00 PM', '9:00 AM – 6:00 PM', '9:00 AM – 6:00 PM', '9:00 AM – 6:00 PM', '9:00 AM – 6:00 PM', 'Closed'], ('4.4', 18),
   [('', [('Smog inspection', 'Bring your DMV renewal notice.'), ('STAR certified', 'In the name. Confirm on the call.'), ('Saturdays', 'Open 9 to 6.')])],
   (8985913, 4489762))
mk('jesus-tree-service', {'hero': 'split', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '7.4vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Jesus Tree Service', 'word': 'Jesus Tree', 'wordsz': '33vw'},
   'Jesus Tree Service Landscaping', 'Tree service and landscaping · Chino', ('Trees and yards,', 'around Chino.'), 'Tree service and landscaping around Chino, Monday to Saturday from 7 AM. Rated 4.3 on Google.',
   '(909) 757-4979', 'Serving Chino<br>Chino, CA', 'Jesus+Tree+Service+Landscaping+Chino+CA', ['7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', '7:00 AM – 6:00 PM', 'Closed'], ('4.3', 16),
   [('', [('Tree trimming', ''), ('Tree removal', 'Call to describe the tree.'), ('Landscaping', '')])],
   (34581908, 38936344), call_label='Call now', svc_nav='Services', about_label='The crew')
svc_area("jesus-tree-service", "Serving Chino and nearby", "Chino, CA")
mk('socal-automotive-repair', {'hero': 'block', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '8.3vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'So.Cal Automotive', 'word': 'So.Cal', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'So.Cal Automotive Repair', 'Auto repair · W California St, Ontario', ('Affordable repairs', 'on California Street.'), 'General auto repair on West California Street in Ontario, rated 4.6 on Google, where reviewers call it affordable. Google lists no hours, so call before you come.',
   '(909) 241-6822', '520 W California St<br>Ontario, CA 91762', 'So.Cal+Automotive+Repair+520+W+California+St+Ontario+CA', None, ('4.6', 15),
   [('', [('General repair', 'Call with the year, make and model.'), ('Quotes', 'Reviewers call it affordable.')])],
   (4116228, 16243260))
mk('torres-truck-repair', {'hero': 'photo', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '7.7vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Torres Truck', 'word': 'Torres', 'wordsz': '38vw'},
   'Torres Truck Repair & Road Services', 'Truck repair · Boyle Ave, Fontana', ('Heavy-duty down?', 'Road service from Boyle.'), 'Truck and trailer repair in Suite A on Boyle Avenue in Fontana: heavy-duty trucks, construction equipment, roadside service, diesel smog tests, oil changes and clutch adjustment.',
   '(909) 429-0232', '14838 Boyle Ave, Ste A<br>Fontana, CA 92337', 'Torres+Truck+Repair+14838+Boyle+Ave+Fontana+CA', ['10:00 AM – 7:00 PM', '10:00 AM – 7:00 PM', '10:00 AM – 7:00 PM', '10:00 AM – 7:00 PM', '10:00 AM – 7:00 PM', '9:00 AM – 3:00 PM', 'Closed'], ('4.2', 14),
   [('In the shop', [('Truck and trailer repair', 'Heavy-duty included.'), ('Construction equipment', ''), ('Oil changes and clutch adjustment', '')]), ('On the road', [('Roadside service', 'Tell them where the truck is.'), ('Diesel smog tests', '')])],
   (7019607, 5578887), hours_note='Google lists weekdays 10 AM–7 PM; Yelp lists 8 AM–5 PM Monday to Saturday.')
mk('pomona-car-care', {'hero': 'split', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '7.1vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Pomona Car Care', 'word': 'Car Care', 'wordsz': '38vw'},
   'Pomona Car Care', 'Auto repair · E Mission Blvd, Pomona', ('Car care', 'at the 76 on Mission.'), 'Auto repair and maintenance at the 76 station on East Mission Boulevard in Pomona, rated 4.8 on Google. Neither listing shows hours, so call before you come.',
   '(909) 629-4863', '1207 E Mission Blvd<br>Pomona, CA 91766', 'Pomona+Car+Care+1207+E+Mission+Blvd+Pomona+CA', None, ('4.8', 12),
   [('', [('Maintenance', ''), ('Repairs', 'Call with the year, make and model.')])],
   (10497629, 29198153), find='At the 76 station.')
_two("pomona-car-care", ("4.8", "Google · 12 reviews", GM + "Pomona+Car+Care+1207+E+Mission+Blvd+Pomona+CA"), ("4.0", "Yelp · 3 reviews", YB + "pomona-car-care-pomona"))
mk('dxm12-chimney-inspection', {'hero': 'block', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '8.4vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'DXM12 Chimney', 'word': 'Chimney', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'DXM12 Chimney Inspection Services', 'Chimney inspection · Fontana', ('Chimney checked', 'before the first fire.'), 'Chimney inspection and sweeping around Fontana, listed as open 24 hours. Call to book an inspection before the first cold night.',
   '(909) 382-8194', 'Serving Fontana<br>Fontana, CA', 'DXM12+Chimney+Inspection+Services+Fontana+CA', ['Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours', 'Open 24 hours'], ('4.2', 12),
   [('', [('Chimney inspection', ''), ('Chimney sweeping', ''), ('Before you buy or sell', 'Ask about an inspection for the sale.')])],
   (13543563, 16172158), call_label='Call to book', svc_nav='Services', about_label='The service')
svc_area("dxm12-chimney-inspection", "Serving Fontana and nearby", "Fontana, CA")
mk('a-v-auto-repair', {'hero': 'poster', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '9.2vw', 'stretch': '80%', 'svc': 'index', 'mark': 'A & V Auto', 'word': 'A & V', 'wordsz': '38vw'},
   'A & V Auto Repair', 'Auto repair · W State St, Ontario', ('Auto repair', 'in Suite H on State.'), 'Auto repair in Suite H on West State Street in Ontario, rated 4.5 on Google. Google lists no hours, so call before you come and describe the problem.',
   '(909) 391-8699', '949 W State St, Ste H<br>Ontario, CA 91762', 'A+%26+V+Auto+Repair+949+W+State+St+Ontario+CA', None, ('4.5', 12),
   [('', [('Auto repair', 'Call with the year, make and model.'), ('Diagnosis', '')])],
   (20872011, 4480461))
mk('t4-auto-tech', {'hero': 'split', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '8.8vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'T 4 Auto Tech', 'word': 'T 4', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'T 4 Auto Tech', 'Auto repair · Indian Hill Blvd, Pomona', ("Indian Hill's", 'auto tech.'), 'Auto repair on Indian Hill Boulevard in Pomona, rated 5.0 on Google and 4.5 on Yelp from 21 reviews. Neither listing shows usable hours, so call before you come.',
   '(909) 621-2369', '708 Indian Hill Blvd<br>Pomona, CA 91767', 'T+4+Auto+Tech+708+Indian+Hill+Blvd+Pomona+CA', None, ('5.0', 10),
   [('', [('Auto repair', 'Call with the year, make and model.'), ('Maintenance', ''), ('Wiper blades', 'Listed on Yelp.')])],
   (8478261, 3807297))
_two("t4-auto-tech", ("4.5", "Yelp · 21 reviews", YB + "t4-auto-tech-pomona"), ("5.0", "Google · 10 reviews", GM + "T+4+Auto+Tech+708+Indian+Hill+Blvd+Pomona+CA"))
mk('calderon-landscaping', {'hero': 'block', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Calderon', 'word': 'Calderon', 'wordsz': '38vw'},
   'Calderon Landscaping & Grass Painting', 'Landscaping · Pomona', ('Brown lawn?', 'Paint it green.'), 'Landscaping and grass painting around Pomona, six days a week from 7 AM. Grass painting, which turns a brown or dormant lawn green, is the service Google reviewers mention.',
   '(909) 248-6913', 'Serving Pomona<br>Pomona, CA', 'Calderon+Landscaping+%26+Grass+Painting+Pomona+CA', ['7:00 AM – 5:30 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:30 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', 'Closed'], ('4.4', 10),
   [('', [('Grass painting', 'Mentioned in Google reviews.'), ('Landscaping', ''), ('Yard upkeep', 'Call to describe the yard.')])],
   (4162016, 38936338), call_label='Call Calderon', svc_nav='Services', about_label='The crew')
svc_area("calderon-landscaping", "Serving Pomona and nearby", "Pomona, CA")
mk('central-truck-body', {'hero': 'poster', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Central Truck Body', 'word': 'Central', 'wordsz': '38vw'},
   'Central Truck Body Inc', 'Truck parts · Valley Blvd, Fontana', ('Truck body parts,', 'on Valley Boulevard.'), 'A truck parts supplier on Valley Boulevard in Fontana, open weekdays 7 to 3:30. Call with the part and the truck before you drive over.',
   '(909) 356-0388', '14984 1/2 Valley Blvd<br>Fontana, CA 92335', 'Central+Truck+Body+Inc+14984+Valley+Blvd+Fontana+CA', ['7:00 AM – 3:30 PM', '7:00 AM – 3:30 PM', '7:00 AM – 3:30 PM', '7:00 AM – 3:30 PM', '7:00 AM – 3:30 PM', 'Closed', 'Closed'], ('4.3', 10),
   [('', [('Truck parts', 'Call with the make, model and part.'), ('Truck bodies', 'In the name. Ask what they build or fit.'), ('Early hours', 'Open from 7 AM on weekdays.')])],
   (29348624, 9576099), svc_label='What they supply', svc_title='Parts for working trucks.')
mk('almazans-landscape', {'hero': 'photo', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '8.3vw', 'stretch': '80%', 'svc': 'rows', 'mark': "Almazan's", 'word': "Almazan's", 'wordsz': '37vw', 'rowsz': '6.6vw'},
   "Almazan's Landscape", 'Landscaping · Fontana and Pomona', ('Hard-working crew,', 'finished yard.'), 'Landscaping around Fontana and Pomona, rated 4.6 on Google, where reviewers mention a hard-working crew. Ask on the call about concrete, artificial grass and irrigation.',
   '(909) 837-7122', 'Serving Fontana and Pomona<br>Fontana, CA', 'Almazan%27s+landscape+Fontana+CA', ['6:30 AM – 7:00 PM', '6:30 AM – 7:00 PM', '6:30 AM – 7:00 PM', '6:30 AM – 7:00 PM', '6:30 AM – 7:00 PM', '6:30 AM – 7:00 PM', '7:00 AM – 6:00 PM'], ('4.6', 9),
   [('', [('Landscaping', ''), ('Concrete and steps', 'Ask on the call.'), ('Artificial grass and irrigation', 'Ask on the call.')])],
   (40582859, 33529055), call_label="Call Almazan's", svc_nav='Services', about_label='The crew', hours_note="These are Google's hours; another listing shows 7:30 AM–8 PM every day.")
svc_area("almazans-landscape", "Serving Fontana and Pomona", "Fontana, CA")
mk('garys-automotive', {'hero': 'block', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '9.2vw', 'stretch': '78%', 'svc': 'index', 'mark': "Gary's Automotive", 'word': "Gary's", 'wordsz': '38vw'},
   "Gary's Automotive", 'Engines and brakes · Merrill Ave, Fontana', ('Brakes and', 'performance engines.'), 'Engine rebuilding, performance engines and brakes in Suite A on Merrill Avenue in Fontana. Rated 4.4 on Google.',
   '(909) 823-6171', '16600 Merrill Ave, Ste A<br>Fontana, CA 92335', 'Gary%27s+Automotive+16600+Merrill+Ave+Fontana+CA', ['9:00 AM – 5:00 PM', '9:00 AM – 5:00 PM', '9:00 AM – 5:00 PM', '9:00 AM – 5:00 PM', '9:00 AM – 5:00 PM', 'Closed', 'Closed'], ('4.4', 7),
   [('', [('Engine rebuilding', ''), ('Performance engines', ''), ('Brakes', ''), ('Maintenance', '')])],
   (8478265, 8986139), hours_note="Google lists no hours; these are Yelp's.")
mk('p-r-auto-electric', {'hero': 'poster', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '8.4vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'P & R Auto Electric', 'word': 'P & R', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'P & R Auto Electric Repair', 'Auto electrical · Holt Blvd, Montclair', ('Auto electrical', 'and general mechanics.'), 'Auto electrical service and general mechanical work in Unit E1 on Holt Boulevard in Montclair. The owner describes it in Spanish: mecánica general y eléctrico.',
   '(909) 447-4128', '5438 Holt Blvd, Unit E1<br>Montclair, CA 91763', 'P+%26+R+Auto+Electric+Repair+5438+Holt+Blvd+Montclair+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 3:00 PM', 'Closed'], ('4.1', 7),
   [('', [('Auto electrical', 'Batteries, starters, wiring and lights.'), ('General mechanics', ''), ('Saturdays', 'Open 8 to 3.')])],
   (4480531, 8478268), hours_note="Google lists no hours; these are Yelp's.")
mk('aa-handyman-services', {'hero': 'photo', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'AA Handyman', 'word': 'AA', 'wordsz': '38vw'},
   'AA Handyman Services', 'Handyman · Pomona', ('Handyman work,', 'rated 5.0.'), 'A handyman serving Pomona and nearby, Monday to Saturday 7 to 7, rated 5.0 on Google. Call to describe the job.',
   '(424) 207-4631', 'Serving Pomona<br>Pomona, CA', 'AA+Handyman+Services+Pomona+CA', ['7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', 'Closed'], ('5.0', 7),
   [('', [('Home repairs', 'Describe the job when you call.'), ('Installs', ''), ('Odd jobs', '')])],
   (5691544, 5691521), call_label='Call now', svc_nav='Services', about_label='The handyman')
svc_area("aa-handyman-services", "Serving Pomona and nearby", "Pomona, CA")
mk('marios-garden-service', {'hero': 'split', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '6.6vw', 'stretch': '80%', 'svc': 'index', 'mark': "Mario's Garden", 'word': "Mario's", 'wordsz': '38vw', 'on_acc': '#1A1A17'},
   "Mario's Garden Service", 'Gardening · Fontana', ('Lawns and gardens,', 'seven days.'), 'Gardening, landscaping and lawn service around Fontana, 9 to 4 every day of the week. Rated 4.7 on Google.',
   '(951) 218-0569', 'Serving Fontana<br>Fontana, CA', 'Mario%27s+Garden+Service+Fontana+CA', ['9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM', '9:00 AM – 4:00 PM'], ('4.7', 6),
   [('', [('Gardening', ''), ('Lawn service', ''), ('Landscaping', '')])],
   (32427439, 11400230), call_label='Call Mario', svc_nav='Services', about_label='The gardener')
svc_area("marios-garden-service", "Serving Fontana and nearby", "Fontana, CA")
mk('claremont-tire-auto-center', {'hero': 'poster', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Claremont Tire', 'word': 'Claremont', 'wordsz': '37vw', 'rowsz': '6.6vw'},
   'Claremont Tire & Auto Center', 'Tires and repair · E Arrow Hwy, Montclair', ('Tires first.', 'Repairs too.'), 'A tire shop with auto repair in Suite B on East Arrow Highway in Montclair, open weekdays. Rated 4.8 on Google.',
   '(909) 625-3848', '4711 E Arrow Hwy, Ste B<br>Montclair, CA 91763', 'Claremont+Tire+%26+Auto+Center+4711+E+Arrow+Hwy+Montclair+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '9:00 AM – 5:00 PM', 'Closed', 'Closed'], ('4.8', 5),
   [('', [('Tires', 'Call with your tire size.'), ('Repairs and maintenance', '')])],
   (3806252, 16023877))
_two("claremont-tire-auto-center", ("4.8", "Google · 5 reviews", GM + "Claremont+Tire+%26+Auto+Center+4711+E+Arrow+Hwy+Montclair+CA"), ("4.0", "Yelp · 4 reviews", YB + "claremont-tire-and-auto-center-montclair"))
mk('fr-garcias-landscaping', {'hero': 'photo', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': "F&R Garcia's", 'word': "Garcia's", 'wordsz': '38vw'},
   "F&R Garcia's Landscaping", 'Landscaping · Ontario', ('Trees, shrubs', 'and sprinklers.'), 'Landscaping, tree care, gardening and irrigation in Ontario, Monday to Saturday from 7 AM. Rated 4.2 on Google.',
   '(909) 292-5122', 'Serving Ontario<br>Ontario, CA', 'F%26R+Garcia%27s+Landscaping+Ontario+CA', ['7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', '7:00 AM – 5:00 PM', 'Closed'], ('4.2', 5),
   [('Yard', [('Landscaping', ''), ('Gardening', ''), ('Irrigation', '')]), ('Trees and shrubs', [('Tree care', ''), ('Pest and disease care', 'For trees and shrubs.')])],
   (24595769, 4920293), call_label="Call Garcia's", svc_nav='Services', about_label='The crew')
svc_area("fr-garcias-landscaping", "Serving Ontario and nearby", "Ontario, CA")

# ---- Build batch 20, 2026-12-07: the check-website-first rows whose domains are parked or placeholders, and Don Cortez's Ontario shop ----
_ALT.update({8478244: 'Mechanic repairing a car engine in a workshop', 8985450: 'Mechanic doing engine maintenance in a garage', 33814735: 'Mechanic repairing a car in an auto workshop', 37809559: 'A man using a polishing machine on a red car', 9606950: 'A set of wrenches in a toolbox', 8985518: 'Mechanic in blue overalls working on an engine in a garage', 4488654: "A mechanic inspecting a car's undercarriage in a neon-lit garage", 8985918: 'An automotive tool set in an open case on a workbench', 5218004: 'Gardener in a rubber glove holding a metal trowel', 12792322: 'Brick pathway through a green garden', 8478277: 'Mechanic in blue coveralls doing engine maintenance outdoors', 4022543: 'Steel disc brake on a car without its wheel', 40300577: 'Mechanic working under a car in a garage', 8985672: 'A mechanic in a blue uniform inspecting an engine', 13746765: 'Black and white photo of a man with stacked tires', 37002235: 'Black and white stacked vehicle tires'})
mk('general-auto-care', {'hero': 'block', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.0vw', 'stretch': '80%', 'svc': 'index', 'mark': 'General Auto Care', 'word': 'General', 'wordsz': '38vw'},
   'General Auto Care', 'Auto repair · Ramona Ave, Montclair', ('Helpful people.', 'Trusted mechanics.'), 'General repair and maintenance on Ramona Avenue in Montclair, open six days: brakes, batteries and electrical, engines, lights and air conditioning. Google reviewers single out helpful staff.',
   '(909) 391-7173', '10662 Ramona Ave<br>Montclair, CA 91763', 'General+Auto+Care+10662+Ramona+Ave+Montclair+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 2:00 PM', 'Closed'], ('4.7', 39),
   [('Everyday', [('Vehicle maintenance', ''), ('Brakes', ''), ('Batteries and electrical', ''), ('Lights', '')]), ('Bigger jobs', [('Engine repair', ''), ('A/C', '')])],
   (8478244, 8985450), svc_title='Maintenance to engines.', hours_note='Yelp lists weekday and Saturday opening at 8:30 AM.')
_two("general-auto-care", ("4.7", "Google · 39 reviews", GM + "General+Auto+Care+10662+Ramona+Ave+Montclair+CA"), ("4.5", "Yelp · 26 reviews", YB + "general-auto-care-montclair-2"))
mk('perfect-image-collision-center', {'hero': 'photo', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Perfect Image', 'word': 'Perfect Image', 'wordsz': '25vw', 'rowsz': '6.6vw'},
   'Perfect Image Collision Center', 'Collision repair · Slover Ave, Fontana', ('Paint matched.', 'Dents gone.'), 'Collision repair and paint on Slover Avenue in Fontana, open weekdays. Google reviewers mention the paint job by name and call the result perfect.',
   '(909) 574-9000', '15142 Slover Ave<br>Fontana, CA 92337', 'Perfect+Image+Collision+Center+15142+Slover+Ave+Fontana+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', 'Closed', 'Closed'], ('4.7', 30),
   [('', [('Collision repair', ''), ('Paint', 'The job Google reviewers mention most.'), ('Bumper repair', ''), ('Rear-end damage', ''), ('Frame checks', '')])],
   (33814735, 37809559), svc_title='After the accident.', hours_note='Yelp lists Saturday 8 AM–noon; Google lists Saturday closed.')
_two("perfect-image-collision-center", ("4.7", "Google · 30 reviews", GM + "Perfect+Image+Collision+Center+15142+Slover+Ave+Fontana+CA"), ("4.5", "Yelp · 10 reviews", YB + "perfect-image-collision-center-fontana-3"))
mk('european-transmission-rebuild', {'hero': 'split', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '6.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'European Transmission', 'word': 'European', 'wordsz': '38vw'},
   'European Transmission Rebuild', 'Transmissions · Holt Blvd, Montclair', ('European, domestic', 'or import.'), 'Transmission repair and rebuilds in Suite G on Holt Boulevard in Montclair, for European, domestic and import cars. Google reviewers mention quality work, fairness and honesty.',
   '(626) 234-5424', '5521 Holt Blvd, Ste G<br>Montclair, CA 91763', 'European+Transmission+Rebuild+5521+Holt+Blvd+Montclair+CA', ['9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', '9:30 AM – 7:00 PM', 'Closed'], ('4.8', 20),
   [('Transmissions', [('Transmission repair', 'The top topic in Google reviews.'), ('Rebuilds', ''), ('Leak inspection', '')]), ('Also', [('Engine work', ''), ('Electrical and batteries', ''), ('Fluids and filters', '')])],
   (9606950, 8985518), svc_title='Shifts like it should.', hours_note='Google lists longer hours, including Saturday until 10 PM and Sunday mornings.', find='Yelp lists the shop as European Transmission.')
_two("european-transmission-rebuild", ("4.8", "Google · 20 reviews", GM + "European+Transmission+Rebuild+5521+Holt+Blvd+Montclair+CA"), ("4.6", "Yelp · 9 reviews", YB + "european-transmission-montclair-2"))
mk('hi-tech-auto-repair-pomona', {'hero': 'block', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Hi Tech Auto', 'word': 'Hi Tech', 'wordsz': '38vw'},
   'Hi Tech Auto Repair', 'Auto repair and smog · N East End Ave, Pomona', ('Fair prices,', 'friendly staff.'), 'Auto repair and smog checks on North East End Avenue in Pomona, open six days, for cars, trucks and trailers. Google reviewers mention friendly staff and a fair, honest business.',
   '(909) 620-8666', '393 N East End Ave<br>Pomona, CA 91767', 'Hi+Tech+Auto+Repair+393+N+East+End+Ave+Pomona+CA', ['8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 5:00 PM', '8:00 AM – 1:30 PM', 'Closed'], ('4.2', 42),
   [('', [('Smog checks', 'Cars, trucks and trailers.'), ('Brakes and exhaust', ''), ('Batteries and electrical', ''), ('Engine repair and diagnosis', ''), ('Tires', '')])],
   (4488654, 8985918), find="The owner's text on Yelp calls the shop East End Auto Repair.", hours_note='Yelp lists weekdays until 6 PM and Saturday until 4 PM.')
mk('dl-long-landscaping', {'hero': 'poster', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'D L Long', 'word': 'D L Long', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'D L Long Landscaping', 'Landscaping · G St, Chino', ('Landscaping', 'in Chino.'), 'Landscaping on G Street in Chino, rated 4.4 on Google. Neither listing shows usable hours, so call to talk through the yard.',
   '(909) 628-5531', '5475 G St<br>Chino, CA 91710', 'D+L+Long+Landscaping+5475+G+St+Chino+CA', None, ('4.4', 14),
   [('', [('Landscaping', 'Call to describe the yard.'), ('Irrigation', 'Ask on the call.'), ('Upkeep', '')])],
   (5218004, 12792322), call_label='Call D L Long', svc_nav='Services', about_label='The crew')
mk('purrfect-auto-service-pomona', {'hero': 'split', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '6.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Purrfect Auto', 'word': 'Purrfect', 'wordsz': '38vw'},
   'Purrfect Auto Service', 'Auto repair · E Arrow Hwy, Pomona', ('Brakes, oil, smog,', 'six days a week.'), 'Brake repair, oil changes, smog checks, transmission service and maintenance on East Arrow Highway in Pomona, open Monday to Saturday. Rated 4.0 on Yelp from 374 reviews.',
   '(909) 482-2222', '621 E Arrow Hwy<br>Pomona, CA 91767', 'Purrfect+Auto+Service+621+E+Arrow+Hwy+Pomona+CA', ['8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 6:00 PM', 'Closed'], ('3.8', 263),
   [('', [('Brake repair', 'The top Google topic.'), ('Oil changes', ''), ('Smog checks', ''), ('Spark plugs and tune-ups', ''), ('Transmission service', ''), ('Inspections', '')])],
   (8478277, 4022543), svc_title='The everyday stuff, done right.', find='In the Valley Shopping Center. Not the Purrfect on Rio Rancho Road.')
SITES["purrfect-auto-service-pomona"]["ratings"] = [("4.0", "Yelp · 374 reviews", YB + "purrfect-auto-service-pomona-6"), ("3.8", "Google · 263 reviews", GM + "Purrfect+Auto+Service+621+E+Arrow+Hwy+Pomona+CA")]
mk('purrfect-auto-service-ontario', {'hero': 'block', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '9.4vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Purrfect Auto', 'word': 'Purrfect', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Purrfect Auto Service', 'Auto repair · Central Ave, Ontario', ('Smog and brakes.', 'No appointment.'), 'Smog checks, brake work, oil changes and A/C on Central Avenue in Ontario, open Monday to Saturday. Google reviewers mention honest mechanics and coming in without an appointment.',
   '(909) 517-9140', '11075 Central Ave<br>Ontario, CA 91762', 'Purrfect+Auto+Service+11075+Central+Ave+Ontario+CA', ['8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', '8:00 AM – 5:30 PM', 'Closed'], ('3.8', 165),
   [('', [('Smog checks', 'The top Google topic.'), ('Brake work', ''), ('Oil changes', ''), ('A/C', ''), ('Routine maintenance', '')])],
   (40300577, 8985672), svc_title='Walk in, drive out.')
SITES["purrfect-auto-service-ontario"]["ratings"] = [("4.0", "Yelp · 126 reviews", YB + "purrfect-auto-service-ontario"), ("3.8", "Google · 165 reviews", GM + "Purrfect+Auto+Service+11075+Central+Ave+Ontario+CA")]
mk('don-cortez-tire-services-ontario', {'hero': 'poster', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.3vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Don Cortez Ontario', 'word': 'Don Cortez', 'wordsz': '33vw'},
   'Don Cortez Tire Services', 'Tires · N Campus Ave, Ontario', ('Used tires,', 'seven days a week.'), 'New and used tires, fast tire repair, mounting and balancing on North Campus Avenue in Ontario, open every day. The owner says it has been family run since 2009, with brakes, struts, shocks and alignment too.',
   '(909) 218-4924', '117 N Campus Ave<br>Ontario, CA 91764', 'Don+Cortez+Tire+Services+117+N+Campus+Ave+Ontario+CA', ['7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '7:00 AM – 7:00 PM', '8:00 AM – 6:00 PM', '8:00 AM – 5:00 PM'], ('4.2', 377),
   [('Tires', [('Used tires', 'The top Google topic.'), ('New tires', 'All-season, summer, winter and run-flat.'), ('Mounting and balancing', ''), ('Flat repair', '')]), ('Underneath', [('Brakes', ''), ('Struts, shocks and suspension', ''), ('Alignment', ''), ('TPMS repair', '')])],
   (13746765, 37002235), svc_title='Tires, then the rest.', find="Don Cortez's Ontario shop. The Fontana shop on Sierra Ave has its own page.")

# ---- Build batch 21, 2026-12-07: the unresearched rows, built from the lead sheet's own facts (name, phone, address, Google rating and listing) ----
_ALT.update({37750145: "A gardener's hands planting seedlings in soil", 35767022: 'A curved pathway surrounded by greenery', 38190070: 'Repair technician examining an appliance indoors', 5691548: 'Fitter in an apron installing a window', 38936349: 'A person trimming a green hedge with garden shears', 8134817: 'House exterior with a wooden facade and garden', 38673906: 'A gardener watering plants with a watering can', 33162373: 'Trees and shrubs in a landscaped yard', 4489704: 'Mechanic using a light to inspect a classic car on a lift', 7019611: 'Close-up of a worn tire tread', 3999647: 'Red lawn mower cutting grass in a green garden', 37554739: 'A lawn mower on a green backyard lawn', 4162009: 'Close-up of a red lawn mower on a green lawn', 5163420: 'A man in gloves and an apron preparing to mow a lawn', 9029162: 'A worker cutting grass in a park', 12087398: 'A man operating a lawn mower in a green garden', 6870302: 'Mechanic working on car maintenance in a garage', 7541344: 'Mechanic using tools in an auto repair workshop', 7561184: 'Technician in a cap concentrating on an engine repair', 7564858: 'Mechanic fixing truck parts in a repair shop', 4488658: 'A mechanic inspecting a car in a neon-lit garage', 7564871: 'Mechanic using hand tools to fix an engine', 4489721: 'Mechanic fixing a car in a repair garage', 6720551: 'Mechanic fixing the wheel of a blue truck', 8478273: 'Mechanic in blue overalls repairing a car engine', 7006667: 'Mechanic working on a truck in a dimly lit garage', 5691550: 'Workman in an apron mounting a window', 6004890: 'Carpenter using an angle grinder on wood', 8478235: 'Mechanic working on a car engine with the hood open', 7564857: 'A truck mechanic examining an engine in a garage', 8478272: 'A mechanic in overalls working on an engine', 7541351: 'A mechanic working on a truck engine in a dim garage', 6728919: 'Close-up of a person mowing a sunlit lawn', 130154: 'A garden pathway lined with plants and flowers', 8986133: 'An air wrench on a tire in a garage', 5260115: 'A mechanic changing a tire with shop equipment', 7541350: 'Mechanic inspecting a yellow truck engine', 6720518: 'Auto mechanic in uniform with a truck behind him', 9816773: 'A gardener in a straw hat watering flowers', 33985620: 'A garden pathway with trees and shrubs', 5767926: 'Worker in uniform with a cordless drill', 4792525: 'A craftsman with a hammer working on a wall', 6720542: 'Mechanic in uniform inspecting a truck engine', 7565164: 'A worn turbocharger on a workbench', 7564860: 'Mechanic working on a truck engine at night', 6720548: 'Mechanic examining a truck wheel in a garage', 40582857: 'A gardener trimming flowers in an outdoor garden', 39589424: 'A shaped topiary tree in a landscaped garden', 14101894: 'A gardener crouching on a brick pathway in a park', 7174111: 'A garden with lawn, trees and a wooden pathway', 6231862: 'Gardening tools beside a potted flower on a walkway', 12029123: 'A garden walkway with benches', 8092: 'A worker with a hammer and tools', 31544574: 'A man painting an exterior wall from scaffolding', 31501019: 'Classic green car being restored in a garage', 10126667: 'Car being serviced in a well-lit auto repair shop', 7565160: "Mechanic's hands repairing a turbocharger", 7564855: 'Mechanic in a repair shop with a truck behind him', 7019604: 'A mechanic working on a red semi truck in a garage', 4480466: 'Automotive tools hanging on a workshop pegboard', 10126655: 'Tools and ratchets in an auto workshop', 7019392: 'Pliers and a wrench in a workshop', 35001303: 'A person watering plants in a green park', 23070382: 'A wooden staircase through a green garden', 6014518: 'Trimming grass beside a red wooden wall', 38548344: 'A stone pathway through green planting', 4612381: 'Close-up of a textured stucco wall', 5691518: 'Drilling a hinge on a window frame', 4792495: 'Repair tools and screws in a box beside a hammer', 5691701: 'Sanding a wall before painting', 28571826: 'A man polishing a car with an electric buffer', 33814732: 'Car repair garage with a vehicle on a lift', 11139239: 'A man polishing a car with a buffing machine', 14615269: 'A worker polishing a vehicle', 6014520: 'Trimming grass with a string trimmer', 17460104: 'A stone fountain in a garden with shrubs', 38936347: 'Close-up of hedges being trimmed with garden shears', 9678161: 'Hydrangeas and greenery against a brick wall', 5163432: 'A man using a lawn mower in an outdoor garden', 32907363: 'A sunny backyard garden with flowers', 9620213: 'Clearing leaves with a blower', 12440082: 'A garden with wooden stairs and potted plants', 11400229: 'A worker in protective gear trimming grass', 25972319: 'A backyard garden with flowers and patio furniture', 29288279: 'A grass trimmer cutting a lawn', 17923016: 'A backyard with a wheelbarrow and garden shed', 9620215: 'Using a leaf blower in a backyard', 28936121: 'An outdoor lamp among green plants', 8116107: 'An orange rake on a green lawn', 33768992: 'A garden with plants, flowers and logs', 32254873: 'A wheelbarrow of soil in a garden', 32230885: 'A garden in morning sunlight', 5691589: 'Installing a light switch with a screwdriver', 36884223: 'A man repairing a roof under a blue sky', 4312860: 'Construction tools laid out on a dark surface', 5691501: 'A workman beside a window frame on a workbench', 5768217: 'Attaching a hinge to a wooden window frame', 15406523: 'A man using a power drill indoors', 14953886: 'Plumbing tools and a faucet on a blueprint', 4981803: 'A worker using a power tool to fix a wall', 37178416: 'A carpenter measuring a wooden plank', 33005110: 'A carpenter sanding a wooden surface', 32357250: 'A carpenter cutting wood with a saw', 11127339: 'A carpenter using a hand plane', 36866655: 'A carpenter using a circular saw outdoors', 6790759: 'Sanding wood with an orbital sander', 6790048: 'A carpenter drilling into wood', 5691541: 'Cutting a wooden frame with a plane', 8821530: 'Two carpenters using power tools outdoors', 313776: 'A carpenter at work in a busy workshop', 5974343: 'Hammering a nail into a wooden beam', 5974413: 'Hammering a nail into a wooden plank', 35149468: 'Polishing a car with a power polisher', 37809565: 'Polishing a red car with a buffer', 8335677: 'Close-up of a stainless steel socket set', 17429095: 'Mechanic securing a vehicle on a tow platform', 31040178: 'Dismantled car brake rotor and tools on a garage floor', 8931961: 'Vintage car loaded on a tow truck', 5231138: 'A gardener with a pruner beside a plant', 33123333: 'Using a grass trimmer in a park', 7854134: 'Pruning plants with shears', 5231050: 'Cutting tree sprigs with a pole pruner', 20579991: 'Pruning shrubs with shears in autumn', 9413734: 'Gloved hands trimming a potted plant', 20579988: 'Trimming a shrub with pruning shears', 13779225: 'Pruning branches with shears', 5231041: 'Cutting tree branches with a pole pruner', 12142540: 'Trimming greenery with pruning shears', 38936334: 'Trimming hedges with shears', 6231846: 'Cutting tree branches with a pruner', 7480453: 'A carpenter shaping wood in a workshop', 4491920: 'A carpenter working on wood, seen from behind', 5059649: 'Smoothing wood with an electric sander', 8817851: 'Measuring and marking a wood plank', 3877525: 'A cordless drill in a workshop', 17419782: 'A drill bit boring into wood', 6474194: 'Using a hand drill in a workshop', 8961527: 'Using a power drill on wood outdoors', 5974053: 'Drilling a timber plank', 7285926: 'Working on a wooden piece with a power drill', 14908957: 'Polishing a car in a workshop', 37809557: 'Polishing a red car in a garage', 4294075: 'Automotive brake caliper and disc in a workshop', 28447796: 'Red tow truck on a wet street', 18566999: 'Garden tools on concrete', 32427440: 'A gardener trimming hedges', 38936348: 'Trimming a hedge with shears', 32427438: 'A gardener trimming a green hedge', 6232010: 'Cutting branches with a pruner', 7728054: 'A gardener in gloves planting seedlings', 4622067: 'A metal watering can beside shrubs', 7728869: 'Planting seedlings in gloves', 12247008: 'A bucket and gardening supplies on soil', 6728930: 'Man mowing a lawn with a push mower', 12324564: 'Pruning shears leaning against a tree', 20727438: 'Back view of a man mowing grass', 11397558: 'Gardening gloves, a saw and pruning shears on stone', 173552: 'Mowing grass on a ride-on lawn mower', 4792512: 'Preparing an electric drill on a wooden table', 7058409: 'Hands operating a power tool', 8811530: 'A cordless drill on a wooden surface', 8487757: 'A power drill and hammer on a work floor', 9778302: 'Drilling into a wooden wall', 7218101: 'Hands using a drill on a wall', 8832024: 'Using a power drill on wood in work gloves', 7480246: 'Drilling wood indoors', 8821015: 'Using a cordless drill on a wooden panel', 5768187: 'A worker with a tool near a window during a renovation', 6474200: 'Painting a room with a paint sprayer', 16734519: 'Two men repainting a large wall from a ladder', 5493662: 'Two painters renovating a home', 36153946: 'Two workers painting an interior', 6474341: 'A worker in protective gear painting indoors', 7218579: 'Painting a wall with a roller', 14613134: 'Painting a house shutter blue', 5691610: 'Painting a ceiling with a roller', 6474483: 'Applying gray paint with a roller', 5691693: 'Repairing a door under a work lamp', 5798972: 'Painting a wall with a roller', 7217987: 'Taping a wall before painting', 5691479: 'Plastering a wall in an empty room', 6474135: 'Painting interior walls white', 8488058: "A plumber's wrench on wood", 32588548: 'A plumber repairing a pipe', 6419128: 'Installing steel pipes', 29226620: 'Fitting a radiator pipe with tools', 16509869: 'Fixing pipes with tools', 39885416: 'Bending copper pipe with a pipe bender', 37809558: 'Polishing a red car by hand', 37809562: 'Polishing a red car in a workshop', 20051458: 'Detailing a car hood in a garage', 35149470: 'Polishing a car door with an electric buffer'})
mk('diaz-landscape', {'hero': 'split', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Diaz Landscape', 'word': 'Diaz', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Diaz Landscape', 'Landscaping · Ontario', ('Yards kept', 'the Diaz way.'), 'Landscaping around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 775-3108', 'Serving Ontario<br>Ontario, CA', 'Diaz+Landscape+Ontario+CA', None, ('4.4', 50),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (37750145, 35767022), svc_title='Yards, kept up.', call_label='Call Diaz Landscape', svc_nav='Services', about_label='The crew')
lean('diaz-landscape', 'https://www.google.com/maps/place/?q=place_id:ChIJ26byZqo1w4ARE7I02pPz1lw', 4.4, 50, ('Comes to you', 'Ontario, CA'))
mk('valencia-handyman', {'hero': 'poster', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Valencia', 'word': 'Valencia', 'wordsz': '38vw', 'serif': True},
   'Valencia Handyman', 'Handyman · Fontana', ('Fix-it list?', 'Call Valencia.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 418-0569', 'Serving Fontana<br>Fontana, CA', 'Valencia+Handyman+Fontana+CA', None, ('4.9', 50),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (38190070, 5691548), svc_title='The fix-it list.', call_label='Call Valencia', svc_nav='Services', about_label='The crew')
lean('valencia-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJrwH5yfxNw4ARaK45lEAoy4U', 4.9, 50, ('Comes to you', 'Fontana, CA'))
mk('garcias-gardening-tree-service', {'hero': 'photo', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '8.3vw', 'stretch': '82%', 'svc': 'index', 'mark': "Garcia's", 'word': "Garcia's", 'wordsz': '38vw'},
   "Garcia's Gardening & Tree Service", 'Gardening and trees · Chino', ('Gardens and trees,', 'both handled.'), 'Gardening and tree service around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(818) 399-6462', 'Serving Chino<br>Chino, CA', 'Garcia+s+Gardening+Tree+Service+Chino+CA', None, ('5', 36),
   [('', [('Tree service', 'Describe the trees on the call.'), ('Gardening', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (38936349, 8134817), svc_title='Trees and gardens.', call_label="Call Garcia's", svc_nav='Services', about_label='The crew')
lean('garcias-gardening-tree-service', 'https://www.google.com/maps/place/?q=place_id:ChIJv4RiO1m-D4wREt2NAZSu8oc', 5, 36, ('Comes to you', 'Chino, CA'))
mk('ready2list-clean-ups', {'hero': 'split', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Ready2List', 'word': 'Ready2List', 'wordsz': '33vw', 'rowsz': '6.6vw'},
   'Ready2List Residential Clean-Ups', 'Residential clean-ups · Rancho Cucamonga', ('Clean yard,', 'ready to list.'), 'Residential clean-ups around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 243-4498', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Ready2List+Residential+Clean+Ups+9340+Foothill+Blvd+Rancho+Cucamonga+CA', None, ('5', 32),
   [('', [('Yard and property clean-ups', 'Ask what the job includes.'), ('Estimates', 'Ask for a price before work starts.')])],
   (38673906, 33162373), svc_title='Cleared and ready.', call_label='Call Ready2List', svc_nav='Services', about_label='The crew')
lean('ready2list-clean-ups', 'https://www.google.com/maps/place/?q=place_id:ChIJo_DU8LMGQwMRkamXRkrwHac', 5, 32, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('j-v-auto-parts', {'hero': 'block', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'J & V Auto Parts', 'word': 'J & V', 'wordsz': '38vw'},
   'J & V Auto Parts & Accessories', 'Auto parts · E Holt Blvd, Ontario', ('Parts on Holt,', 'accessories too.'), "Auto parts and accessories at 802 E Holt Blvd in Ontario. Call to check the hours and what's in stock.",
   '(909) 509-9231', '802 E Holt Blvd<br>Ontario, CA', 'J+V+Auto+Parts+Accessories+802+E+Holt+Blvd+Ontario+CA', None, ('2.8', 107),
   [('', [('Auto parts', 'Call with the year, make and model.'), ('Accessories', "Ask what's in stock.")])],
   (4489704, 7019611), svc_title='Parts and extras.')
lean('j-v-auto-parts', 'https://www.google.com/maps/search/J+%26+V+Auto+Parts+%26+Accessories+802+E+Holt+Blvd+Ontario+CA', 2.8, 107, None)
mk('a1-power-equipment', {'hero': 'photo', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '8.3vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'A-1 Power', 'word': 'A-1', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'A-1 Power Equipment', 'Mower sales and repair · Foothill Blvd, Fontana', ("Mower won't start?", 'Bring it to A-1.'), 'Lawn mower sales, repair and service at 15690 Foothill Blvd in Fontana. Call to check the hours before bringing the mower in.',
   '(909) 427-8098', '15690 Foothill Blvd<br>Fontana, CA', 'A+1+Power+Equipment+15690+Foothill+Blvd+Fontana+CA', None, ('2.9', 102),
   [('', [('Lawn mower repair', 'Call before bringing it in.'), ('Service', 'Ask about tune-ups.'), ('Sales', "Ask what's in the shop.")])],
   (3999647, 37554739), svc_title='Buy it, fix it, keep it running.', call_label='Call A-1 Power', svc_nav='Services')
lean('a1-power-equipment', 'https://www.google.com/maps/place/?q=place_id:ChIJc-axOI9Lw4AR9bsoQ-Epj8I', 2.9, 102, None)
mk('fast-lawn-mower', {'hero': 'split', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '8.4vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Fast Lawn Mower', 'word': 'Fast', 'wordsz': '38vw', 'serif': True},
   'Fast Lawn Mower', 'Lawn mower service · E Mission Blvd, Pomona', ('Mower trouble,', 'handled fast.'), 'Lawn mower service at 995 E Mission Blvd in Pomona. Call to check the hours before bringing the mower in.',
   '(909) 461-3323', '995 E Mission Blvd<br>Pomona, CA', 'Fast+Lawn+Mower+995+E+Mission+Blvd+Pomona+CA', None, ('3.8', 72),
   [('', [('Lawn mower repair', 'Call before bringing it in.'), ('Service', 'Ask about tune-ups.')])],
   (4162009, 5163420), svc_title='Keep it cutting.', call_label='Call Fast Lawn Mower', svc_nav='Services')
lean('fast-lawn-mower', 'https://www.google.com/maps/place/?q=place_id:ChIJE4V43wkyw4ARVeLCop0HVqY', 3.8, 72, None)
mk('superior-lawn-mower-center', {'hero': 'block', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Superior Mower', 'word': 'Superior', 'wordsz': '38vw'},
   'Superior Lawn Mower Center', 'Lawn mower service · San Bernardino Ave, Fontana', ('Keep the mower', 'running right.'), 'Lawn mower service at 17968 San Bernardino Ave in Fontana. Call to check the hours before bringing the mower in.',
   '(909) 829-3034', '17968 San Bernardino Ave<br>Fontana, CA', 'Superior+Lawn+Mower+Center+17968+San+Bernardino+Ave+Fontana+CA', None, ('3.8', 44),
   [('', [('Lawn mower repair', 'Call before bringing it in.'), ('Service', 'Ask about tune-ups.')])],
   (9029162, 12087398), svc_title='Keep it cutting.', call_label='Call Superior Mower', svc_nav='Services')
lean('superior-lawn-mower-center', 'https://www.google.com/maps/place/?q=place_id:ChIJEVWdxWhLw4ARceUQQTgUMuE', 3.8, 44, None)
mk('reliable-auto-care', {'hero': 'poster', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Reliable', 'word': 'Reliable', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'Reliable Auto Care', 'Auto repair · E Arrow Hwy, Pomona', ('Reliable by name,', 'on Arrow Hwy.'), 'Auto repair at 615 E Arrow Hwy in Pomona. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 625-1747', '615 E Arrow Hwy<br>Pomona, CA', 'Reliable+Auto+Care+615+E+Arrow+Hwy+Pomona+CA', None, ('3.9', 32),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6870302, 7541344), svc_title='Start with a call.')
lean('reliable-auto-care', 'https://www.google.com/maps/place/?q=place_id:ChIJGX7fAyAuw4AR0gvZbnc0tnU', 3.9, 32, None)
mk('bens-auto-care', {'hero': 'split', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '6.6vw', 'stretch': '78%', 'svc': 'index', 'mark': "Ben's Auto Care", 'word': "Ben's", 'wordsz': '38vw', 'serif': True},
   "Ben's Auto Care", 'Auto repair · Foothill Blvd, Rancho Cucamonga', ("Ben's on Foothill.", 'Car care, close by.'), 'Auto repair at 9795 Foothill Blvd in Rancho Cucamonga. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 945-9718', '9795 Foothill Blvd<br>Rancho Cucamonga, CA', 'Ben+s+Auto+Care+9795+Foothill+Blvd+S+Rancho+Cucamonga+CA', None, ('3.8', 27),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (7561184, 7564858), svc_title='Start with a call.')
lean('bens-auto-care', 'https://www.google.com/maps/place/?q=place_id:ChIJe5Z1T382w4ARqqztTb5DSv8', 3.8, 27, None)
mk('blancas-auto-accessories', {'hero': 'block', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'rows', 'mark': "Blanca's", 'word': "Blanca's", 'wordsz': '38vw', 'rowsz': '6.6vw'},
   "Blanca's Auto Accessories", 'Auto accessories · Merrill Ave, Fontana', ('Dress up the ride', "at Blanca's."), "Auto accessories at 16309 Merrill Ave in Fontana. Call to check the hours and what's in stock.",
   '(909) 574-0225', '16309 Merrill Ave<br>Fontana, CA', 'Blanca+s+Auto+Accessories+16309+Merrill+Ave+Fontana+CA', None, ('3.7', 18),
   [('', [('Auto accessories', "Ask what's in stock."), ('Installation', 'Ask whether they install it.')])],
   (4488658, 7564871), svc_title='Extras for the car.')
lean('blancas-auto-accessories', 'https://www.google.com/maps/place/?q=place_id:ChIJ6UJmaYRMw4ARaQEM6iPSrCk', 3.7, 18, None)
mk('leos-auto-repair', {'hero': 'poster', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': "Leo's Auto", 'word': "Leo's", 'wordsz': '38vw'},
   "Leo's Auto Repair", 'Auto repair · Historic Rte 66, Fontana', ('Repairs on', 'Route 66.'), 'Auto repair at 16666 Historic Rte 66 in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 384-2405', '16666 Historic Rte 66<br>Fontana, CA', 'Leo+s+Auto+Repair+16666+Historic+Rte+66+Fontana+CA', None, ('3.8', 18),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (4489721, 6720551), svc_title='Start with a call.')
lean('leos-auto-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJZd02Z2RMw4ARj44RiOWAGbY', 3.8, 18, None)
mk('garcias-auto-repair-pomona', {'hero': 'photo', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': "Garcia's Auto", 'word': "Garcia's", 'wordsz': '38vw', 'serif': True},
   "Garcia's Auto Repair", 'Auto repair · W Holt Ave, Pomona', ('Car trouble?', "Garcia's on Holt."), 'Auto repair at 770 W Holt Ave in Pomona. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 461-0838', '770 W Holt Ave<br>Pomona, CA', 'Garcia+s+Auto+Repair+770+W+Holt+Ave+Pomona+CA', None, ('3.5', 18),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8478273, 7006667), svc_title='Start with a call.')
lean('garcias-auto-repair-pomona', 'https://www.google.com/maps/place/?q=place_id:ChIJlZozvN8tw4AR8nPSw63DaB4', 3.5, 18, None)
mk('golden-hand-handyman', {'hero': 'block', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Golden Hand', 'word': 'Golden Hand', 'wordsz': '30vw', 'rowsz': '6.6vw'},
   'Golden Hand Handyman', 'Handyman · Fontana', ('A golden hand', 'for home repairs.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 236-4163', 'Serving Fontana<br>Fontana, CA', 'Golden+Hand+Handyman+Fontana+CA', None, ('2.8', 9),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5691550, 6004890), svc_title='The fix-it list.', call_label='Call Golden Hand', svc_nav='Services', about_label='The crew')
lean('golden-hand-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJQV6B2NLXwoARr8LXHxRhRBI', 2.8, 9, ('Comes to you', 'Fontana, CA'))
mk('fontana-mechanics', {'hero': 'poster', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Fontana Mechanics', 'word': 'Mechanics', 'wordsz': '37vw'},
   'Fontana Mechanics', 'Auto repair · Foothill Blvd, Fontana', ('Mechanics', 'on Foothill.'), 'Auto repair at 17494 Foothill Blvd in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 822-9328', '17494 Foothill Blvd<br>Fontana, CA', 'Fontana+Mechanics+17494+Foothill+Blvd+Fontana+CA', None, ('3.6', 7),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8478235, 7564857), svc_title='Start with a call.')
lean('fontana-mechanics', 'https://www.google.com/maps/place/?q=place_id:ChIJixX7WVhMw4ARKxXoqqIwnnM', 3.6, 7, None)
mk('diamond-auto-shop', {'hero': 'photo', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Diamond Auto Shop', 'word': 'Diamond', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'Diamond Auto Shop', 'Auto repair · Rio Rancho Rd, Pomona', ('Repairs off', 'Rio Rancho Road.'), 'Auto repair at 45 Rio Rancho Rd, #4B in Pomona. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 629-8111', '45 Rio Rancho Rd, #4B<br>Pomona, CA', 'Diamond+Auto+Shop+45+Rio+Rancho+Rd+4B+Pomona+CA', None, ('3.5', 6),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8478272, 7541351), svc_title='Start with a call.')
lean('diamond-auto-shop', 'https://www.google.com/maps/place/?q=place_id:ChIJhehQD5otw4AR6Jv08QBDdVY', 3.5, 6, None)
mk('ruiz-lawn-service', {'hero': 'split', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Ruiz Lawn', 'word': 'Ruiz', 'wordsz': '38vw'},
   'Ruiz Lawn Service', 'Lawn service · Fontana', ('Lawns cut,', 'edges clean.'), 'Lawn service around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 586-4840', 'Serving Fontana<br>Fontana, CA', 'Ruiz+Lawn+Service+15329+Pine+Ave+Fontana+CA', None, ('3.7', 6),
   [('', [('Lawn mowing', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6728919, 130154), svc_title='Cut, edged, done.', call_label='Call Ruiz Lawn', svc_nav='Services', about_label='The crew')
lean('ruiz-lawn-service', 'https://www.google.com/maps/place/?q=place_id:ChIJAQAAAHxOw4ARkeLh2hCHIpc', 3.7, 6, ('Comes to you', 'Fontana, CA'))
mk('city2city-tire-repair', {'hero': 'poster', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'City2City', 'word': 'City2City', 'wordsz': '37vw'},
   'City2City Tire Repair', 'Tire repair · Etiwanda Ave, Rancho Cucamonga', ('Flat tire?', 'Call City2City.'), 'Tire repair at 7951 Etiwanda Ave in Rancho Cucamonga. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 316-0054', '7951 Etiwanda Ave<br>Rancho Cucamonga, CA', 'City2City+Tire+Repair+7951+Etiwanda+Ave+Rancho+Cucamonga+CA', None, ('1.8', 5),
   [('', [('Tire repair', 'Call before you come in.'), ('Tires', 'Ask what sizes are in stock.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8986133, 5260115), svc_title='Flats to new tires.')
lean('city2city-tire-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJ53M4KKVLw4ARymk422c2wkQ', 1.8, 5, None)
mk('complete-auto-repair-pomona', {'hero': 'photo', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Complete Auto', 'word': 'Complete', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Complete Auto Repair', 'Auto repair · Pomona', ('Complete repairs,', 'around Pomona.'), 'Auto repair around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 734-5379', 'Serving Pomona<br>Pomona, CA', 'Complete+Auto+Repair+Pomona+CA', None, ('3.2', 5),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (7541350, 6720518), svc_title='Start with a call.', call_label='Call Complete Auto', svc_nav='Services', about_label='The mechanic')
lean('complete-auto-repair-pomona', 'https://www.google.com/maps/place/?q=place_id:ChIJyceZQu0tw4ARMX5yvcdJnP0', 3.2, 5, ('Call for the shop address', 'Pomona, CA'))
SITES["complete-auto-repair-pomona"]["find"] = "Google does not list a street address. Call for the location."
mk('puentes-gardening', {'hero': 'split', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Puentes', 'word': 'Puentes', 'wordsz': '38vw', 'serif': True},
   'Puentes Gardening Services', 'Gardening · Pomona', ('Puentes', 'keeps it green.'), 'Gardening around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 623-0296', 'Serving Pomona<br>Pomona, CA', 'Puentes+Gardening+Services+1682+Burma+Ct+Pomona+CA', None, ('2.6', 5),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (9816773, 33985620), svc_title='The garden, handled.', call_label='Call Puentes', svc_nav='Services', about_label='The crew')
lean('puentes-gardening', 'https://www.google.com/maps/place/?q=place_id:ChIJMdKTE3cyw4ARn3CM16Mn528', 2.6, 5, ('Comes to you', 'Pomona, CA'))
mk('no-job-too-small-handyman', {'hero': 'block', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'No Job Too Small', 'word': 'Too Small', 'wordsz': '37vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'No Job Too Small Handyman', 'Handyman · Montclair', ('No job', 'too small.'), 'Handyman work around Montclair. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 548-9111', 'Serving Montclair<br>Montclair, CA', 'No+Job+Too+Small+Handyman+10159+Saratoga+Ave+Montclair+CA', None, ('2.2', 5),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5767926, 4792525), svc_title='The fix-it list.', call_label='Call No Job Too Small', svc_nav='Services', about_label='The crew')
lean('no-job-too-small-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJD2853lQxw4ARjh5AmUcCz7w', 2.2, 5, ('Comes to you', 'Montclair, CA'))
mk('e-s-auto-repair', {'hero': 'photo', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '8.3vw', 'stretch': '78%', 'svc': 'index', 'mark': 'E & S Auto', 'word': 'E & S', 'wordsz': '38vw'},
   'E & S Auto Repair', 'Auto repair · Sierra Ave, Fontana', ('Repairs in Suite 9', 'on Sierra Ave.'), 'Auto repair at 9530 Sierra Ave, Ste 9 in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 355-3399', '9530 Sierra Ave, Ste 9<br>Fontana, CA', 'E+S+Auto+Repair+9530+Sierra+Ave+Ste+9+Fontana+CA', None, ('5', 4),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6720542, 7565164), svc_title='Start with a call.')
lean('e-s-auto-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJS2MGwktNw4ARuQy-mVQD15I', 5, 4, None)
mk('frank-auto-maintenance-repair', {'hero': 'split', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '6.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Frank Auto', 'word': 'Frank', 'wordsz': '38vw', 'serif': True},
   'Frank Auto Maintenance & Repair', 'Auto repair · Rio Rancho Rd, Pomona', ('Maintenance first,', 'repairs when needed.'), 'Auto repair at 45 Rio Rancho Rd, #2a in Pomona. Call to describe the problem, ask about hours and get a price before work starts.',
   '(951) 310-2122', '45 Rio Rancho Rd, #2a<br>Pomona, CA', 'Frank+Auto+Maintenance+Repair+45+Rio+Rancho+Rd+2a+Pomona+CA', None, ('5', 4),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (7564860, 6720548), svc_title='Start with a call.')
lean('frank-auto-maintenance-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJz_v3pj4tw4AR-6vdnorDlAI', 5, 4, None)
mk('landscape-maintenance-unlimited', {'hero': 'block', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Maintenance Unlimited', 'word': 'Unlimited', 'wordsz': '37vw', 'rowsz': '6.6vw'},
   'Landscape Maintenance Unlimited', 'Landscaping · Chino', ('Upkeep,', 'unlimited.'), 'Landscaping around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 988-4731', 'Serving Chino<br>Chino, CA', 'Landscape+Maintenance+Unlimited+2145+S+Benson+Ave+Chino+CA', None, ('4', 4),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (40582857, 39589424), svc_title='Yards, kept up.', call_label='Call Maintenance Unlimited', svc_nav='Services', about_label='The crew')
lean('landscape-maintenance-unlimited', 'https://www.google.com/maps/place/?q=place_id:ChIJp45xDQUzw4ARLazrFknpolQ', 4, 4, ('Comes to you', 'Chino, CA'))
mk('greenland-landscape', {'hero': 'poster', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Greenland', 'word': 'Greenland', 'wordsz': '37vw', 'serif': True},
   'Greenland Landscape Inc', 'Landscaping · Montclair', ('Green land,', 'kept that way.'), 'Landscaping around Montclair. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 984-3500', 'Serving Montclair<br>Montclair, CA', 'Greenland+Landscape+Inc+11236+S+Benson+Ave+Montclair+CA', None, ('5', 4),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (14101894, 7174111), svc_title='Yards, kept up.', call_label='Call Greenland', svc_nav='Services', about_label='The crew')
lean('greenland-landscape', 'https://www.google.com/maps/place/?q=place_id:ChIJLYYV_64zw4ARY-CeEzyeIIo', 5, 4, ('Comes to you', 'Montclair, CA'))
mk('ramirez-gardening-services', {'hero': 'split', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '8.3vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Ramirez Gardening', 'word': 'Ramirez', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Ramirez Gardening Services', 'Gardening · Ontario', ('Your garden,', "in Ramirez's care."), 'Gardening around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 223-9529', 'Serving Ontario<br>Ontario, CA', 'Ramirez+Gardening+Services+Ontario+CA', None, ('1.3', 4),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6231862, 12029123), svc_title='The garden, handled.', call_label='Call Ramirez Gardening', svc_nav='Services', about_label='The crew')
lean('ramirez-gardening-services', 'https://www.google.com/maps/place/?q=place_id:ChIJJ395ikA0w4ARTMC8I3DX1W4', 1.3, 4, ('Comes to you', 'Ontario, CA'))
mk('bff-renovations', {'hero': 'block', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'BFF Renovations', 'word': 'BFF', 'wordsz': '38vw'},
   'BFF Renovations', 'Remodeling · Fontana', ('Renovations', 'with BFF.'), 'Remodeling and home improvement around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 660-0838', 'Serving Fontana<br>Fontana, CA', 'BFF+Renovations+Fontana+CA', None, ('5', 4),
   [('', [('Remodeling', 'Describe the project on the call.'), ('Repairs', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (8092, 31544574), svc_title='Bigger projects too.', call_label='Call BFF Renovations', svc_nav='Services', about_label='The crew')
lean('bff-renovations', 'https://www.google.com/maps/place/?q=place_id:ChIJJU0RP-WMfYIRnqNO2TyUyzk', 5, 4, ('Comes to you', 'Fontana, CA'))
mk('chatos-auto-body-repair', {'hero': 'poster', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': "Chato's", 'word': "Chato's", 'wordsz': '38vw', 'serif': True},
   "Chato's Auto Body & Repair", 'Body and repair · Ceres Ave, Fontana', ('Dents out,', "at Chato's."), 'Auto body work and repair at 16624 Ceres Ave, Unit 3 in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 252-0433', '16624 Ceres Ave, Unit 3<br>Fontana, CA', 'Chato+s+Auto+Body+Repair+16624+Ceres+Ave+Unit+3+Fontana+CA', None, ('5', 4),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Mechanical repair', 'Ask on the call.'), ('Estimates', 'Ask for a price before work starts.')])],
   (31501019, 10126667), svc_title='Body work and repairs.')
lean('chatos-auto-body-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJKUiZVuJNw4ARkRB-vI25Hfc', 5, 4, None)
mk('car-care-mechanic-near-you', {'hero': 'photo', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Car Care', 'word': 'Car Care', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Car Care Mechanic Near You', 'Auto repair · Fontana', ('A mechanic', 'near you.'), 'Auto repair around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 486-6891', 'Serving Fontana<br>Fontana, CA', 'Car+Care+Mechanic+Near+You+6614+Tokay+Ave+Fontana+CA', None, ('5', 3),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (7565160, 7564855), svc_title='Start with a call.', call_label='Call Car Care', svc_nav='Services', about_label='The mechanic')
lean('car-care-mechanic-near-you', 'https://www.google.com/maps/place/?q=place_id:ChIJ9atyEAVTw4ARLigSRRbyD30', 5, 3, ('Call for the shop address', 'Fontana, CA'))
_s = SITES["car-care-mechanic-near-you"]  # Google lists a Tokay Ave address, so show it like the other shops
_s.update(addr="6614 Tokay Ave<br>Fontana, CA", kicker="Auto repair · Tokay Ave, Fontana", footer="Car Care Mechanic Near You · Fontana, CA",
          lede="Auto repair at 6614 Tokay Ave in Fontana. Call to describe the problem, ask about hours and get a price before work starts.")
for _k in ("addr_label", "find"):
    _s.pop(_k, None)
mk('lucky-truck-trailer-repair', {'hero': 'block', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '7.5vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Lucky Truck', 'word': 'Lucky', 'wordsz': '38vw'},
   'Lucky Truck & Trailer Repair', 'Truck and trailer repair · Live Oak Ave, Fontana', ('Trucks and trailers,', 'back on the road.'), 'Truck and trailer repair at 9935 Live Oak Ave in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 639-4727', '9935 Live Oak Ave<br>Fontana, CA', 'Lucky+Truck+Trailer+Repair+9935+Live+Oak+Ave+Fontana+CA', None, ('4.7', 3),
   [('', [('Truck repair', 'Call with the make and the problem.'), ('Trailer repair', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (7019604, 4480466), svc_title='Trucks and trailers.')
lean('lucky-truck-trailer-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJ7U3ecwBLw4AR1viUqgl21nU', 4.7, 3, None)
mk('arellanos-auto-repair', {'hero': 'poster', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'rows', 'mark': "Arellano's", 'word': "Arellano's", 'wordsz': '33vw', 'rowsz': '6.6vw', 'serif': True},
   "Arellano's Auto Repair", 'Auto repair · E Arrow Hwy, Montclair', ("Arellano's,", 'Suite C on Arrow.'), 'Auto repair at 5512 E Arrow Hwy, Ste C in Montclair. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 541-4975', '5512 E Arrow Hwy, Ste C<br>Montclair, CA', 'Arellano+s+Auto+Repair+5512+E+Arrow+Hwy+Ste+C+Montclair+CA', None, ('4', 3),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (10126655, 7019392), svc_title='Start with a call.')
lean('arellanos-auto-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJzbXyHwAxw4ARwfE6CHvkkJ0', 4, 3, None)
mk('commercial-garden-maintenance', {'hero': 'photo', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Commercial Garden', 'word': 'Commercial', 'wordsz': '33vw'},
   'Commercial Garden Maintenance Landscaping', 'Commercial landscaping · Fontana', ('Grounds kept', 'for business.'), 'Commercial garden maintenance and landscaping around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(626) 400-0218', 'Serving Fontana<br>Fontana, CA', 'Commercial+Garden+Maintenance+Landscaping+Fontana+CA', None, ('3.7', 3),
   [('', [('Commercial grounds', 'Ask about regular visits.'), ('Landscaping', 'Describe the property on the call.'), ('Estimates', 'Ask for a price before work starts.')])],
   (35001303, 23070382), svc_title='Grounds for business.', call_label='Call Commercial Garden', svc_nav='Services', about_label='The crew')
lean('commercial-garden-maintenance', 'https://www.google.com/maps/place/?q=place_id:ChIJ7c8pdwRLw4AROdY6zDrNWIc', 3.7, 3, ('Comes to you', 'Fontana, CA'))
mk('spirit-landscaping', {'hero': 'split', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Spirit', 'word': 'Spirit', 'wordsz': '38vw', 'on_acc': '#1A1A17'},
   'Spirit Landscaping Inc', 'Landscaping · Rancho Cucamonga', ('Landscaping', 'with spirit.'), 'Landscaping around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 987-8306', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Spirit+Landscaping+Inc+4924+Lone+Acres+Ct+Rancho+Cucamonga+CA', None, ('2.3', 3),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6014518, 38548344), svc_title='Yards, kept up.', call_label='Call Spirit', svc_nav='Services', about_label='The crew')
lean('spirit-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJWdPyuMU3w4ARtOOsg1-lS7k', 2.3, 3, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('hrpainting909z', {'hero': 'poster', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'HR Painting', 'word': 'HR', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'HRPainting909z', 'Painting · Fontana', ('Fresh paint,', '909 style.'), 'Painting around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 255-9555', 'Serving Fontana<br>Fontana, CA', 'HRPainting909z+15049+Rosemary+Dr+Fontana+CA', None, ('5', 3),
   [('', [('Painting', 'Describe the rooms or walls on the call.'), ('Estimates', 'Ask for a price before work starts.')])],
   (4612381, 5691518), svc_title='Fresh coats.', call_label='Call HR Painting', svc_nav='Services', about_label='The crew')
lean('hrpainting909z', 'https://www.google.com/maps/place/?q=place_id:ChIJoYKS8GpLw4AR_bS_fo9Z5HA', 5, 3, ('Comes to you', 'Fontana, CA'))
mk('resource-builders', {'hero': 'photo', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.3vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Resource Builders', 'word': 'Resource', 'wordsz': '38vw'},
   'Resource Builders', 'Handyman · Ontario', ('Builders', 'for home projects.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 552-2308', 'Serving Ontario<br>Ontario, CA', 'Resource+Builders+Ontario+CA', None, ('2.3', 3),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (4792495, 5691701), svc_title='The fix-it list.', call_label='Call Resource Builders', svc_nav='Services', about_label='The crew')
lean('resource-builders', 'https://www.google.com/maps/place/?q=place_id:ChIJ6fR6SxxJw4AReRofTlIemfk', 2.3, 3, ('Comes to you', 'Ontario, CA'))
mk('jmj-autobody', {'hero': 'split', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'JMJ Autobody', 'word': 'JMJ', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'JMJ Autobody', 'Auto body · Fremontia Ave, Fontana', ('Body work', 'by JMJ.'), 'Auto body and collision repair at 10422 Fremontia Ave in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 441-8360', '10422 Fremontia Ave<br>Fontana, CA', 'JMJ+Autobody+10422+Fremontia+Ave+Fontana+CA', None, ('4.3', 3),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (28571826, 33814732), svc_title='Bring the damage.')
lean('jmj-autobody', 'https://www.google.com/maps/place/?q=place_id:ChIJRdu9p0VLw4ARLFCzBZlxa4s', 4.3, 3, None)
mk('mym-auto-body-repair', {'hero': 'block', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'MYM Auto Body', 'word': 'MYM', 'wordsz': '38vw'},
   'MYM Auto Body Repair', 'Auto body · Arrow Route, Fontana', ('Body repair', 'on Arrow Route.'), 'Auto body and collision repair at 15130 Arrow Route in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(626) 672-5802', '15130 Arrow Route<br>Fontana, CA', 'MYM+Auto+Body+Repair+15130+Arrow+Route+Fontana+CA', None, ('4.3', 3),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (11139239, 14615269), svc_title='Bring the damage.')
lean('mym-auto-body-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJH0aW1DVLw4ARpzVBAr5FyHE', 4.3, 3, None)
mk('g-a-landscaping', {'hero': 'photo', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'G & A', 'word': 'G & A', 'wordsz': '38vw'},
   'G & A Landscaping Services', 'Landscaping · Upland', ('Upland yards,', 'G & A.'), 'Landscaping around Upland. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 530-6277', 'Serving Upland<br>Upland, CA', 'G+A+Landscaping+Services+1140+E+Caroline+Ct+Upland+CA', None, ('5', 2),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6014520, 17460104), svc_title='Yards, kept up.', call_label='Call G & A', svc_nav='Services', about_label='The crew')
lean('g-a-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJb-E_4M01w4ARtlYQMq8jzNg', 5, 2, ('Comes to you', 'Upland, CA'))
mk('mauricio-garden-tree-service', {'hero': 'split', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '7.9vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Mauricio', 'word': 'Mauricio', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'Mauricio Garden & Tree Service', 'Gardening and trees · Fontana', ('Gardens, trees,', 'Mauricio.'), 'Gardening and tree service around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 331-0490', 'Serving Fontana<br>Fontana, CA', 'Mauricio+Garden+Tree+Service+8166+Beech+Ave+Fontana+CA', None, ('5', 2),
   [('', [('Tree service', 'Describe the trees on the call.'), ('Gardening', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (38936347, 9678161), svc_title='Trees and gardens.', call_label='Call Mauricio', svc_nav='Services', about_label='The crew')
lean('mauricio-garden-tree-service', 'https://www.google.com/maps/place/?q=place_id:ChIJh6BU1Z9Lw4ARlX9c-P2ts70', 5, 2, ('Comes to you', 'Fontana, CA'))
mk('american-mowing-chino-hills', {'hero': 'block', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'American Mowing', 'word': 'American', 'wordsz': '38vw'},
   'American Mowing Chino Hills', 'Lawn service · Chino Hills', ('Mowing', 'in Chino Hills.'), 'Lawn service around Chino Hills. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 536-2669', 'Serving Chino Hills<br>Chino Hills, CA', 'American+Mowing+Chino+Hills+14071+Peyton+Dr+2382+Chino+Hills+CA', None, ('3', 2),
   [('', [('Lawn mowing', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (5163432, 32907363), svc_title='Cut, edged, done.', call_label='Call American Mowing', svc_nav='Services', about_label='The crew')
lean('american-mowing-chino-hills', 'https://www.google.com/maps/place/?q=place_id:ChIJu6SbAaYyw4ARCebYhiErEBc', 3, 2, ('Comes to you', 'Chino Hills, CA'))
mk('pelayo-landscaping', {'hero': 'poster', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Pelayo', 'word': 'Pelayo', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Pelayo Landscaping Services', 'Landscaping · Pomona', ('Pelayo', 'for the yard.'), 'Landscaping around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 372-9191', 'Serving Pomona<br>Pomona, CA', 'Pelayo+Landscaping+Services+550+N+San+Antonio+Ave+f+Pomona+CA', None, ('5', 2),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (9620213, 12440082), svc_title='Yards, kept up.', call_label='Call Pelayo', svc_nav='Services', about_label='The crew')
lean('pelayo-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJHbgYvERGDIQRqgHnQPTjiAM', 5, 2, ('Comes to you', 'Pomona, CA'))
mk('ortiz-gardening-service', {'hero': 'split', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '7.9vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Ortiz', 'word': 'Ortiz', 'wordsz': '38vw', 'serif': True},
   'Ortiz Gardening Service', 'Gardening · Pomona', ('Pomona gardens,', 'Ortiz-kept.'), 'Gardening around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 545-5156', 'Serving Pomona<br>Pomona, CA', 'Ortiz+Gardening+Service+1933+S+Reservoir+St+Pomona+CA', None, ('5', 2),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (11400229, 25972319), svc_title='The garden, handled.', call_label='Call Ortiz', svc_nav='Services', about_label='The crew')
lean('ortiz-gardening-service', 'https://www.google.com/maps/place/?q=place_id:ChIJk02Hcnkyw4ARd6Ie7weIHuI', 5, 2, ('Comes to you', 'Pomona, CA'))
mk('yard-service-claremont', {'hero': 'block', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Yard Service', 'word': 'Yard', 'wordsz': '38vw'},
   'Yard Service', 'Landscaping · Claremont', ('Claremont', 'yard service.'), 'Landscaping around Claremont. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 621-7818', 'Serving Claremont<br>Claremont, CA', 'Yard+Service+469+Spencer+Ct+Claremont+CA', None, ('5', 2),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (29288279, 17923016), svc_title='Yards, kept up.', call_label='Call Yard Service', svc_nav='Services', about_label='The crew')
lean('yard-service-claremont', 'https://www.google.com/maps/place/?q=place_id:ChIJ6w_tIh8uw4ARuynlE-VKiC0', 5, 2, ('Comes to you', 'Claremont, CA'))
mk('federicos-gardening-landscaping', {'hero': 'poster', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': "Federico's", 'word': "Federico's", 'wordsz': '33vw', 'rowsz': '6.6vw'},
   "Federico's Gardening & Landscaping", 'Gardening · Pomona', ("Federico's", 'on the yard.'), 'Gardening around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 964-4452', 'Serving Pomona<br>Pomona, CA', 'Federico+s+Gardening+Landscaping+538+W+10th+St+Pomona+CA', None, ('5', 2),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (9620215, 28936121), svc_title='The garden, handled.', call_label="Call Federico's", svc_nav='Services', about_label='The crew')
lean('federicos-gardening-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJ_1KN_dstw4ARlzrP8BwV-e8', 5, 2, ('Comes to you', 'Pomona, CA'))
mk('casa-verde-landscape', {'hero': 'photo', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Casa Verde', 'word': 'Casa Verde', 'wordsz': '33vw', 'on_acc': '#1A1A17', 'serif': True},
   'Casa Verde Landscape Maintenance', 'Landscaping · Pomona', ('Casa verde:', 'the green house.'), 'Landscaping around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 483-2494', 'Serving Pomona<br>Pomona, CA', 'Casa+Verde+Landscape+Maintenance+1580+W+2nd+St+Pomona+CA', None, ('3.5', 2),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8116107, 33768992), svc_title='Yards, kept up.', call_label='Call Casa Verde', svc_nav='Services', about_label='The crew')
lean('casa-verde-landscape', 'https://www.google.com/maps/place/?q=place_id:ChIJ6ZxNiAMzw4ARyIj2Z0OiPVg', 3.5, 2, ('Comes to you', 'Pomona, CA'))
mk('dans-gardening-services', {'hero': 'block', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': "Dan's Gardening", 'word': "Dan's", 'wordsz': '38vw', 'rowsz': '6.6vw'},
   "Dan's Gardening Services", 'Gardening · Rancho Cucamonga', ("Dan's", 'on the garden.'), 'Gardening around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 989-1515', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Dan+s+Gardening+Services+8805+Hillside+Rd+Rancho+Cucamonga+CA', None, ('5', 2),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (32254873, 32230885), svc_title='The garden, handled.', call_label="Call Dan's Gardening", svc_nav='Services', about_label='The crew')
lean('dans-gardening-services', 'https://www.google.com/maps/place/?q=place_id:ChIJcakyMxE3w4ARElaVuMmUBjw', 5, 2, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('home-services-handyman', {'hero': 'poster', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Home Services', 'word': 'Home', 'wordsz': '38vw'},
   'Home Services & Handyman', 'Handyman · Rancho Cucamonga', ('Home repairs,', 'Rancho Cucamonga.'), 'Handyman work around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 332-4766', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Home+Services+Handyman+11210+Fourth+St+Rancho+Cucamonga+CA', None, ('5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5691589, 36884223), svc_title='The fix-it list.', call_label='Call Home Services', svc_nav='Services', about_label='The crew')
lean('home-services-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJq05hgtw1w4ARATbO9hmRwW4', 5, 2, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('devine-handyman', {'hero': 'photo', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Devine', 'word': 'Devine', 'wordsz': '38vw', 'serif': True},
   'Devine Handyman', 'Handyman · Ontario', ('Devine', 'fixes it.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 917-4730', 'Serving Ontario<br>Ontario, CA', 'Devine+Handyman+943+W+G+St+Ontario+CA', None, ('2', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (4312860, 5691501), svc_title='The fix-it list.', call_label='Call Devine', svc_nav='Services', about_label='The crew')
lean('devine-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJJx8DC-ozw4AR7HXLsriSdII', 2, 2, ('Comes to you', 'Ontario, CA'))
mk('handyman-pros-ontario', {'hero': 'split', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Handyman Pros', 'word': 'Pros', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Handyman Pros Ontario', 'Handyman · Fontana', ('Handyman', 'pros.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 552-7935', 'Serving Fontana<br>Fontana, CA', 'Handyman+Pros+Ontario+Fontana+CA', None, ('5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5768217, 15406523), svc_title='The fix-it list.', call_label='Call Handyman Pros', svc_nav='Services', about_label='The crew')
lean('handyman-pros-ontario', 'https://www.google.com/maps/place/?q=place_id:ChIJf1B5hbk0w4ARNKE9Q3oeTAM', 5, 2, ('Comes to you', 'Fontana, CA'))
mk('larrys-home-repair', {'hero': 'poster', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': "Larry's", 'word': "Larry's", 'wordsz': '38vw'},
   "Larry's Home Repair & Handyman Service", 'Home repair · Rancho Cucamonga', ("Larry's", 'home repair.'), 'Home repair and maintenance around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 206-5380', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Larry+s+Home+Repair+Handyman+Service+7746+Beryl+St+Rancho+Cucamonga+CA', None, ('2.5', 2),
   [('', [('Home repairs', 'Describe the job on the call.'), ('Maintenance', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (14953886, 4981803), svc_title='Repairs and upkeep.', call_label="Call Larry's", svc_nav='Services', about_label='The crew')
lean('larrys-home-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJc6zt2o82w4ARhpJcV0cEdic', 2.5, 2, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('semper-fi-handyman', {'hero': 'photo', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Semper Fi', 'word': 'Semper Fi', 'wordsz': '37vw', 'rowsz': '6.6vw', 'serif': True},
   'Semper Fi Handyman', 'Handyman · Pomona', ('Semper fi:', 'always faithful.'), 'Handyman work around Pomona. Call to describe the job, ask about hours and get a price before work starts.',
   '(323) 203-8027', 'Serving Pomona<br>Pomona, CA', 'Semper+Fi+Handyman+1153+E+Columbia+Ave+Pomona+CA', None, ('2.5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (37178416, 33005110), svc_title='The fix-it list.', call_label='Call Semper Fi', svc_nav='Services', about_label='The crew')
lean('semper-fi-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJrwCGqeszw4AR6gwOw7-6kuo', 2.5, 2, ('Comes to you', 'Pomona, CA'))
mk('a-plus-handyman-solutions', {'hero': 'split', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'index', 'mark': 'A Plus', 'word': 'A Plus', 'wordsz': '38vw'},
   'A Plus Handyman Solutions', 'Handyman · Fontana', ('A-plus', 'handyman work.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 766-6010', 'Serving Fontana<br>Fontana, CA', 'A+Plus+Handyman+Solutions+Fontana+CA', None, ('5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (32357250, 11127339), svc_title='The fix-it list.', call_label='Call A Plus', svc_nav='Services', about_label='The crew')
lean('a-plus-handyman-solutions', 'https://www.google.com/maps/place/?q=place_id:ChIJaR_o4-9Lw4ARiXQRBuaJ-10', 5, 2, ('Comes to you', 'Fontana, CA'))
mk('dream-handyman', {'hero': 'block', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Dream Handyman', 'word': 'Dream', 'wordsz': '38vw'},
   'Dream Handyman', 'Handyman · Fontana', ('Dream home,', 'fixed up.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(323) 503-8847', 'Serving Fontana<br>Fontana, CA', 'Dream+Handyman+Fontana+CA', None, ('5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (36866655, 6790759), svc_title='The fix-it list.', call_label='Call Dream Handyman', svc_nav='Services', about_label='The crew')
lean('dream-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJBW4rL8TsmgARFMg8-ngmc14', 5, 2, ('Comes to you', 'Fontana, CA'))
mk('jbs-reglaze-repair', {'hero': 'photo', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': "J B's", 'word': "J B's", 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   "J B's Reglaze & Repair", 'Reglazing · Fontana', ('Reglaze it,', "don't replace it."), 'Reglazing and repair around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 731-0784', 'Serving Fontana<br>Fontana, CA', 'J+B+s+Reglaze+Repair+1229+W+Montrose+St+Fontana+CA', None, ('2.5', 2),
   [('', [('Reglazing', 'Ask what surfaces they do.'), ('Repairs', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (6790048, 5691541), svc_title="Refinish, don't replace.", call_label="Call J B's", svc_nav='Services', about_label='The crew')
lean('jbs-reglaze-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJbzce7DpNw4ARjZ5zpVOnLa4', 2.5, 2, ('Comes to you', 'Fontana, CA'))
mk('a-a-handyman', {'hero': 'split', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'index', 'mark': 'A & A', 'word': 'A & A', 'wordsz': '38vw'},
   'A & A Handyman', 'Handyman · Fontana', ('A & A', 'handles it.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 419-0132', 'Serving Fontana<br>Fontana, CA', 'A+A+Handyman+723+S+Teakwood+Ave+Fontana+CA', None, ('1.5', 2),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (8821530, 313776), svc_title='The fix-it list.', call_label='Call A & A', svc_nav='Services', about_label='The crew')
lean('a-a-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJTylcwT5Nw4ARCUTn9LEL0SE', 1.5, 2, ('Comes to you', 'Fontana, CA'))
mk('fixtures-and-fans-handyman', {'hero': 'block', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Fixtures & Fans', 'word': 'Fixtures', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Fixtures and Fans Handyman', 'Fixtures and fans · Fontana', ('Fixtures', 'and fans.'), 'Fixtures, fans and handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(760) 713-7801', 'Serving Fontana<br>Fontana, CA', 'Fixtures+and+Fans+Handyman+Fontana+CA', None, ('5', 2),
   [('', [('Light fixtures', ''), ('Ceiling fans', ''), ('Handyman work', 'Describe the job on the call.'), ('Estimates', 'Ask for a price before work starts.')])],
   (5974343, 5974413), svc_title='Lights, fans, fixes.', call_label='Call Fixtures & Fans', svc_nav='Services', about_label='The crew')
lean('fixtures-and-fans-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJpWDnV7fVagMRdHmk_04uTW8', 5, 2, ('Comes to you', 'Fontana, CA'))
mk('angels-one-auto-body', {'hero': 'poster', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': "Angel's One", 'word': "Angel's", 'wordsz': '38vw', 'on_acc': '#1A1A17', 'serif': True},
   "Angel's One Auto Body", 'Auto body · Ceres Ave, Fontana', ("Angel's One", 'on Ceres.'), 'Auto body and collision repair at 16510 Ceres Ave, #3 in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 332-8101', '16510 Ceres Ave, #3<br>Fontana, CA', 'Angel+s+One+Auto+Body+16510+Ceres+Ave+3+Fontana+CA', None, ('5', 2),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (35149468, 37809565), svc_title='Bring the damage.')
lean('angels-one-auto-body', 'https://www.google.com/maps/place/?q=place_id:ChIJ-dDFS6NNw4ARDmNE14VoOY4', 5, 2, None)
mk('arrazola-automotive', {'hero': 'split', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '8.8vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Arrazola', 'word': 'Arrazola', 'wordsz': '38vw'},
   'Arrazola Automotive & Repair', 'Auto repair · E Arrow Hwy, Montclair', ('Arrazola,', 'Suite D on Arrow.'), 'Auto repair at 5512 E Arrow Hwy, Ste D in Montclair. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 236-3437', '5512 E Arrow Hwy, Ste D<br>Montclair, CA', 'Arrazola+Automotive+Repair+5512+E+Arrow+Hwy+Ste+D+Montclair+CA', None, ('5', 1),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8335677, 17429095), svc_title='Start with a call.')
lean('arrazola-automotive', 'https://www.google.com/maps/place/?q=place_id:ChIJOdP5i1Axw4ARoPaj8DY3Ijo', 5, 1, None)
mk('c-p-auto-repair', {'hero': 'block', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'C P Auto', 'word': 'C P', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'C P Auto Repair', 'Auto repair · Holt Blvd, Montclair', ('C P Auto', 'on Holt.'), 'Auto repair at 10658 Holt Blvd,, Unit C in Montclair. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 625-8511', '10658 Holt Blvd,, Unit C<br>Montclair, CA', 'C+P+Auto+Repair+10658+Holt+Blvd+C+Montclair+CA', None, ('5', 1),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (31040178, 8931961), svc_title='Start with a call.')
lean('c-p-auto-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJW7plSTkyw4AR7zhNyU1qx48', 5, 1, None)
mk('a-amezcua-landscaping', {'hero': 'poster', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Amezcua', 'word': 'Amezcua', 'wordsz': '38vw', 'serif': True},
   'A. Amezcua Landscaping', 'Landscaping · Fontana', ('Amezcua', 'landscaping.'), 'Landscaping around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 236-2986', 'Serving Fontana<br>Fontana, CA', 'A+Amezcua+Landscaping+Fontana+CA', None, ('5', 1),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (5231138, 33123333), svc_title='Yards, kept up.', call_label='Call Amezcua', svc_nav='Services', about_label='The crew')
lean('a-amezcua-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJzUAz-p2JXWARHqMJTknjqsI', 5, 1, ('Comes to you', 'Fontana, CA'))
mk('4evergreen-landscaping', {'hero': 'photo', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': '4Evergreen', 'word': 'Evergreen', 'wordsz': '37vw', 'rowsz': '6.6vw'},
   '4Evergreen Landscaping', 'Landscaping · Ontario', ('Green,', '4ever.'), 'Landscaping around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(626) 515-6649', 'Serving Ontario<br>Ontario, CA', '4Evergreen+Landscaping+Ontario+CA', None, ('5', 1),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (7854134, 5231050), svc_title='Yards, kept up.', call_label='Call 4Evergreen', svc_nav='Services', about_label='The crew')
lean('4evergreen-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJIxIwOr01w4ARWo5mChY88Wg', 5, 1, ('Comes to you', 'Ontario, CA'))
mk('mirabal-landscaping', {'hero': 'block', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Mirabal', 'word': 'Mirabal', 'wordsz': '38vw'},
   'Mirabal Landscaping', 'Landscaping · Chino', ('Mirabal', 'for Chino yards.'), 'Landscaping around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 614-3676', 'Serving Chino<br>Chino, CA', 'Mirabal+Landscaping+13272+Oaks+Ave+Chino+CA', None, ('5', 1),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (20579991, 9413734), svc_title='Yards, kept up.', call_label='Call Mirabal', svc_nav='Services', about_label='The crew')
lean('mirabal-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJMfMteDAzw4ARwIAhwP5g6b4', 5, 1, ('Comes to you', 'Chino, CA'))
mk('the-landscaper-guys', {'hero': 'poster', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Landscaper Guys', 'word': 'Guys', 'wordsz': '38vw', 'serif': True},
   'The Landscaper Guys', 'Landscaping · Chino', ('Call', 'the guys.'), 'Landscaping around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 247-8125', 'Serving Chino<br>Chino, CA', 'The+Landscaper+Guys+7000+Merrill+Ave+Chino+CA', None, ('5', 1),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (20579988, 13779225), svc_title='Yards, kept up.', call_label='Call Landscaper Guys', svc_nav='Services', about_label='The crew')
lean('the-landscaper-guys', 'https://www.google.com/maps/place/?q=place_id:ChIJtVW5PnHM3IARhPh4YP2Z0A0', 5, 1, ('Comes to you', 'Chino, CA'))
mk('aleman-gardening', {'hero': 'photo', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Aleman', 'word': 'Aleman', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Aleman Gardening', 'Gardening · Rancho Cucamonga', ('Aleman', 'gardening.'), 'Gardening around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 980-2411', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Aleman+Gardening+10135+Effen+St+Rancho+Cucamonga+CA', None, ('5', 1),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (5231041, 12142540), svc_title='The garden, handled.', call_label='Call Aleman', svc_nav='Services', about_label='The crew')
lean('aleman-gardening', 'https://www.google.com/maps/place/?q=place_id:ChIJpz32cHc2w4ARq5EeONRaF50', 5, 1, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('a1-advanced-sprinkler-repair', {'hero': 'split', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '7.9vw', 'stretch': '80%', 'svc': 'index', 'mark': 'A-1 Sprinkler', 'word': 'Sprinkler', 'wordsz': '37vw'},
   'A-1 Advanced Sprinkler Repair', 'Sprinkler repair · Rancho Cucamonga', ('Dry spots?', 'Fix the sprinklers.'), 'Sprinkler repair around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 980-3734', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'A+1+Advanced+Sprinkler+Repair+10384+Ironwood+St+Rancho+Cucamonga+CA', None, ('5', 1),
   [('', [('Sprinkler repair', 'Describe the dry spots or leaks.'), ('Estimates', 'Ask for a price before work starts.')])],
   (38936334, 6231846), svc_title='Water where it should go.', call_label='Call A-1 Sprinkler', svc_nav='Services', about_label='The crew')
lean('a1-advanced-sprinkler-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJPZ3MLXg2w4AR2O4DfRAy_mU', 5, 1, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('ez-handyman', {'hero': 'poster', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'EZ Handyman', 'word': 'EZ', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'EZ Handyman', 'Handyman · Chino', ('Repairs', 'made EZ.'), 'Handyman work around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 919-3036', 'Serving Chino<br>Chino, CA', 'EZ+Handyman+13035+Melon+Ave+Chino+CA', None, ('5', 1),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (7480453, 4491920), svc_title='The fix-it list.', call_label='Call EZ Handyman', svc_nav='Services', about_label='The crew')
lean('ez-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJkbE0Ig7epWARAw_C7VDNMJw', 5, 1, ('Comes to you', 'Chino, CA'))
mk('californias-handyman', {'hero': 'photo', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': "California's", 'word': "California's", 'wordsz': '28vw'},
   "California's Handyman", 'Handyman · Montclair', ("California's", 'handyman.'), 'Handyman work around Montclair. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 545-1531', 'Serving Montclair<br>Montclair, CA', 'California+s+Handyman+11250+Ramona+Ave+Montclair+CA', None, ('5', 1),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5059649, 8817851), svc_title='The fix-it list.', call_label="Call California's", svc_nav='Services', about_label='The crew')
lean('californias-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJjXUOiUMyw4ARc7q7sznOA9M', 5, 1, ('Comes to you', 'Montclair, CA'))
mk('jon-jrs-handyman-janitorial', {'hero': 'split', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'index', 'mark': "Jon Jr's", 'word': "Jon Jr's", 'wordsz': '38vw'},
   "Jon Jr's HandyMan & Janitorial Services", 'Handyman and janitorial · Chino', ('Fix it,', 'then clean it.'), 'Handyman and janitorial services around Chino. Call to describe the job, ask about hours and get a price before work starts.',
   '(702) 323-9054', 'Serving Chino<br>Chino, CA', 'Jon+Jr+s+HandyMan+Janitorial+Services+6006+Notre+Dame+Ave+Chino+CA', None, ('5', 1),
   [('', [('Handyman work', 'Describe the job on the call.'), ('Janitorial service', 'Ask about regular cleaning.'), ('Estimates', 'Ask for a price before work starts.')])],
   (3877525, 17419782), svc_title='Fix it, then clean it.', call_label="Call Jon Jr's", svc_nav='Services', about_label='The crew')
lean('jon-jrs-handyman-janitorial', 'https://www.google.com/maps/place/?q=place_id:ChIJG7XrP8_M3IARPABIaJMH_Ao', 5, 1, ('Comes to you', 'Chino, CA'))
mk('a-e-handyman-services', {'hero': 'block', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'A&E', 'word': 'A&E', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17'},
   'A&E Handyman Services', 'Handyman · Fontana', ('A&E', 'on the job.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 543-0179', 'Serving Fontana<br>Fontana, CA', 'A+E+Handyman+Services+8282+Sierra+Ave+1811+Fontana+CA', None, ('5', 1),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (6474194, 8961527), svc_title='The fix-it list.', call_label='Call A&E', svc_nav='Services', about_label='The crew')
lean('a-e-handyman-services', 'https://www.google.com/maps/place/?q=place_id:ChIJtYO3vWFMw4AR1lNn4RQL3zY', 5, 1, ('Comes to you', 'Fontana, CA'))
mk('casablanca-west', {'hero': 'photo', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Casablanca', 'word': 'Casablanca', 'wordsz': '33vw'},
   'Casablanca West', 'Handyman · Ontario', ('Casablanca', 'West.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 946-3371', 'Serving Ontario<br>Ontario, CA', 'Casablanca+West+1510+E+Caroline+St+Ontario+CA', None, ('4', 1),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5974053, 7285926), svc_title='The fix-it list.', call_label='Call Casablanca', svc_nav='Services', about_label='The crew')
lean('casablanca-west', 'https://www.google.com/maps/place/?q=place_id:ChIJR0t-mhc0w4ARjy9dFAnYKx4', 4, 1, ('Comes to you', 'Ontario, CA'))
mk('rubens-body-shop', {'hero': 'split', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'rows', 'mark': "Ruben's", 'word': "Ruben's", 'wordsz': '38vw', 'rowsz': '6.6vw'},
   "Ruben's Body Shop", 'Auto body · Boyle Ave, Fontana', ("Ruben's", 'body shop.'), 'Auto body and collision repair at 14548 Boyle Ave (rear) in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 823-6226', '14548 Boyle Ave (rear)<br>Fontana, CA', 'Ruben+s+Body+Shop+14548+Boyle+Ave+Rear+Fontana+CA', None, ('5', 1),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (14908957, 37809557), svc_title='Bring the damage.')
lean('rubens-body-shop', 'https://www.google.com/maps/place/?q=place_id:ChIJQWwtZjxLw4ARxc4FUesBBdk', 5, 1, None)
mk('sixtos-mobile-mechanic', {'hero': 'block', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Sixtos', 'word': 'Sixtos', 'wordsz': '38vw'},
   'Sixtos Auto Repair', 'Mobile mechanic · Rancho Cucamonga', ('The mechanic', 'comes to you.'), 'Mobile auto repair around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 329-5200', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Sixtos+Auto+Repair+10850+Church+St+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Mobile repair', 'Ask whether they can come to you.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (4294075, 28447796), svc_title='The shop comes to you.', call_label='Call Sixtos', svc_nav='Services', about_label='The mechanic')
lean('sixtos-mobile-mechanic', 'https://www.google.com/maps/place/?q=place_id:ChIJzUDnU203w4ARCQzMmxp38WI', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('ferris-landscaping', {'hero': 'poster', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Ferris', 'word': 'Ferris', 'wordsz': '38vw'},
   'Ferris Landscaping LLC', 'Landscaping · Rancho Cucamonga', ('Ferris', 'landscaping.'), 'Landscaping around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(833) 433-7900', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Ferris+Landscaping+LLC+3281+E+Guasti+Rd+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (18566999, 32427440), svc_title='Yards, kept up.', call_label='Call Ferris', svc_nav='Services', about_label='The crew')
lean('ferris-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJFz5Pf5knIKwRDiEEZrukR3U', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('s-d-landscaping', {'hero': 'split', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '8.8vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'S & D', 'word': 'S & D', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'S & D Landscaping', 'Landscaping · Fontana', ('S & D', 'on the landscape.'), 'Landscaping around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 714-0134', 'Serving Fontana<br>Fontana, CA', 'S+D+Landscaping+7811+Johnson+Way+Fontana+CA', None, ('', 0),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (38936348, 32427438), svc_title='Yards, kept up.', call_label='Call S & D', svc_nav='Services', about_label='The crew')
lean('s-d-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJUwwPgo1Lw4ARsXPE0xxyIAM', None, 0, ('Comes to you', 'Fontana, CA'))
mk('ruiz-gardening', {'hero': 'block', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Ruiz Gardening', 'word': 'Ruiz', 'wordsz': '38vw'},
   'Ruiz Gardening', 'Gardening · Fontana', ('Ruiz', 'in the garden.'), 'Gardening around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 559-7709', 'Serving Fontana<br>Fontana, CA', 'Ruiz+Gardening+17858+Barbee+St+Fontana+CA', None, ('', 0),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6232010, 7728054), svc_title='The garden, handled.', call_label='Call Ruiz Gardening', svc_nav='Services', about_label='The crew')
lean('ruiz-gardening', 'https://www.google.com/maps/place/?q=place_id:ChIJwdPtfVZMw4ARIgsavSK4-dw', None, 0, ('Comes to you', 'Fontana, CA'))
mk('inland-empire-landscaping', {'hero': 'poster', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Inland Empire', 'word': 'Inland', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Inland Empire Landscaping', 'Landscaping · Fontana', ('Inland Empire', 'landscaping.'), 'Landscaping around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 757-3484', 'Serving Fontana<br>Fontana, CA', 'Inland+Empire+Landscaping+Fontana+CA', None, ('', 0),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (4622067, 7728869), svc_title='Yards, kept up.', call_label='Call Inland Empire', svc_nav='Services', about_label='The crew')
lean('inland-empire-landscaping', 'https://www.google.com/maps/place/?q=place_id:ChIJ09QqqM9PHWgRt4NEuIAIeCI', None, 0, ('Comes to you', 'Fontana, CA'))
mk('affordable-landscaping-material', {'hero': 'photo', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Affordable', 'word': 'Affordable', 'wordsz': '33vw'},
   'Affordable Landscaping Material', 'Landscaping material · Pipeline Ave, Pomona', ('Material', 'for the yard.'), "Landscaping material at 11041 Pipeline Ave in Pomona. Call to check the hours and what's in stock.",
   '(909) 306-6981', '11041 Pipeline Ave<br>Pomona, CA', 'Affordable+Landscaping+Material+11041+Pipeline+Ave+Pomona+CA', None, ('', 0),
   [('', [('Landscaping material', "Call to ask what's in stock."), ('Delivery', 'Ask whether they deliver.')])],
   (12247008, 6728930), svc_title='Material for the yard.', call_label='Call Affordable', svc_nav='Services')
lean('affordable-landscaping-material', 'https://www.google.com/maps/place/?q=place_id:ChIJ0_WFl2oyw4AREmmVeC1BzuA', None, 0, None)
mk('fajardos-gardening', {'hero': 'block', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'index', 'mark': "Fajardo's", 'word': "Fajardo's", 'wordsz': '37vw'},
   "Fajardo's Gardening", 'Gardening · Rancho Cucamonga', ("Fajardo's", 'gardening.'), 'Gardening around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 260-9475', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Fajardo+s+Gardening+8429+Spring+Desert+Pl+Unit+d+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Gardening', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (12324564, 20727438), svc_title='The garden, handled.', call_label="Call Fajardo's", svc_nav='Services', about_label='The crew')
lean('fajardos-gardening', 'https://www.google.com/maps/place/?q=place_id:ChIJka_PB_01w4ARq3PU-fGy3ZE', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('ttm-cutting', {'hero': 'poster', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'TTM Cutting', 'word': 'TTM', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'TTM Cutting', 'Landscaping · Rancho Cucamonga', ('TTM', 'Cutting.'), 'Landscaping around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 948-1637', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'TTM+Cutting+8752+Industrial+Ln+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Landscaping', 'Describe the yard on the call.'), ('Yard upkeep', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (11397558, 173552), svc_title='Yards, kept up.', call_label='Call TTM Cutting', svc_nav='Services', about_label='The crew')
lean('ttm-cutting', 'https://www.google.com/maps/place/?q=place_id:ChIJt9jKstI1w4ARFT17faevR3A', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('urzuas-handyman', {'hero': 'photo', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': "Urzua's", 'word': "Urzua's", 'wordsz': '38vw'},
   "Urzua's Handyman", 'Handyman · Ontario', ("Urzua's", 'handyman.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 935-9404', 'Serving Ontario<br>Ontario, CA', 'Urzua+s+Handyman+1512+N+Amador+Ave+Ontario+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (4792512, 7058409), svc_title='The fix-it list.', call_label="Call Urzua's", svc_nav='Services', about_label='The crew')
lean('urzuas-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJXxobeak1w4AR50j_fInVltA', None, 0, ('Comes to you', 'Ontario, CA'))
mk('handyman-lomeli', {'hero': 'split', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '8.8vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Lomeli', 'word': 'Lomeli', 'wordsz': '38vw', 'rowsz': '6.6vw', 'on_acc': '#1A1A17', 'serif': True},
   'Handyman Lomeli', 'Handyman · Ontario', ('Handyman', 'Lomeli.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 551-9291', 'Serving Ontario<br>Ontario, CA', 'Handyman+Lomeli+3187+E+Olympic+Dr+Ontario+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (8811530, 8487757), svc_title='The fix-it list.', call_label='Call Lomeli', svc_nav='Services', about_label='The crew')
lean('handyman-lomeli', 'https://www.google.com/maps/place/?q=place_id:ChIJL-iWgMbL3IARabtvTqZggj0', None, 0, ('Comes to you', 'Ontario, CA'))
mk('novas-handyman-services', {'hero': 'poster', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.3vw', 'stretch': '78%', 'svc': 'index', 'mark': "Nova's", 'word': "Nova's", 'wordsz': '38vw'},
   "Nova's Handyman Services", 'Handyman · Ontario', ("Nova's", 'handyman services.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(951) 415-2392', 'Serving Ontario<br>Ontario, CA', 'Nova+s+Handyman+Services+1330+N+Lassen+Ave+Ontario+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (9778302, 7218101), svc_title='The fix-it list.', call_label="Call Nova's", svc_nav='Services', about_label='The crew')
lean('novas-handyman-services', 'https://www.google.com/maps/place/?q=place_id:ChIJY0pQ-hU0w4ARqTLJJTJsduA', None, 0, ('Comes to you', 'Ontario, CA'))
mk('zhangs-remodeling-home-service', {'hero': 'photo', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': "Zhang's", 'word': "Zhang's", 'wordsz': '38vw'},
   "Zhang's Remodeling & Home Service", 'Remodeling · Ontario', ('Remodeling', 'and home service.'), 'Remodeling and home improvement around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(626) 927-7715', 'Serving Ontario<br>Ontario, CA', 'Zhang+s+Remodeling+Home+Service+1539+N+Marin+Ave+Ontario+CA', None, ('', 0),
   [('', [('Remodeling', 'Describe the project on the call.'), ('Repairs', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (8832024, 7480246), svc_title='Bigger projects too.', call_label="Call Zhang's", svc_nav='Services', about_label='The crew')
lean('zhangs-remodeling-home-service', 'https://www.google.com/maps/place/?q=place_id:ChIJ_RQTeY01w4AR8kD-JsQ1RLE', None, 0, ('Comes to you', 'Ontario, CA'))
mk('mendes-handyman-services', {'hero': 'split', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '8.8vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Mendes', 'word': 'Mendes', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'Mendes Handyman Services', 'Handyman · Ontario', ('Mendes', 'mends it.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 930-1213', 'Serving Ontario<br>Ontario, CA', 'Mendes+Handyman+Services+922+E+Deerfield+St+Ontario+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (8821015, 5768187), svc_title='The fix-it list.', call_label='Call Mendes', svc_nav='Services', about_label='The crew')
lean('mendes-handyman-services', 'https://www.google.com/maps/place/?q=place_id:ChIJF2lm9aU0w4ARpck3KvEqt9k', None, 0, ('Comes to you', 'Ontario, CA'))
mk('lemus-electric-handyman', {'hero': 'block', 'ink': '#201A16', 'bone': '#F6F1E9', 'acc': '#8C3B1F', 'star': '#E9B13B', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'LeMus', 'word': 'LeMus', 'wordsz': '38vw'},
   'LeMus Electric & Handyman', 'Electric and handyman · Ontario', ('Electric', 'and handyman.'), 'Electrical work and handyman service around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 395-6933', 'Serving Ontario<br>Ontario, CA', 'LeMus+Electric+Handyman+920+N+San+Antonio+Ave+Ontario+CA', None, ('', 0),
   [('', [('Electrical work', 'Describe the job on the call.'), ('Handyman work', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (6474200, 16734519), svc_title='Wiring to repairs.', call_label='Call LeMus', svc_nav='Services', about_label='The crew')
lean('lemus-electric-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJRXp8xe4zw4AR9UIQPfhr24A', None, 0, ('Comes to you', 'Ontario, CA'))
mk('a2z-home-repair', {'hero': 'photo', 'ink': '#111827', 'bone': '#F3F4F6', 'acc': '#B91C1C', 'star': '#F59E0B', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'A 2 Z', 'word': 'A 2 Z', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'A 2 Z Home Repair-Maintenance', 'Home repair · Rancho Cucamonga', ('Home repair', 'from A to Z.'), 'Home repair and maintenance around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 438-3770', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'A+2+Z+Home+Repair+Maintenance+12584+Atwood+Ct+Apt+121+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Home repairs', 'Describe the job on the call.'), ('Maintenance', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (5493662, 36153946), svc_title='Repairs and upkeep.', call_label='Call A 2 Z', svc_nav='Services', about_label='The crew')
lean('a2z-home-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJ8e-AE_RJw4ARA2Z_wfZHEC4', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('kms-homeworks', {'hero': 'split', 'ink': '#0F1F2E', 'bone': '#EEF3F6', 'acc': '#1D5F8C', 'star': '#F4B740', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'index', 'mark': 'KMS Homeworks', 'word': 'KMS', 'wordsz': '38vw', 'serif': True},
   'KMS Homeworks', 'Handyman · Ontario', ('Home work,', 'by KMS.'), 'Handyman work around Ontario. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 208-8464', 'Serving Ontario<br>Ontario, CA', 'KMS+Homeworks+2337+S+Greenwood+Pl+Ontario+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (6474341, 7218579), svc_title='The fix-it list.', call_label='Call KMS Homeworks', svc_nav='Services', about_label='The crew')
lean('kms-homeworks', 'https://www.google.com/maps/place/?q=place_id:ChIJgw4c9KI0w4AREzoxzCgZ8qc', None, 0, ('Comes to you', 'Ontario, CA'))
mk('fenceman-handyman', {'hero': 'block', 'ink': '#1E1A22', 'bone': '#F4F1F5', 'acc': '#7A2E5A', 'star': '#E8B34A', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Fenceman', 'word': 'Fenceman', 'wordsz': '38vw'},
   'Fenceman Handyman', 'Fences and handyman · Fontana', ('Fences', 'and fix-its.'), 'Fences and handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 201-2468', 'Serving Fontana<br>Fontana, CA', 'Fenceman+Handyman+Fontana+CA', None, ('', 0),
   [('', [('Fences', 'Describe the fence on the call.'), ('Handyman work', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (14613134, 5691610), svc_title='Fences and fix-its.', call_label='Call Fenceman', svc_nav='Services', about_label='The crew')
lean('fenceman-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJq6qqqnpLw4AROTArKSzUyOE', None, 0, ('Comes to you', 'Fontana, CA'))
mk('home-repair-services-rc', {'hero': 'poster', 'ink': '#0C2333', 'bone': '#EDF4F7', 'acc': '#0E6F8F', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Home Repair', 'word': 'Repair', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Home Repair Services', 'Home repair · Rancho Cucamonga', ('Home repair', 'in Rancho.'), 'Home repair and maintenance around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 908-3042', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Home+Repair+Services+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Home repairs', 'Describe the job on the call.'), ('Maintenance', 'Ask about regular visits.'), ('Estimates', 'Ask for a price before work starts.')])],
   (6474483, 5691693), svc_title='Repairs and upkeep.', call_label='Call Home Repair', svc_nav='Services', about_label='The crew')
lean('home-repair-services-rc', 'https://www.google.com/maps/place/?q=place_id:ChIJh0LHNZU1w4ARDbdSlmsHsWI', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('meta-remodeling', {'hero': 'split', 'ink': '#13161F', 'bone': '#F1F2F6', 'acc': '#3B3F9E', 'star': '#F2B632', 'h1': '8.8vw', 'stretch': '78%', 'svc': 'index', 'mark': 'Meta Remodeling', 'word': 'Meta', 'wordsz': '38vw', 'serif': True},
   'Meta Remodeling & Home Improvement', 'Remodeling · Montclair', ('Remodel', 'with Meta.'), 'Remodeling and home improvement around Montclair. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 961-7511', 'Serving Montclair<br>Montclair, CA', 'Meta+Remodeling+Home+Improvement+10169+Columbine+Ave+Montclair+CA', None, ('', 0),
   [('', [('Remodeling', 'Describe the project on the call.'), ('Repairs', ''), ('Estimates', 'Ask for a price before work starts.')])],
   (5798972, 7217987), svc_title='Bigger projects too.', call_label='Call Meta Remodeling', svc_nav='Services', about_label='The crew')
lean('meta-remodeling', 'https://www.google.com/maps/place/?q=place_id:ChIJWa_tLo8zw4ARMq9Lq3VFdNs', None, 0, ('Comes to you', 'Montclair, CA'))
mk('paul-white-handyman', {'hero': 'block', 'ink': '#172119', 'bone': '#F1F4EE', 'acc': '#2F6B3F', 'star': '#D7B44A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Paul White', 'word': 'Paul White', 'wordsz': '33vw', 'rowsz': '6.6vw'},
   'Paul White Handyman', 'Handyman · Fontana', ('Call Paul.', 'Get it fixed.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 991-3424', 'Serving Fontana<br>Fontana, CA', 'Paul+White+Handyman+8806+Mango+Ave+Fontana+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (5691479, 6474135), svc_title='The fix-it list.', call_label='Call Paul White', svc_nav='Services', about_label='The crew')
lean('paul-white-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJffcrActNw4AROpsOioFc-Uk', None, 0, ('Comes to you', 'Fontana, CA'))
mk('meticulous-handyman', {'hero': 'poster', 'ink': '#1B1E16', 'bone': '#F2F2EA', 'acc': '#4D6B1F', 'star': '#DDB13F', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'index', 'mark': 'Meticulous', 'word': 'Meticulous', 'wordsz': '33vw'},
   'Meticulous Handyman', 'Handyman · Rancho Cucamonga', ('Meticulous', 'by name.'), 'Handyman work around Rancho Cucamonga. Call to describe the job, ask about hours and get a price before work starts.',
   '(714) 381-9844', 'Serving Rancho Cucamonga<br>Rancho Cucamonga, CA', 'Meticulous+Handyman+11857+Antler+Peak+Ct+Rancho+Cucamonga+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (8488058, 32588548), svc_title='The fix-it list.', call_label='Call Meticulous', svc_nav='Services', about_label='The crew')
lean('meticulous-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJtxMx7w5Jw4ARa-sNxw0DyK8', None, 0, ('Comes to you', 'Rancho Cucamonga, CA'))
mk('vagozz', {'hero': 'photo', 'ink': '#1A1A17', 'bone': '#F5F3EC', 'acc': '#A16207', 'star': '#1A1A17', 'h1': '10.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'VAGOZZ', 'word': 'VAGOZZ', 'wordsz': '38vw', 'on_acc': '#1A1A17', 'serif': True},
   'VAGOZZ', 'Handyman · Fontana', ('VAGOZZ', 'home repairs.'), 'Handyman work around Fontana. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 724-0626', 'Serving Fontana<br>Fontana, CA', 'VAGOZZ+16583+Windcrest+Dr+Fontana+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (6419128, 29226620), svc_title='The fix-it list.', call_label='Call VAGOZZ', svc_nav='Services', about_label='The crew')
lean('vagozz', 'https://www.google.com/maps/place/?q=place_id:ChIJxwVYVwqz3IARn1vkdypCaFo', None, 0, ('Comes to you', 'Fontana, CA'))
mk('the-patriot-handyman', {'hero': 'block', 'ink': '#16181D', 'bone': '#F3F1EC', 'acc': '#B4432B', 'star': '#F2B33D', 'h1': '10.6vw', 'stretch': '78%', 'svc': 'rows', 'mark': 'Patriot', 'word': 'Patriot', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'The Patriot Handyman', 'Handyman · Montclair', ('The Patriot', 'handyman.'), 'Handyman work around Montclair. Call to describe the job, ask about hours and get a price before work starts.',
   '(909) 263-6388', 'Serving Montclair<br>Montclair, CA', 'The+Patriot+Handyman+Montclair+CA', None, ('', 0),
   [('', [('Repairs around the house', 'Describe the job on the call.'), ('Small projects', "Ask whether it's a fit."), ('Estimates', 'Ask for a price before work starts.')])],
   (16509869, 39885416), svc_title='The fix-it list.', call_label='Call Patriot', svc_nav='Services', about_label='The crew')
lean('the-patriot-handyman', 'https://www.google.com/maps/place/?q=place_id:ChIJfcvQNMqmvmER-RkH1HukHqU', None, 0, ('Comes to you', 'Montclair, CA'))
mk('daniels-auto-body-work', {'hero': 'poster', 'ink': '#16201F', 'bone': '#EEF4F2', 'acc': '#0F766E', 'star': '#F5C04A', 'h1': '10.6vw', 'stretch': '82%', 'svc': 'index', 'mark': "Daniel's", 'word': "Daniel's", 'wordsz': '38vw'},
   "Daniel's Auto Body Work", 'Auto body · Rosemary Dr, Fontana', ('Body work', 'by Daniel.'), 'Auto body and collision repair at 14827 Rosemary Dr in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(909) 815-1258', '14827 Rosemary Dr<br>Fontana, CA', 'Daniel+s+Auto+Body+Work+14827+Rosemary+Dr+Fontana+CA', None, ('', 0),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (37809558, 37809562), svc_title='Bring the damage.')
lean('daniels-auto-body-work', 'https://www.google.com/maps/place/?q=place_id:ChIJfy_guUdLw4AR4N5jseaxCSg', None, 0, None)
mk('teck-collision-repair', {'hero': 'photo', 'ink': '#1F1B16', 'bone': '#F7F3EC', 'acc': '#9A3412', 'star': '#F2C14E', 'h1': '10.6vw', 'stretch': '86%', 'svc': 'rows', 'mark': 'Teck', 'word': 'Teck', 'wordsz': '38vw', 'rowsz': '6.6vw', 'serif': True},
   'Teck Collision Repair', 'Auto body · Hawthorne Ave, Fontana', ('After a crash,', 'call Teck.'), 'Auto body and collision repair at 14547 Hawthorne Ave in Fontana. Call to describe the problem, ask about hours and get a price before work starts.',
   '(840) 201-0277', '14547 Hawthorne Ave<br>Fontana, CA', 'Teck+Collision+Repair+14547+Hawthorne+Ave+Fontana+CA', None, ('', 0),
   [('', [('Body and collision repair', 'Describe the damage on the call.'), ('Estimates', 'Ask for a price before work starts.'), ('Insurance', 'Ask how they handle claims.')])],
   (20051458, 35149470), svc_title='Bring the damage.')
lean('teck-collision-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJF7Fgaz9Lw4ARgBB_i6EQ2uc', None, 0, None)


# ---- Build batch 22, 2026-12-14: rows re-checked on Google Maps in the built-in browser (phone, hours and status read from each listing) ----
_ALT.update({17600886: 'A mechanic changing a tire in a repair shop', 6870322: 'A mechanic in blue overalls adjusting a tire', 5463580: 'A technician repairing an air conditioner unit with tools', 32497161: 'A technician inspecting an outdoor HVAC unit', 8478222: 'A mechanic in blue coveralls working on an engine outdoors', 33262773: 'A mechanic repairing a tire in an outdoor garage', 10508828: 'A black wheel and a red brake caliper', 3642618: 'A disc brake and caliper behind a wheel', 29504462: 'A car being washed in a car wash', 6873122: 'A car being cleaned with a pressure washer', 31646382: "A car's exhaust pipes in a garage", 28641472: 'Automotive tools and equipment in a workshop', 41253544: 'Changing a tire with a socket wrench', 8815801: 'A mechanic using a lug wrench on a tire outdoors'})
mk('ontario-mills-tire-pros', {'hero': 'split', 'ink': '#15171C', 'bone': '#F4F2ED', 'acc': '#E0531F', 'star': '#E0531F', 'h1': '8.8vw', 'stretch': '82%', 'svc': 'index', 'mark': 'Tire Pros', 'word': 'Tire Pros', 'wordsz': '24vw'},
   'Ontario Mills Tire Pros', 'Tires and auto repair · Ontario Mills Dr, Ontario', ('Tires by the Mills,', 'seven days a week.'), 'Tires and auto repair at 1000 N Ontario Mills Dr in Ontario, open every day of the week.',
   '(909) 944-5757', '1000 N Ontario Mills Dr<br>Ontario, CA 91764', 'Ontario+Mills+Tire+Pros+1000+North+Ontario+Mills+Dr+Ontario+CA', ['8:00 AM – 6:00 PM'] * 5 + ['8:00 AM – 5:00 PM', '9:00 AM – 4:00 PM'], ('4.6', 96),
   [('', [('Tires', 'Call with the tire size, or the year, make and model.'), ('Auto repair', 'Describe the problem on the call.'), ('Estimates', 'Ask for a price before work starts.')])],
   (17600886, 6870322), svc_title='Tires first, then the rest.')
lean('ontario-mills-tire-pros', 'https://www.google.com/maps/search/Ontario+Mills+Tire+Pros+1000+North+Ontario+Mills+Dr+Ontario+CA', 4.6, 96, None)
mk('hvac-assistance-fontana', {'hero': 'block', 'ink': '#0E1B2C', 'bone': '#EEF3F7', 'acc': '#1D7FD8', 'star': '#F2B33D', 'h1': '9vw', 'stretch': '84%', 'svc': 'rows', 'mark': 'HVAC Assistance', 'word': 'HVAC', 'wordsz': '34vw', 'rowsz': '6.2vw'},
   'HVAC Assistance', 'Heating and air · Sierra Ave, Fontana', ('Heat or A/C out?', 'Call any hour.'), 'Heating and air conditioning help from Sierra Avenue in Fontana. Google lists the line as open 24 hours, every day.',
   '(909) 326-0391', '9757 Sierra Ave<br>Fontana, CA 92335', 'HVAC+Assistance+9757+Sierra+Ave+Fontana+CA', ['Open 24 hours'] * 7, ('4.7', 53),
   [('', [('A/C repair', 'Describe what the unit is doing.'), ('Heating', 'Ask on the call.'), ('Around the clock', 'The listing says on call 24/7.')])],
   (5463580, 32497161), svc_title='Hot house, cold house.', call_label='Call HVAC Assistance', hours_note='As listed on Google. Call to confirm.')
lean('hvac-assistance-fontana', 'https://www.google.com/maps/place/?q=place_id:ChIJ00P9IL5Mw4ARnrKT0ayPpCA', 4.7, 53, None)
mk('chino-valley-auto-repair', {'hero': 'poster', 'ink': '#1C1917', 'bone': '#F6F1E7', 'acc': '#7C2D12', 'star': '#1C1917', 'h1': '8.6vw', 'stretch': '80%', 'svc': 'index', 'mark': 'Chino Valley', 'word': 'Valley', 'wordsz': '30vw'},
   'Chino Valley Auto Repair', 'Auto repair · Las Flores Dr, Chino', ('Fair prices,', 'straight answers.'), 'Auto repair on Las Flores Drive in Chino. Google reviewers bring up pricing, honesty and quick turnaround.',
   '(909) 597-1131', '5260 Las Flores Dr<br>Chino, CA 91710', 'Chino+Valley+Auto+Repair+5260+Las+Flores+Dr+Chino+CA', None, ('4.7', 31),
   [('', [('Repairs', 'Call with the year, make and model.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (8478222, 33262773), svc_title='Start with a call.')
lean('chino-valley-auto-repair', 'https://www.google.com/maps/place/?q=place_id:ChIJhd0paN_M3IARETLmskJfgwQ', 4.7, 31, None)
mk('express-brake-montclair', {'hero': 'photo', 'ink': '#191414', 'bone': '#F5F0EE', 'acc': '#C81E1E', 'star': '#F5B70A', 'h1': '10vw', 'stretch': '84%', 'svc': 'rows', 'mark': 'Express Brake', 'word': 'Brake', 'wordsz': '34vw', 'rowsz': '6.4vw'},
   'Express Brake', 'Brakes and parts · E Arrow Hwy, Montclair', ('Brakes,', 'express.'), 'Brake and auto parts on East Arrow Highway in Montclair, open six days a week.',
   '(909) 982-8744', '5640 E Arrow Hwy<br>Montclair, CA 91763', 'Express+Brake+5640+E+Arrow+Hwy+Montclair+CA', wkh('8:00 AM – 5:00 PM', '8:00 AM – 3:00 PM'), ('4.5', 18),
   [('', [('Brakes', 'Call with the year, make and model.'), ('Auto parts', "Ask what's in stock.")])],
   (10508828, 3642618), svc_title='Stop well.')
lean('express-brake-montclair', 'https://www.google.com/maps/place/?q=place_id:ChIJ07W5ZXoxw4ARNYg5_bpb6Aw', 4.5, 18, None)
mk('sierra-car-wash-detail', {'hero': 'split', 'ink': '#0B2530', 'bone': '#EEF6F7', 'acc': '#0E9AA7', 'star': '#F2C14E', 'h1': '9.6vw', 'stretch': '84%', 'svc': 'index', 'mark': 'Sierra Car Wash', 'word': 'Wash', 'wordsz': '34vw'},
   'Sierra Car Wash & Detail Shop', 'Car wash and detailing · Sierra Ave, Fontana', ('Wash it.', 'Detail it.'), 'Car washes and detailing on Sierra Avenue in Fontana, open seven days a week.',
   '(909) 350-1800', '9146 Sierra Ave<br>Fontana, CA 92335', 'Sierra+Car+Wash+Detail+Shop+9146+Sierra+Ave+Fontana+CA', ['8:30 AM – 5:00 PM'] * 5 + ['8:00 AM – 5:00 PM', '8:00 AM – 4:00 PM'], ('3.0', 349),
   [('', [('Car wash', 'Pull in during open hours.'), ('Detailing', 'Ask what each package includes.')])],
   (29504462, 6873122), svc_title='Clean, inside and out.')
lean('sierra-car-wash-detail', 'https://www.google.com/maps/place/?q=place_id:ChIJa11UvpNMw4ARCI6o1MP_yuY', 3.0, 349, None)
mk('express-smog-repair-ontario', {'hero': 'block', 'ink': '#1E1E24', 'bone': '#F3F3EF', 'acc': '#4D7C0F', 'star': '#F2C14E', 'h1': '9.2vw', 'stretch': '82%', 'svc': 'rows', 'mark': 'Express Smog', 'word': 'Smog', 'wordsz': '38vw', 'rowsz': '6.6vw'},
   'Express Smog Repair', 'Smog checks · W California St, Ontario', ('Smog check due?', 'Downtown Ontario.'), 'A smog inspection station inside Diamond Auto Center at 105 W California St in Ontario. Call for hours before you come in.',
   '(909) 843-4446', '105 W California St<br>Ontario, CA 91762', 'Express+Smog+Repair+105+W+California+St+Ontario+CA', None, ('2.9', 22),
   [('', [('Smog checks', 'Bring the DMV notice.'), ('Repairs', 'Ask on the call.')])],
   (31646382, 28641472), svc_title='Pass the check.', find='Inside Diamond Auto Center / Propane, on the corner of California St.')
lean('express-smog-repair-ontario', 'https://www.google.com/maps/search/Express+Smog+Repair+105+W+California+St+Ontario+CA', 2.9, 22, None)
mk('ramos-mobile-auto-care', {'hero': 'poster', 'ink': '#231A12', 'bone': '#FBF5EC', 'acc': '#B45309', 'star': '#231A12', 'h1': '8.4vw', 'stretch': '80%', 'svc': 'rows', 'mark': 'Ramos', 'word': 'Ramos', 'wordsz': '40vw', 'rowsz': '6.6vw', 'about_label': 'The mechanic'},
   'Ramos Mobile Auto Care', 'Mobile mechanic · Pomona', ("Car won't start?", 'Ramos comes to you.'), 'Mobile auto care around Pomona. Call to describe the problem and get a price before work starts.',
   '(909) 329-6530', 'Comes to you<br>Pomona, CA', 'Ramos+Mobile+Auto+Care+Pomona+CA', ['Open 24 hours'] * 7, ('3.4', 11),
   [('', [('Mobile repair', 'Ask whether they can come to you.'), ('Diagnosis', 'Describe the noise, leak or warning light.'), ('Estimates', 'Ask for a price before work starts.')])],
   (41253544, 8815801), svc_title='The shop comes to you.', call_label='Call Ramos', svc_nav='Services', hours_note='As listed on Google. Call to confirm.')
lean('ramos-mobile-auto-care', 'https://www.google.com/maps/place/?q=place_id:ChIJ_3RX5BUtw4AR9W79sKE2Qbg', 3.4, 11, ('Comes to you', 'Pomona, CA'))

# about_label lives in the art dict; move any given as a keyword.
for _k, _s in SITES.items():
    if "about_label" in _s:
        _s["art"] = dict(_s["art"], about_label=_s.pop("about_label"))

# The index service layout needs a title; give December sites without one a plain one that fits the trade.
_TITLES = [("Smog", "Smog and the rest."), ("Tire", "Tires and the rest."), ("Truck", "Trucks and trailers."), ("Body", "Body and paint."),
           ("Landscap", "Yards, done right."), ("Tree", "Trees, done right."), ("Garden", "Yards, done right."), ("Handyman", "Small jobs and big ones."),
           ("electrical", "Electrical first."), ("Engines", "Engines and brakes.")]
for _k, _s in list(SITES.items())[list(SITES).index("2man-moving-services"):]:
    if not _s.get("svc_title"):
        _s["svc_title"] = next((t for w, t in _TITLES if w.lower() in _s["kicker"].lower()), "Tell us what it's doing.")
