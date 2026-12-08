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
