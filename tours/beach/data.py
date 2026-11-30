# All tour content, taken from "Vietnam Beach Holidays in 14 days" (original .docx), proofread.
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Vietnam",
    "title_big": "Beach Holidays",
    "duration": "14 days / 13 nights",
    "route": ["Hanoi", "Lan Ha Bay", "Hoi An", "Ho Chi Minh City", "Mekong Delta", "Phu Quoc Island"],
    "style": "Private tour",
    "group": "2–15 travellers",
    "currency": "GBP, net per person",
    "file": "Vietnam-Beach-Holidays-14D13N",
    "theme": "Culture & Beach",
    "hero": 1, "strip": [2, 13, 40], "map": "img6.png",
    "stats": [("14", "days / 13 nights"), ("6", "destinations"), ("3", "domestic flights"), ("4", "full days at leisure")],
    "intro": (
        "Vietnam's classic sights balanced with real time to unwind. Explore Hanoi by cyclo, spend a night among "
        "the limestone karsts of Lan Ha Bay, cook and stroll in lantern-lit Hoi An with free days for the beach, "
        "discover Saigon and the coconut groves of the Mekong Delta, then finish with three nights on the white sands of Phu Quoc."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo number.
HIGHLIGHTS = [
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters, secluded beaches and limestone karsts", "Days 3–4", 14),
    ("Hoi An cooking & Ancient Town", "Market walk, river boat to a cooking school and a guided tour of the UNESCO-listed old town", "Day 5", 19),
    ("Beach time in Hoi An", "Two full free days for the beach, the pool or the Ancient Town at your own pace", "Days 6–7", 22),
    ("Hanoi by cyclo", "Ho Chi Minh Complex, Temple of Literature, an Old Quarter cyclo ride and a water puppet show", "Day 2", 12),
    ("Mekong Delta by boat & tuk-tuk", "Coconut candy and brick workshops, a tuk-tuk through coconut groves and a rowing boat ride", "Day 10", 36),
    ("Three nights on Phu Quoc", "White sand, turquoise water and optional snorkelling or island hopping", "Days 11–14", 39),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 2, "1–2"),
    ("Lan Ha Bay", 1, "3"),
    ("Hoi An", 4, "4–7"),
    ("Ho Chi Minh City", 3, "8–10"),
    ("Phu Quoc", 3, "11–13"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (3, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (4, "Cruise pier → Noi Bai Airport (Hanoi)", "~150 km", "~2 h 30 min", "Private car"),
    (4, "Hanoi (HAN) → Da Nang (DAD)", "~630 km", "~1 h 20 min", "Domestic flight*"),
    (4, "Da Nang Airport → Hoi An", "~30 km", "45 min", "Private car"),
    (8, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (8, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (9, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~70 km each way", "~1 h 45 min each way", "Private car"),
    (10, "Ho Chi Minh City ⇄ Chet Say Pier (Ben Tre)", "~85 km each way", "~2 h each way", "Private car, then boat"),
    (11, "Ho Chi Minh City (SGN) → Phu Quoc (PQC)", "~300 km", "~1 h", "Domestic flight*"),
    (11, "Phu Quoc Airport → beach resort", "~10–20 km", "~20–30 min", "Private car"),
    (14, "Beach resort → Phu Quoc Airport", "~10–20 km", "~20–30 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* Domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image number or file, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="", night="Hotel in Hanoi",
         text=["Welcome to Hanoi! Upon arrival at Noi Bai International Airport, meet your local driver and transfer to your hotel in the city centre. The rest of the day is free to relax after your journey or take a gentle stroll around the neighbourhood, soaking up the atmosphere of Vietnam's capital."],
         photos=[(7, "Tran Quoc Pagoda at sunset"), (8, "St Joseph's Cathedral"), (9, "Hanoi street life")]),
    dict(n=2, stay="Hanoi", title="Hanoi City Tour", meals="BL", night="Hotel in Hanoi",
         text=["Discover the charm of Hanoi on a guided city tour exploring its history, culture and iconic landmarks. Begin at the Ho Chi Minh Complex, where you will visit the peaceful grounds, Ho Chi Minh's Stilt House and the One Pillar Pagoda, learning about the life and legacy of Vietnam's beloved leader. Continue to the Temple of Literature, Vietnam's first national university and a beautiful example of traditional Vietnamese architecture.",
               "After lunch at a local restaurant, visit Ngoc Son Temple, situated on a small island in Hoan Kiem Lake and connected to the shore by the iconic red Huc Bridge. Enjoy a one-hour cyclo ride through the bustling streets of Hanoi's Old Quarter, offering a glimpse into the city's lively daily life. End the day with a traditional water puppet show, a unique Vietnamese art form featuring wooden puppets performing stories of rural life, folklore and legends."],
         photos=[(10, "One Pillar Pagoda"), (11, "Temple of Literature"), (12, "The Huc Bridge to Ngoc Son Temple")]),
    dict(n=3, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(13, "Kayaking beside the cruise"), (14, "Karst islands of Lan Ha Bay"), (15, "Sunset among the karsts")]),
    dict(n=4, stay="Hoi An", title="Lan Ha Bay – Hanoi – Da Nang by Flight – Hoi An", meals="B,Br", night="Hotel in Hoi An",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "After disembarkation, you transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Da Nang, where your guide meets you on arrival and takes you to your hotel in Hoi An. The evening is yours to rest or stroll along the Thu Bon River."],
         photos=[(16, "Hoi An riverside at dusk"), (17, "Hoi An and the Thu Bon River from above"), (18, "Lantern-lit Ancient Town")]),
    dict(n=5, stay="Hoi An", title="Hoi An Cooking Class & Walking Tour of the Ancient Town", meals="BL", night="Hotel in Hoi An",
         text=["Your morning begins around 8:15 am followed by a guided walk through Hoi An's colourful central market, where you meet local sellers and learn about the ingredients you will cook with. You then board a boat for a leisurely 25-minute cruise along the Hoi An River to the cooking school. After a stroll through its herb garden, a two-hour hands-on class begins, in which the chefs demonstrate each dish and you then prepare it yourself. You make rice paper from scratch, roll fresh shrimp rice paper rolls, cook crispy Hoi An pancakes and Quang Nam-style fresh noodles with chicken, and finish with a little food carving. Afterwards you sit down to a lunch of everything you have cooked.",
               "In the afternoon, explore Hoi An Ancient Town, a UNESCO World Heritage Site renowned for its well-preserved merchant houses, historic temples, Chinese assembly halls and charming streets. Accompanied by your guide, wander through the old town and discover the fascinating blend of Vietnamese, Chinese, Japanese and European influences that shaped this former trading port.",
               "Visit some of the town's iconic landmarks, including the Japanese Covered Bridge, traditional merchant houses and colourful assembly halls."],
         photos=[(19, "Cooking with the chefs"), (20, "Japanese Covered Bridge"), (21, "Old merchant house")]),
    dict(n=6, stay="Hoi An", title="Hoi An – Free Day at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Enjoy a full day at leisure in Hoi An. Relax at your hotel, spend time at the beach, take a refreshing swim or explore the charming Ancient Town at your own pace. With no scheduled activities, the day is yours to enjoy however you wish, whether soaking up the sunshine, discovering local cafés or simply unwinding in the laid-back atmosphere of Hoi An."],
         photos=[(22, "An Bang Beach from above"), (23, "Basket boat on the beach"), (24, "Silk lanterns")]),
    dict(n=7, stay="Hoi An", title="Hoi An – Free Day at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Enjoy another relaxing day in Hoi An at your own pace. Take the opportunity to unwind at the hotel, enjoy the nearby beaches, browse local shops or revisit your favourite spots in the Ancient Town. Alternatively, simply enjoy a leisurely day with no plans, making the most of your holiday and the peaceful atmosphere of this charming town."],
         photos=[(25, "Japanese Covered Bridge by day"), (26, "Quiet street in the Ancient Town"), (27, "Thu Bon River at sunset")]),
    dict(n=8, stay="Ho Chi Minh City", title="Hoi An – Ho Chi Minh City by Flight", meals="B", night="Hotel in Ho Chi Minh City",
         text=["Enjoy breakfast and some free time in Hoi An before transferring to Da Nang Airport for your flight to Ho Chi Minh City.",
               "Upon arrival, meet your driver and transfer to your hotel. The remainder of the day is free to relax or explore the city's vibrant atmosphere, discover its cafés and restaurants, or enjoy a leisurely evening."],
         photos=[(28, "Saigon skyline at sunset"), (29, "Ben Thanh Market"), (30, "Saigon by night")]),
    dict(n=9, stay="Ho Chi Minh City", title="Ho Chi Minh City – Cu Chi Tunnels & City Tour", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["After breakfast, depart for the Cu Chi Tunnels, an extensive underground network that played a significant role during the Vietnam War. Explore the tunnels and learn about their history, construction and the extraordinary conditions in which people lived and operated underground. Your guide will share stories and insights into this important chapter of Vietnam's history.",
               "Return to Ho Chi Minh City and enjoy lunch at a local restaurant. In the afternoon, discover the city's historical highlights, starting with the Independence Palace, formerly the Presidential Palace of South Vietnam and a landmark associated with the end of the war in 1975.",
               "Continue to the Saigon Central Post Office, an impressive example of French colonial architecture, and the nearby Notre-Dame Cathedral Basilica of Saigon, admired for its distinctive architecture and historical significance (exterior visits, subject to restoration progress).",
               "Return to your hotel in the late afternoon."],
         photos=[(31, "Cu Chi Tunnels"), (32, "Independence Palace"), (33, "Saigon Central Post Office")]),
    dict(n=10, stay="Ho Chi Minh City", title="Ho Chi Minh City – Mekong Delta – Ho Chi Minh City", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Depart Ho Chi Minh City for the Mekong Delta and embark on a boat journey along the river, visiting a traditional brick-making workshop to see how bricks are made by hand. Continue along Cai Son Canal through lush coconut groves and visit a coconut workshop to learn about the traditional processing methods.",
               "Stop at a local coconut candy workshop to watch the sweets being made, sample freshly made candy, enjoy tropical fruits and listen to traditional music. Continue with a short walk to a local farmer's house to discover the craft of making sleeping mats.",
               "Hop on a tuk-tuk through the coconut groves of Nhon Thanh – Thuan Dien village, followed by a rowing boat ride along a shady palm-lined canal. Enjoy lunch at a riverside restaurant before returning by boat to Chet Say Pier and transferring back to Ho Chi Minh City."],
         photos=[(34, "Traditional brick kilns"), (35, "Coconut candy workshop"), (36, "Rowing along a palm-lined canal")]),
    dict(n=11, stay="Phu Quoc", title="Ho Chi Minh City – Phu Quoc Island by Flight – Beach Relaxation", meals="B", night="Hotel on Phu Quoc Island",
         text=["After breakfast, transfer to the airport for your flight to Phu Quoc Island, Vietnam's tropical paradise known for its white sandy beaches, turquoise waters and lush landscapes.",
               "Upon arrival, meet your driver and transfer to your beach resort. Check in and enjoy the remainder of the day at leisure. Relax by the pool, stroll along the beach or simply unwind in the tropical surroundings."],
         photos=[(37, "Beach umbrella under the palms"), (38, "Palm-fringed beach on Phu Quoc"), (39, "White sand and turquoise water")]),
    dict(n=12, stay="Phu Quoc", title="Phu Quoc Island – Free at Leisure", meals="B", night="Hotel on Phu Quoc Island",
         text=["Enjoy a full day at leisure on Phu Quoc Island. Spend the day relaxing on the beach, swimming in the crystal-clear waters or enjoying the facilities at your resort.",
               "For those seeking a little adventure, optional activities may include snorkelling, island hopping, kayaking or exploring the island's local markets and fishing villages. Alternatively, simply enjoy the sunshine and the peaceful island atmosphere."],
         photos=[(40, "Island hopping (optional)"), (41, "Snorkelling over the reef (optional)"), (42, "Fishing boats at An Thoi port")]),
    dict(n=13, stay="Phu Quoc", title="Phu Quoc Island – Free at Leisure", meals="B", night="Hotel on Phu Quoc Island",
         text=["Enjoy another relaxing day in tropical paradise. Take your time over breakfast and spend the day at your own pace, whether lounging by the pool, enjoying a spa treatment, walking along the beach or swimming in the sea.",
               "As the day comes to an end, enjoy a beautiful sunset over the ocean and a leisurely evening at your resort or one of the island's beachfront restaurants."],
         photos=[("wm_phu_quoc_sunset.jpg", "Sunset over the sea, Phu Quoc"), (44, "Beach swing"), (45, "Relaxing by the sea")]),
    dict(n=14, stay="Phu Quoc", title="Phu Quoc Island – Departure", meals="B", night=None,
         text=["Enjoy your final breakfast on the island and some free time before checking out. At the scheduled time, transfer to Phu Quoc International Airport for your departure flight.",
               "Take home wonderful memories of Vietnam, from the cultural charm of Hanoi and the breathtaking scenery of Lan Ha Bay to the historic streets of Hoi An, vibrant Ho Chi Minh City and the relaxing tropical beaches of Phu Quoc."],
         photos=[]),
]

GROUPS = ["2", "3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [1186, 706, 594, 580, 546, 523, 520], 507),
               ("Premium 4★", [1355, 874, 762, 749, 714, 691, 689], 676),
               ("Deluxe 5★", [1950, 1470, 1357, 1344, 1310, 1287, 1284], 1271)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [1166, 684, 571, 557, 523, 499, 496], 483),
               ("Premium 4★", [1283, 800, 687, 674, 639, 616, 613], 600),
               ("Deluxe 5★", [1795, 1312, 1199, 1186, 1151, 1128, 1125], 1112)]),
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
    "International / domestic flight tickets",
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
    ("Lan Ha Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                              ("Halora Kairos Cruise", "Junior Suite", "www.halorakairoscruise.com"),
                              ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
    ("Hoi An", 4, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Wyndham Hoi An Royal Beachfront", "Premier Ocean View", "wyndhamroyalhoian.com")]),
    ("Ho Chi Minh City", 3, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
    ("Phu Quoc", 3, [("Haya Hotel", "Standard Double", "www.haya-hotels.com"),
                     ("Amarin Resort & Spa", "Deluxe Ocean View", "www.amarinresort.com.vn"),
                     ("La Veranda Resort", "Deluxe Garden", "laverandaresorts.com")]),
]

PHOTO_CREDITS = ["Phu Quoc sunset by Elmschrat (CC0)"]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
