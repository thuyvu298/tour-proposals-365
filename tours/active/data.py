# All tour content, taken from "Vietnam Active in 16 days" (original .docx), proofread.
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Vietnam",
    "title_big": "Active",
    "duration": "16 days / 15 nights",
    "route": ["Hanoi", "Pu Luong", "Ninh Binh", "Phong Nha", "Hue", "Hoi An"],
    "style": "Private tour",
    "group": "2–15 travellers",
    "currency": "GBP, net per person",
    "file": "Vietnam-Active-16D15N",
    "theme": "Adventure & Nature",
    "hero": 1, "strip": [17, 26, 44], "map": "img6.png",
    "stats": [("16", "days / 15 nights"), ("6", "destinations"), ("3", "trekking days"), ("3", "cycling excursions")],
    "intro": (
        "An active journey from Hanoi's countryside to the mountains of Pu Luong, the karsts of Ninh Binh and the caves of Phong Nha, "
        "ending in Hoi An. Trek through Thai villages, raft and cycle past rice fields, swim through underground rivers on a "
        "two-day cave expedition, then explore Hoi An by bike and kayak before two free days to unwind."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Two-day cave expedition", "Secret Cave, Hung Ton Cave, Hang Tien and the underground river of Hang Ruc with Oxalis Adventure", "Days 7–8", 25),
    ("Pu Luong hidden trails", "Full-day trek through Thai villages and rice terraces to Hieu Waterfall", "Day 4", 17),
    ("Bamboo rafting", "Drift along the calm Cham River through Pu Luong's green countryside", "Day 3", "wm_puluong_bamboo_raft.jpg"),
    ("Climb Mua Cave", "Nearly 500 steps to the summit of Ngoa Long Mountain, plus a boat trip through Trang An", "Day 6", 23),
    ("Cycling the countryside", "Rice fields of Tam Coc, Thuy Bieu Village in Hue and the island villages of the Thu Bon River", "Days 5, 10, 12", 19),
    ("Kayak to the nipa palm forest", "Paddle from Hoi An Old Town to the water coconut forest and Taboo Bamboo Studio", "Day 13", 45),
]

# Where the nights are spent, in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 2, "1–2"),
    ("Pu Luong", 2, "3–4"),
    ("Ninh Binh", 1, "5"),
    ("Overnight train", 1, "6"),
    ("Tan Hoa", 1, "7"),
    ("Phong Nha", 1, "8"),
    ("Hue", 2, "9–10"),
    ("Hoi An", 5, "11–15"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (2, "Hanoi ⇄ Bat Trang Ceramic Village", "~15 km each way", "~40 min each way", "Army jeep"),
    (3, "Hanoi → Pu Luong", "~170 km", "~4 h", "Private car"),
    (5, "Pu Luong → Ninh Binh (Tam Coc)", "~130 km", "~3 h", "Private car"),
    (6, "Ninh Binh → Dong Hoi", "~400 km", "Overnight", "Overnight train*"),
    (7, "Dong Hoi → Tan Hoa (via Phong Nha)", "~110 km", "~2 h 30 min", "Private car, then trek"),
    (8, "Tan Hoa → Phong Nha", "~70 km", "~1 h 30 min", "Trek, then private car"),
    (9, "Phong Nha → Hue", "~210 km", "~4 h", "Private car"),
    (11, "Hue → Hoi An (coastal route)", "~135 km", "~3 h 30 min with stops", "Private car"),
    (12, "Hoi An → Thu Bon River island villages", "~25 km cycling", "Full day", "Boat & bicycle"),
    (16, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic, trail conditions and train schedules. "
             "* Overnight train tickets are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image ref, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="", night="Hotel in Hanoi",
         text=["Upon arrival in Hanoi, meet the local representative and transfer to the hotel for check-in. The remainder of the day is free to relax after the journey, settle into the hotel and enjoy the first impressions of Vietnam's capital at leisure."],
         photos=[(7, "Tran Quoc Pagoda, West Lake"), (8, "Long Bien Bridge at sunset"), (9, "Hanoi street life")]),
    dict(n=2, stay="Hanoi", title="Hanoi Countryside Jeep Tour to Bat Trang", meals="BL", night="Hotel in Hanoi",
         text=["In the morning, embark on a countryside adventure by Vietnamese army jeep, leaving the bustling streets of Hanoi behind and heading towards the peaceful villages along the Red River. Cross Chuong Duong Bridge and travel along scenic backroads, passing farmland, riverside gardens and rural communities while gaining insight into local agriculture and the changing lifestyle of Hanoi's outskirts.",
               "Continue to Bat Trang Ceramic Village, a traditional pottery village with a history spanning over a thousand years. Wander through its narrow lanes, explore local workshops and galleries, and discover the craftsmanship behind Vietnam's famous ceramics. Join a hands-on pottery-making workshop with a local artisan, learning how to shape clay and create a ceramic piece of your own. Enjoy a local Vietnamese meal during the excursion before returning to Hanoi.",
               "In the afternoon, visit the Temple of Literature, Vietnam's first national university and a historic symbol of education. Continue to Hoan Kiem Lake and Ngoc Son Temple, followed by a one-hour cyclo ride through the atmospheric streets of Hanoi's Old Quarter."],
         photos=[(10, "Bat Trang ceramics"), (11, "Temple of Literature"), (12, "The Huc Bridge, Hoan Kiem Lake")]),
    dict(n=3, stay="Pu Luong", title="Hanoi – Pu Luong – Bamboo Rafting", meals="BL", night="Hotel in Pu Luong",
         text=["Leave Hanoi behind and journey southwest towards Pu Luong Nature Reserve, where mountains, lush valleys and terraced rice fields create a peaceful rural landscape. Enjoy the scenic drive through the countryside, with opportunities to admire the changing scenery along the way.",
               "Upon arrival in Pu Luong, enjoy lunch before heading to the Cham River for a bamboo rafting experience. Gently paddle or drift along the calm waters, passing verdant scenery and traditional villages while enjoying the tranquillity of the countryside. Return to the accommodation for a relaxing evening surrounded by nature."],
         photos=[(13, "Pu Luong rice terraces"), ("wm_puluong_bamboo_raft.jpg", "Bamboo rafting, Pu Luong"), (15, "Water wheels on the river")]),
    dict(n=4, stay="Pu Luong", title="Pu Luong – Hidden Trails Day Trek", meals="BL", night="Hotel in Pu Luong",
         text=["After breakfast, set out on a full-day trekking adventure to discover the quieter side of Pu Luong. Starting from Don Village, follow narrow village trails through rice terraces and scenic valleys towards Quan and Uoi villages, enjoying the beautiful mountain landscapes and rural surroundings along the way.",
               "Continue to Lan Village, where traditional Thai weaving remains part of daily life. Meet local villagers and learn about their weaving traditions and crafts passed down through generations. The trek then continues along hidden trails to a Co Lung duck farm, where visitors can discover the famous local duck breed, recognised for its Geographical Indication (GI) certification.",
               "From there, transfer to Hieu Waterfall, passing peaceful villages, streams and lush countryside. Enjoy lunch at a local restaurant beside the waterfall, followed by free time to swim, relax and take in the refreshing natural surroundings. In the afternoon, explore the upper part of Hieu Village on foot, passing small streams, traditional stilt houses and farmland before returning to Don Village."],
         photos=[(16, "Don Village"), (17, "Trekking through the rice fields"), (18, "Hieu Waterfall")]),
    dict(n=5, stay="Ninh Binh", title="Pu Luong – Ninh Binh – Cycling in Tam Coc", meals="BL", night="Hotel in Ninh Binh",
         text=["After breakfast, depart Pu Luong and travel towards Ninh Binh, passing through scenic countryside, rural villages and limestone landscapes. Upon arrival, enjoy lunch before heading out for a cycling excursion around Tam Coc.",
               "Pedal along quiet country roads surrounded by rice fields, limestone karsts and peaceful villages. Enjoy the slower pace of rural life, passing local farmers at work and taking in the beautiful scenery that makes Tam Coc one of Vietnam's most picturesque destinations. Return to the hotel and enjoy the rest of the day at leisure."],
         photos=[(19, "Cycling past the karsts"), ("wm_tam_coc_bicycle.jpg", "Rice fields of Tam Coc"), (21, "Tam Coc river")]),
    dict(n=6, stay="Ninh Binh", title="Ninh Binh – Trang An – Mua Cave – Overnight Train to Phong Nha", meals="BL", night="On the train to Dong Hoi",
         text=["Depart from the hotel in Ninh Binh for a scenic boat trip through Trang An, a spectacular landscape of forested limestone mountains rising above emerald waterways. Cruise through a network of caves, rivers and valleys, admiring the impressive stalactites and the dramatic natural scenery along the way.",
               "After the boat excursion, enjoy lunch at a local restaurant and take some time to relax before continuing to Mua Cave. Known as the “Dancing Cave”, Mua Cave is associated with performances once held for King Tran. Climb nearly 500 stone steps, following a route reminiscent of a miniature Great Wall, to reach the summit of Ngoa Long Mountain. Though challenging, the climb rewards visitors with breathtaking panoramic views over Tam Coc, Trang An, Ninh Binh City, rice fields and limestone mountains. Enjoy the spectacular scenery, especially as the afternoon light softens towards sunset.",
               "In the evening, transfer to the railway station for the overnight train journey to Dong Hoi, the gateway to Phong Nha."],
         photos=[(22, "Trang An"), (23, "Mua Cave viewpoint at sunset"), (24, "On top of Ngoa Long Mountain")]),
    dict(n=7, stay="Tan Hoa", title="Dong Hoi – Secret Cave – Hung Ton Cave – To Mo Valley – Rural Homestay", meals="BLD", night="Homestay in Tan Hoa",
         text=["Upon arrival at Dong Hoi Railway Station in the morning, meet the driver and transfer to Phong Nha. Continue to Tan Hoa, where the adventure begins at the Oxalis Adventure office with a safety briefing, signing of the release form and preparation of trekking equipment.",
               "Set off on foot across lush cornfields and green grasslands towards the Rao Nan River. After crossing the river, trek uphill to reach Secret Cave, a small but fascinating cavern featuring uniquely shaped stalactites and delicate cave pearls. Follow the designated trail through the cave to protect its fragile formations.",
               "Continue through the valley to Hung Ton Cave and descend a 15-metre ladder with safety equipment to explore the cave's interior. Discover ancient marine fossils embedded in the limestone walls, offering clues to the geological history of the Tu Lan cave system. Continue to the underground river and enjoy a swimming experience through the cave, illuminated by exploration lights, before emerging into the scenic To Mo Valley.",
               "Enjoy lunch by the stream, with time to swim and relax amid the peaceful surroundings. In the afternoon, trek back through the valley and green fields to the Oxalis office before checking in at Rural Homestay. Refresh and unwind before visiting a local family for a home-cooked dinner, sharing stories and learning about daily life in Tan Hoa. Return to the homestay for the night."],
         photos=[(25, "Swimming through the cave"), (26, "Underground river"), ("wm_tu_lan_cave.jpg", "Tu Lan cave system")]),
    dict(n=8, stay="Phong Nha", title="Tan Hoa – Hang Tien – Hang Ruc – Phong Nha", meals="BL", night="Chay Lap Farmstay, Phong Nha",
         text=["After breakfast, check out and prepare for the second day of adventure. Transfer towards the trekking area in Tuyen Hoa and begin the journey along forest trails, initially following gentle terrain before gradually navigating more challenging sections through primary forest and steep limestone slopes.",
               "As the trek continues, the impressive entrance of Hang Tien 1 gradually comes into view, rising dramatically above the forest. Climb the rocky slope to reach the cave entrance, where a spectacular cavern awaits with enormous limestone formations resembling terraced rice fields. Venture inside to admire towering stalagmites, layered stalactites, cave pearls and dramatic rock formations shaped over millions of years.",
               "Enjoy lunch near the cave entrance before continuing the exploration deeper into Hang Tien, discovering its immense chambers, swirling ceiling formations and remarkable geological features. Afterwards, trek onward to Hang Ruc, where an underground river winds through interconnected cave passages. Put on a life jacket and enjoy an adventurous swimming experience through sections of the underground river, accompanied by the guide and safety team.",
               "After completing the expedition, return to the Oxalis office to shower, rest and refresh before transferring back to Phong Nha. Check in at Chay Lap Farmstay and enjoy a relaxing evening after two days of adventure."],
         photos=[(28, "Cave formations"), (29, "Underground river passage"), (30, "Exploring the cave chambers")]),
    dict(n=9, stay="Hue", title="Phong Nha – Hue", meals="BL", night="Hotel in Hue",
         text=["Enjoy a leisurely morning in Phong Nha, taking time to relax and recharge after the cave expedition. Surrounded by lush countryside and the peaceful atmosphere of Phong Nha, the morning is free to enjoy at your own pace.",
               "In the afternoon, depart for Hue, travelling south through the central Vietnamese countryside. Upon arrival, check in at the hotel and enjoy the evening at leisure."],
         photos=[(31, "Phong Nha and the Son River"), (32, "Fishing boat on the Son River"), (33, "Truong Tien Bridge, Hue")]),
    dict(n=10, stay="Hue", title="Hue City Tour & Cycling at Thuy Bieu Village", meals="BL", night="Hotel in Hue",
         text=["Discover the imperial heritage of Hue, beginning with a visit to the Imperial Citadel, the former seat of the Nguyen Dynasty. Explore its grand gates, palaces, courtyards and historic architecture, gaining insight into the history and legacy of Vietnam's last royal dynasty.",
               "Continue with a boat trip along the Perfume River to visit Thien Mu Pagoda, one of Hue's most iconic landmarks, known for its elegant seven-storey pagoda tower and peaceful riverside setting.",
               "After lunch, head to Thuy Bieu Village for a cycling excursion through a charming countryside community known for its lush gardens, pomelo orchards and traditional houses. Continue to Tu Duc Tomb, an elegant royal complex set amid tranquil gardens and lakes, followed by a visit to Tu Hieu Pagoda, a peaceful temple with a strong connection to the city's Buddhist heritage. Return to the hotel in the late afternoon."],
         photos=[(34, "Ngo Mon Gate, Imperial Citadel"), (35, "Thien Mu Pagoda"), (36, "Tu Duc Tomb")]),
    dict(n=11, stay="Hoi An", title="Hue – Hoi An", meals="BL", night="Hotel in Hoi An",
         text=["After breakfast, depart Hue for Hoi An, travelling along one of central Vietnam's most scenic coastal routes. Enjoy the journey through beautiful landscapes, passing mountain scenery, coastal views and rural communities along the way.",
               "Arrive in Hoi An around midday and enjoy lunch before checking in at the hotel. The afternoon is free to relax, explore the charming town at your own pace or enjoy the hotel's facilities."],
         photos=[(37, "Lang Co Lagoon"), (38, "Hai Van Pass"), (39, "Hoi An riverside at dusk")]),
    dict(n=12, stay="Hoi An", title="Hoi An – Full-Day Cycling Tour", meals="BL", night="Hotel in Hoi An",
         text=["Depart in the morning for a full-day cycling adventure through the peaceful countryside surrounding Hoi An. Begin with an approximately one-hour boat journey along the Thu Bon River delta, passing riverside villages and scenic waterways before reaching a quiet island village, where the cycling adventure begins.",
               "Cycle approximately 16 km along peaceful village roads, passing lush rice fields, vegetable farms and small rural communities. Cross between islands, meet friendly local residents and discover the traditional ways of life that remain an integral part of the countryside.",
               "Take a short boat transfer to a nearby island for a home-cooked lunch with a local family, enjoying authentic Vietnamese dishes in a welcoming rural setting.",
               "In the afternoon, continue cycling for approximately 9 km, visiting a traditional wooden house and local workshops where artisans demonstrate traditional sleeping mat weaving and wooden boat making. Experience a ride across the region's last remaining wooden floating bridge, and discover other local crafts and traditions, with spontaneous stops depending on seasonal activities and daily village life.",
               "Conclude the journey with a short local ferry crossing, often timed to enjoy the sunset over the Thu Bon River, before returning to Hoi An around 5:00 pm."],
         photos=[(40, "Village lane by the river"), (41, "Wooden boat-building village"), (42, "Sleeping mat weaving")]),
    dict(n=13, stay="Hoi An", title="Hoi An Old Town to Mangrove Forest by Kayak", meals="BL", night="Hotel in Hoi An",
         text=["Meet the local team at the designated meeting point near Hoi An Old Town for a safety briefing and kayaking instructions before setting off on the adventure.",
               "Paddle through the serene waterways towards the lush nipa palm forest, where the iconic water coconut trees thrive along the riverbanks. Discover this vibrant ecosystem, which plays an important role in supporting local communities by providing fish, shellfish and nipa leaves traditionally used for roofing local homes. Enjoy the peaceful surroundings while observing the natural landscape and local life along the waterways.",
               "Near the river mouth, step ashore to visit Taboo Bamboo Studio, a creative space showcasing innovative bamboo designs in a relaxed garden setting. Explore the studio and discover how this versatile natural material is transformed into unique handcrafted creations. Enjoy lunch at a local restaurant before returning to the hotel. The afternoon is free at leisure."],
         photos=[(43, "Kayaking past the Old Town"), (44, "Paddling on the Hoai River"), (45, "Into the nipa palm forest")]),
    dict(n=14, stay="Hoi An", title="Hoi An – Free at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Enjoy a free day in Hoi An to explore at your own pace. Wander through the lantern-lit streets of the Old Town, browse local boutiques and artisan shops, discover hidden cafés or simply relax by the pool.",
               "For those interested in further exploration, Hoi An offers plenty of opportunities to enjoy its culinary scene, traditional architecture and vibrant local atmosphere."],
         photos=[(46, "Lantern-lit streets at night"), (47, "Silk lanterns"), (48, "Old Town by bicycle")]),
    dict(n=15, stay="Hoi An", title="Hoi An – Free at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Another leisurely day to enjoy Hoi An and its surroundings. Spend the day relaxing, shopping for souvenirs, visiting the beach or discovering more of the town's cultural attractions.",
               "Alternatively, enjoy a quiet day at the hotel, taking time to unwind after two weeks of travelling and outdoor adventures across Vietnam."],
         photos=[(49, "Japanese Covered Bridge"), (50, "Hoi An from above"), ("wm_cua_dai_beach.jpg", "Cua Dai Beach, Hoi An")]),
    dict(n=16, stay="Hoi An", title="Hoi An – Da Nang Departure", meals="B", night=None,
         text=["Enjoy breakfast at the hotel before transferring to Da Nang International Airport for the departure flight. Bid farewell to Vietnam, taking home memories of its spectacular landscapes, rich cultural heritage, warm hospitality and unforgettable active adventures."],
         photos=[]),
]

GROUPS = ["2", "3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [1682, 1038, 891, 866, 824, 788, 779], 223),
               ("Premium 4★", [1787, 1144, 997, 973, 930, 894, 886], 338),
               ("Deluxe 5★", [2223, 1580, 1433, 1408, 1366, 1330, 1321], 760)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [1687, 1044, 897, 873, 830, 794, 786], 222),
               ("Premium 4★", [1779, 1135, 988, 963, 921, 885, 876], 330),
               ("Deluxe 5★", [2211, 1568, 1421, 1396, 1354, 1318, 1309], 748)]),
]

INCLUDED = [
    "Accommodation in a double or twin room with daily breakfast (check-in 14:00, check-out 12:00)",
    "Lunch or dinner as specified in the itinerary (B = Breakfast, L = Lunch, D = Dinner), local food",
    "Services of a driver and private air-conditioned vehicle during all tours and transfers; vehicle type depends on group size",
    "Local English-speaking tour guide",
    "All boat trips & entrance fees as mentioned in the programme",
    "Complimentary mineral water",
]
EXCLUDED = [
    "International flight tickets",
    "Overnight train tickets Ninh Binh – Dong Hoi (Day 6)",
    "Tipping for guides and drivers",
    "Visa stamping fee at the airport (US$25 in Vietnam, paid in cash at the airport)",
    "Personal expenses such as laundry, telephone, drinks, etc. All other services not specified in the itinerary",
    "Meals, if not specified in the itinerary",
    "Surcharge for peak season, Tet Lunar New Year holidays, and compulsory dinners at some hotels & resorts on Christmas and New Year's Eve",
    "Travel insurance (we highly recommend that you purchase adequate insurance)",
]

HOTEL_CATS = [("3★", "First Class 3★"), ("4★", "Premium 4★"), ("5★", "Deluxe 5★")]

# city, nights, [(hotel, room, url) per HOTEL_CATS column]
HOTELS = [
    ("Hanoi", 2, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Pu Luong", 2, [("Pu Luong Valley Home", "Wooden Tent · managed by Puluong Retreat", "www.puluongretreat.com"),
                     ("Pu Luong Casa", "Deluxe Valley View", "www.puluongcasa.com"),
                     ("Pu Luong Retreat", "Deluxe", "www.puluongretreat.com")]),
    ("Ninh Binh", 1, [("Lalita Boutique Hotel & Spa", "Deluxe", "lalitahotel.com"),
                      ("Ninh Binh Hidden Charm", "Superior", "www.hiddencharmresort.com"),
                      ("Emeralda Resort Tam Coc", "Deluxe", "www.emeraldatamcoc.com")]),
    ("Overnight train", 1, [("Overnight train to Dong Hoi", "Ninh Binh → Dong Hoi, same for all categories · tickets not included", "")] * 3),
    ("Tan Hoa", 1, [("Rural Homestay", "Same homestay for all categories", "")] * 3),
    ("Phong Nha", 1, [("Chay Lap Farmstay", "Garden room, same for all categories", "chaylapfarmstay.com")] * 3),
    ("Hue", 2, [("Asia Hotel Hue", "Deluxe", "www.asiahotel.com.vn"),
                ("Thanh Lich Royal Boutique Hotel", "Premium Deluxe", "www.thanhlichhotel.com.vn"),
                ("Azerai La Residence Hotel & Spa", "Superior", "www.la-residence-hue.com")]),
    ("Hoi An", 5, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
]

PHOTO_CREDITS = [
    "Bamboo raft, Pu Luong by Benjamin Smith (CC BY-SA 4.0)",
    "Tam Coc by Doron (CC BY-SA 3.0)",
    "Tu Lan cave system by Bbbaongoc (CC BY-SA 4.0)",
    "Cua Dai Beach by marfis75 (CC BY-SA 2.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
