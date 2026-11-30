# All tour content, taken from "Indochina Highlights in 11 days" (original .docx).
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Indochina",
    "title_big": "Highlights",
    "duration": "11 days / 10 nights",
    "route": ["Siem Reap", "Luang Prabang", "Hanoi", "Lan Ha Bay"],
    "style": "Private tour",
    "group": "3–15 travellers",
    "currency": "GBP, net per person",
    "file": "Indochina-Highlights-11D10N",
    "theme": "Cambodia · Laos · Vietnam",
    "hero": 1, "strip": [19, 23, 31], "map": "img6.png",
    "stats": [("11", "days / 10 nights"), ("3", "countries"), ("4", "destinations"), ("2", "international flights")],
    "intro": (
        "Three countries, one seamless journey. Explore the temples of Angkor and glide past "
        "Tonle Sap's floating villages, join the dawn alms procession in Luang Prabang and admire the "
        "turquoise falls of Kuang Si, then explore Hanoi by cyclo and spend a night among the karsts of Lan Ha Bay."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Temples of Angkor", "Angkor Wat, the smiling faces of Bayon and the tree-wrapped ruins of Ta Prohm", "Day 2", 11),
    ("Tonle Sap floating village", "Wooden-boat cruise through Chong Khneas and a visit to Les Artisans d'Angkor", "Day 3", 14),
    ("Luang Prabang at dawn", "The alms-giving ceremony, gilded temples and sunset from Mount Phousi", "Day 5", 20),
    ("Mekong & Kuang Si", "Boat to the Buddha-filled Pak Ou Cave and the turquoise pools of Kuang Si", "Day 6", 2),
    ("Hanoi by cyclo", "Temple of Literature, egg coffee, an Old Quarter cyclo ride and a water puppet show", "Day 8", 30),
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters and limestone karsts", "Days 9–10", 32),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Siem Reap", 3, "1–3"),
    ("Luang Prabang", 3, "4–6"),
    ("Hanoi", 2, "7–8"),
    ("Lan Ha Bay", 1, "9"),
    ("Hanoi (return)", 1, "10"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Siem Reap Angkor Airport (SAI) → Siem Reap town", "~50 km", "~1 h", "Private car"),
    (3, "Siem Reap ⇄ Chong Khneas pier (Tonle Sap)", "~10–15 km each way", "~30 min each way", "Private car, then boat"),
    (4, "Siem Reap (SAI) → Luang Prabang (LPQ)", "~800 km", "~1 h 30 min", "International flight*"),
    (4, "Luang Prabang Airport → town", "~5 km", "~15 min", "Private car"),
    (6, "Luang Prabang → Pak Ou Cave (Mekong upstream)", "~25 km", "~1 h 30 min – 2 h", "Wooden boat"),
    (6, "Pak Ou → Kuang Si Waterfall → Luang Prabang", "~30 km from town", "~45 min each way", "Private car"),
    (7, "Luang Prabang (LPQ) → Hanoi (HAN)", "~430 km", "~1 h", "International flight*"),
    (7, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (9, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (10, "Cruise pier → Hanoi city centre", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (11, "Hanoi city centre → Noi Bai Airport", "~30 km", "45 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* International flights (Siem Reap – Luang Prabang – Hanoi) are not included in the land package "
             "and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image number or file in img/, caption)
DAYS = [
    dict(n=1, stay="Siem Reap", title="Siem Reap Arrival", meals="", night="Hotel in Siem Reap",
         text=["Upon arrival at Siem Reap International Airport, meet the local representative and transfer to the hotel. The remainder of the day is free to relax or explore the surroundings at leisure."],
         photos=[(7, "Apsara dancers, Siem Reap"), (8, "Monks at Angkor Wat"), (9, "South Gate, Angkor Thom")]),
    dict(n=2, stay="Siem Reap", title="Siem Reap – Angkor Thom & Angkor Wat", meals="BL", night="Hotel in Siem Reap",
         text=["After breakfast at the hotel, begin your exploration of Angkor Thom, the ancient capital of the Khmer Empire dating back to the 12th century. Enter through the impressive South Gate, lined with enormous statues depicting the Churning of the Ocean of Milk. Continue to Bayon Temple, renowned for its 54 towers adorned with more than 200 serene smiling faces. The tour also takes you to Phimeanakas, the Royal Enclosure, the Terrace of the Elephants and the Terrace of the Leper King.",
               "Continue to Angkor Wat, the most famous temple in the Angkor complex. Spanning approximately 81 hectares, this magnificent 12th-century masterpiece is celebrated for its five iconic towers, which also feature on the Cambodian national flag. Explore its impressive galleries and intricate bas-reliefs while discovering the remarkable artistry and architectural achievements of the Khmer Empire.",
               "In the afternoon, visit Ta Prohm, one of Angkor's most atmospheric temples. Largely preserved in its natural state, the temple is famous for the enormous tree roots that weave through its ancient stone structures, creating a fascinating blend of nature and architecture. If time and energy permit, finish the day with a visit to the Old Market in Siem Reap, where you can browse local goods and pick up souvenirs."],
         photos=[(10, "Angkor Wat reflected in its pond"), (11, "Smiling faces of Bayon"), (12, "Tree roots at Ta Prohm")]),
    dict(n=3, stay="Siem Reap", title="Siem Reap – Tonle Sap Lake", meals="B", night="Hotel in Siem Reap",
         text=["In the morning or afternoon, meet your private guide and driver at the hotel for a visit to Chong Khneas Floating Village, located approximately 10 km south of Siem Reap. Board a traditional wooden boat and cruise onto Tonle Sap Lake, Cambodia's Great Lake and one of the largest freshwater lakes in Asia.",
               "As you travel through the village, observe the daily life of local fishing communities living in floating houses. See how essential facilities, including schools and a police station, are also built on the water. The floating village shifts with the lake's changing water levels and currents, offering a fascinating insight into a way of life shaped by the seasons.",
               "After the boat excursion, visit Les Artisans d'Angkor – Chantiers Écoles, a social enterprise dedicated to preserving traditional Khmer craftsmanship and supporting local artisans. Discover traditional techniques and handcrafted works before returning to the hotel."],
         photos=[(13, "Floating houses and boats, Tonle Sap"), (14, "Life on the water"), (15, "Stilt houses on Tonle Sap")]),
    dict(n=4, stay="Luang Prabang", title="Siem Reap – Luang Prabang by Flight", meals="B", night="Hotel in Luang Prabang",
         text=["After breakfast, transfer to the airport for your flight to Luang Prabang. Upon arrival, meet your local representative and transfer to the hotel. The rest of the day is free to relax or explore this charming UNESCO-listed town at your own pace."],
         photos=[(16, "Monk on a bamboo bridge"), (17, "Luang Prabang and its mountains"), (18, "The Nam Khan River")]),
    dict(n=5, stay="Luang Prabang", title="Luang Prabang – Almsgiving & City Tour", meals="BL", night="Hotel in Luang Prabang",
         text=["Rise early to witness the traditional Almsgiving Ceremony, as saffron-robed monks walk quietly through the streets collecting offerings from local residents. Continue to the lively Morning Market, where vendors gather to sell fresh produce, local ingredients and traditional snacks. Return to the hotel for breakfast.",
               "After breakfast, begin a full-day city tour with a visit to Wat Sene, one of the oldest temples in Luang Prabang, followed by Wat Xieng Thong, renowned for its elegant roofs and distinctive classical Lao architecture. Continue to the Traditional Arts and Ethnology Centre to learn about the diverse ethnic cultures and traditions of Laos.",
               "In the afternoon, visit Heuan Chan, a restored 19th-century aristocratic mansion offering insights into traditional Lao family life, customs and heritage. Enjoy a taste of authentic Lao coffee or tea before continuing to the Royal Palace Museum, the former residence of the royal family, which houses an interesting collection of historical artefacts.",
               "Late in the afternoon, climb Mount Phousi to explore its gilded stupa and enjoy panoramic views over the town and the Mekong River. End the day at the famous Night Market, where local artisans and ethnic communities display handmade textiles and crafts."],
         photos=[(19, "Morning alms procession"), (20, "Wat Xieng Thong"), (21, "Royal Palace Museum")]),
    dict(n=6, stay="Luang Prabang", title="Pak Ou Cave & Kuang Si Waterfall", meals="BL", night="Hotel in Luang Prabang",
         text=["Take a traditional wooden boat upstream along the Mekong River to visit Pak Ou Cave, dramatically set into a limestone cliff overlooking the river. Inside, discover hundreds of Buddha images placed there by local people over the centuries. Along the way, stop at Ban Xang Hai, a village known for its traditional rice wine distilling and weaving.",
               "Enjoy lunch on a terrace overlooking the Nam Ou River before continuing in the afternoon to Kuang Si Waterfall, located approximately 30 km south of Luang Prabang. Admire the cascading turquoise pools formed over layers of limestone and enjoy time exploring the surrounding area. A short walk around the falls is suggested. On the return journey, stop at Ban Tha Pen, a Hmong village, for a glimpse of local village life."],
         photos=[(22, "Buddha images, Pak Ou Cave"), ("wm_mekong_boat_xang_hai.jpg", "On the Mekong at Ban Xang Hai"), (23, "Kuang Si Waterfall")]),
    dict(n=7, stay="Hanoi", title="Luang Prabang – Hanoi by Flight", meals="B", night="Hotel in Hanoi",
         text=["After breakfast, transfer to the airport for your flight to Hanoi. Upon arrival, meet your local representative and transfer to the hotel. The remainder of the day is free at leisure."],
         photos=[(25, "Tran Quoc Pagoda"), (26, "Train on Long Bien Bridge"), (27, "Hanoi street life")]),
    dict(n=8, stay="Hanoi", title="Hanoi City Tour – Cyclo Experience – Water Puppet Show", meals="BL", night="Hotel in Hanoi",
         text=["Discover the highlights of Hanoi with a visit to the Ho Chi Minh Complex, including the area around the Mausoleum and the traditional stilt house, followed by the Temple of Literature, Vietnam's first national university and a fine example of traditional Vietnamese architecture.",
               "Enjoy lunch at a local restaurant before continuing to Ngoc Son Temple, set on a small island in Hoan Kiem Lake. Take a break to sample Hanoi's famous egg coffee, then enjoy a one-hour cyclo ride through the lively streets of the Old Quarter. End the day with a traditional water puppet show, a distinctive Vietnamese art form depicting scenes of rural life and local legends."],
         photos=[(28, "Ho Chi Minh's Stilt House"), (29, "Khue Van Cac, Temple of Literature"), (30, "Cyclo ride, Old Quarter")]),
    dict(n=9, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(31, "Cruising among the karsts"), (32, "Kayaking on the bay"), (33, "Lan Ha Bay")]),
    dict(n=10, stay="Hanoi (return)", title="Lan Ha Bay – Hanoi", meals="B,Br", night="Hotel in Hanoi",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "After disembarkation, meet your driver for the transfer back to Hanoi (about 2 h 30 min). The rest of the day is free at leisure."],
         photos=[(34, "Morning among the karsts"), (35, "Sunrise on the bay"), ("wm_hanoi_old_quarter.jpg", "Back in Hanoi's Old Quarter")]),
    dict(n=11, stay="Hanoi (return)", title="Hanoi Departure", meals="B", night=None,
         text=["Enjoy breakfast at the hotel before checking out. At the appropriate time, transfer to Noi Bai International Airport for your departure flight."],
         photos=[]),
]

GROUPS = ["3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [795, 676, 660, 620, 605, 592], 305),
               ("Premium 4★", [960, 841, 824, 785, 769, 757], 456),
               ("Deluxe 5★", [1257, 1138, 1121, 1083, 1067, 1056], 763)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [759, 641, 624, 584, 568, 556], 270),
               ("Premium 4★", [847, 728, 711, 672, 655, 644], 346),
               ("Deluxe 5★", [1107, 990, 973, 934, 919, 907], 615)]),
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
    "Visa fees for Cambodia and Laos",
    "Personal expenses such as laundry, telephone, drinks, etc. All other services not specified in the itinerary",
    "Meals, if not specified in the itinerary",
    "Surcharge for peak season, Tet Lunar New Year holidays, and compulsory dinners at some hotels & resorts on Christmas and New Year's Eve",
    "Travel insurance (we highly recommend that you purchase adequate insurance)",
]

HOTEL_CATS = [("3★", "First Class 3★"), ("4★", "Premium 4★"), ("5★", "Deluxe 5★")]

# city, nights, [(hotel, room, url) per HOTEL_CATS column]
HOTELS = [
    ("Siem Reap", 3, [("Bayon Modern Residence", "Premier Deluxe Room", "bayonmodernresidence.com"),
                      ("Koulen Central Hotel", "Superior Room", "www.koulencentralhotel.com"),
                      ("Sokha Angkor Resort", "Deluxe City View", "www.sokhahotels.com.kh/angkor")]),
    ("Luang Prabang", 3, [("My Dream Boutique Resort", "Deluxe Garden", "mydreamresort.com"),
                          ("Le Bel Air Resort", "Garnier Room", "www.lebelair-resort.com"),
                          ("Pullman Luang Prabang", "Deluxe", "www.pullman-luangprabang.com")]),
    ("Hanoi", 3, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Lan Ha Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                              ("Halora Kairos Cruise", "Junior Suite Double/Twin", "www.halorakairoscruise.com"),
                              ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
]

PHOTO_CREDITS = [
    "Mekong boat at Ban Xang Hai by Gerd Eichmann (CC BY-SA 4.0)",
    "Hanoi Old Quarter by Alexkom000 (CC BY 4.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
