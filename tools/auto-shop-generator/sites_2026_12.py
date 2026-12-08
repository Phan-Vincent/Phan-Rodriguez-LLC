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


# about_label lives in the art dict; move any given as a keyword.
for _k, _s in SITES.items():
    if "about_label" in _s:
        _s["art"] = dict(_s["art"], about_label=_s.pop("about_label"))
