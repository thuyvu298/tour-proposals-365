# All tour content, taken from "Indochina Discovery in 19 days" (original .docx), proofread.
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Indochina",
    "title_big": "Discovery",
    "name": "Indochina Discovery – Cambodia, Laos & Vietnam",
    "duration": "19 days / 18 nights",
    "route": ["Phnom Penh", "Siem Reap", "Luang Prabang", "Hanoi", "Lan Ha Bay", "Hue", "Hoi An",
              "Ho Chi Minh City", "Mekong Delta"],
    "style": "Private tour",
    "group": "3–15 travellers",
    "currency": "GBP, net per person",
    "file": "Indochina-Discovery-19D18N",
    "theme": "Cambodia, Laos & Vietnam",
    "hero": 1, "strip": [26, 37, 50], "map": "route_map.png",
    "stats": [("19", "days / 18 nights"), ("3", "countries"), ("9", "destinations"),
              ("5", "flights (2 international)")],
    "intro": (
        "Three countries in one seamless journey. Walk among the temples of Angkor, glide past Tonle Sap's floating "
        "homes, watch the dawn almsgiving in Luang Prabang, sleep on Lan Ha Bay, discover imperial Hue, My Son and "
        "Hoi An, then finish among the coconut groves of the Mekong Delta."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Temples of Angkor", "Angkor Wat, the smiling faces of the Bayon and Ta Prohm's giant tree roots", "Day 4", 18),
    ("Tonle Sap by boat", "Floating village life on Southeast Asia's great lake, plus Khmer crafts at Artisans Angkor", "Day 5", 20),
    ("Luang Prabang at dawn", "Almsgiving with saffron-robed monks, Wat Xieng Thong and sunset from Mount Phousi", "Day 7", 2),
    ("Pak Ou & Kuang Si", "Mekong boat trip to the Buddha caves and the turquoise pools of Kuang Si", "Day 8", 29),
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters and limestone karsts", "Days 11–12", 38),
    ("Central Vietnam heritage", "Imperial Hue, the Cham sanctuary of My Son and Hoi An's old town", "Days 13–15", 49),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Phnom Penh", 2, "1\u2060–\u20602"),
    ("Siem Reap", 3, "3\u2060–\u20605"),
    ("Luang Prabang", 3, "6\u2060–\u20608"),
    ("Hanoi", 2, "9\u2060–\u206010"),
    ("Lan Ha Bay", 1, "11"),
    ("Hue", 2, "12\u2060–\u206013"),
    ("Hoi An", 2, "14\u2060–\u206015"),
    ("Ho Chi Minh City", 3, "16\u2060–\u206018"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Phnom Penh Airport → city centre", "~10 km", "~30 min", "Private car"),
    (2, "Phnom Penh ⇄ Choeung Ek Killing Fields", "~15 km each way", "~40 min each way", "Private car"),
    (3, "Phnom Penh (PNH) → Siem Reap (SAI)", "~230 km", "~50 min", "Domestic flight (Cambodia)*"),
    (3, "Siem Reap Angkor Airport → Siem Reap town", "~50 km", "~1 h", "Private car"),
    (5, "Siem Reap ⇄ Chong Khneas pier (Tonle Sap)", "~10 km each way", "~30 min each way", "Private car, then boat"),
    (6, "Siem Reap (SAI) → Luang Prabang (LPQ)", "~850 km", "~1 h 40 min", "International flight*"),
    (8, "Luang Prabang → Pak Ou Cave", "~25 km", "~2 h upstream", "Wooden boat on the Mekong"),
    (8, "Pak Ou → Kuang Si Waterfall → Luang Prabang", "~30 km from town", "~45 min each way", "Private car"),
    (9, "Luang Prabang (LPQ) → Hanoi (HAN)", "~420 km", "~1 h", "International flight*"),
    (9, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (11, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (12, "Cruise pier → Noi Bai Airport (Hanoi)", "~150 km", "~2 h 30 min", "Private car"),
    (12, "Hanoi (HAN) → Hue (HUI)", "~540 km", "~1 h 10 min", "Domestic flight*"),
    (14, "Hue → Hai Van Pass → Hoi An", "~135 km", "3 h 30 min – 4 h with stops", "Private car"),
    (15, "Hoi An ⇄ My Son Sanctuary", "~40 km each way", "~1 h each way", "Private car"),
    (16, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (16, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (18, "Ho Chi Minh City ⇄ Chet Say Pier (Ben Tre)", "~85 km each way", "~2 h each way", "Private car, then boat"),
    (19, "Hotel → Tan Son Nhat Airport", "~8 km", "~30 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* International and domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image number or file name, caption)
DAYS = [
    dict(n=1, stay="Phnom Penh", title="Phnom Penh Arrival", meals="", night="Hotel in Phnom Penh",
         text=["Upon arrival at Phnom Penh International Airport, meet your local guide and transfer to the hotel for check-in. The remainder of the day is free at leisure to relax or begin exploring Cambodia's lively capital at your own pace."],
         photos=[(11, "Independence Monument"), (9, "Royal Palace, Phnom Penh"), ("wm_pp_riverside.jpg", "Riverside promenade on the Tonle Sap")]),
    dict(n=2, stay="Phnom Penh", title="Phnom Penh City Tour & Killing Fields", meals="BL", night="Hotel in Phnom Penh",
         text=["Join your guide this morning for a full-day exploration of Phnom Penh. Start at the Independence Monument, a striking landmark commemorating Cambodia's independence, before visiting the National Museum, also known as the Musée des Beaux-Arts. Designed by French archaeologist and painter Georges Groslier in traditional Khmer architectural style and opened in 1917, the museum houses an impressive collection of Khmer art, particularly sculptures, spanning different periods of the country's history.",
               "Continue to the Royal Palace, built by King Norodom in 1866 on the site of the former royal town, and the adjoining Silver Pagoda, named after its floor, which is covered with more than 5,000 silver tiles. Inside, discover remarkable treasures, including a solid gold Buddha weighing approximately 90 kilograms and a small 17th-century Buddha image made of emerald and Baccarat crystal.",
               "After lunch, delve into Cambodia's more recent and tragic history with a visit to the Tuol Sleng Genocide Museum (S-21), a former school turned prison during the Khmer Rouge regime. Continue to the Choeung Ek Killing Fields, located approximately 15 kilometres outside the city, where memorials commemorate the victims of this dark chapter in Cambodian history.",
               "On the way back, explore the Russian Market (Psah Tuol Thom Pong), a lively market filled with local handicrafts, antiques, silver and gold jewellery, gemstones, silk, traditional kramas, wood and stone carvings, as well as clothing and souvenirs. Return to the hotel at the end of the day."],
         photos=[(10, "Throne Hall, Royal Palace"), (8, "National Museum of Cambodia"), (12, "Tuol Sleng Genocide Museum (S-21)")]),
    dict(n=3, stay="Siem Reap", title="Phnom Penh – Siem Reap by Flight", meals="B", night="Hotel in Siem Reap",
         text=["After breakfast, transfer to the airport for your flight to Siem Reap, the gateway to the magnificent Angkor temple complex. Upon arrival, meet your local guide and transfer to the hotel for check-in. The rest of the day is free to relax or explore the charming town, with its lively markets, cafés and restaurants."],
         photos=[(13, "Apsara dancers"), (14, "Monks at Angkor Wat"), (15, "Banteay Srei temple, Angkor")]),
    dict(n=4, stay="Siem Reap", title="Siem Reap – Angkor Thom & Angkor Wat", meals="BL", night="Hotel in Siem Reap",
         text=["Today's journey takes you to Angkor Thom, the ancient capital of the Khmer Empire dating back to the 12th century. Enter through the impressive South Gate, lined with enormous statues depicting the Churning of the Ocean of Milk. Continue to Bayon Temple, renowned for its 54 towers adorned with more than 200 serene smiling faces. The tour also takes you to Phimeanakas, the Royal Enclosure, the Terrace of the Elephants and the Terrace of the Leper King.",
               "Continue to Angkor Wat, the most famous temple in the Angkor complex. Spanning approximately 81 hectares, this magnificent 12th-century masterpiece is celebrated for its five iconic towers, which also feature on the Cambodian national flag. Explore its impressive galleries and intricate bas-reliefs while discovering the remarkable artistry and architectural achievements of the Khmer Empire.",
               "In the afternoon, visit Ta Prohm, one of Angkor's most atmospheric temples. Largely preserved in its natural state, the temple is famous for the enormous tree roots that weave through its ancient stone structures, creating a fascinating blend of nature and architecture. If time and energy permit, finish the day with a visit to the Old Market in Siem Reap, where you can browse local goods and pick up souvenirs."],
         photos=[(16, "Angkor Wat"), (17, "Bayon Temple"), (18, "Ta Prohm")]),
    dict(n=5, stay="Siem Reap", title="Siem Reap – Tonle Sap Lake – Siem Reap", meals="B", night="Hotel in Siem Reap",
         text=["This morning, meet your private guide and driver at the hotel and head to Chong Khneas Floating Village, located approximately 10 kilometres south of Siem Reap. Board a traditional wooden boat for a cruise on Tonle Sap Lake, Cambodia's Great Lake and one of the largest freshwater lakes in Southeast Asia. As you navigate through the floating village, observe the daily lives of local residents, whose homes, schools, police stations and other facilities are built on the water. The village changes its location with the seasonal water levels, offering a fascinating glimpse into a way of life closely connected to the lake. The boat will also venture briefly towards the edge of the vast lake before returning to shore.",
               "Back on land, visit Artisans Angkor – Chantiers Écoles, a social enterprise dedicated to preserving traditional Khmer craftsmanship through training and the revival of local arts, including stone carving, wood carving, lacquerware and silk production. Return to the hotel after the visit.",
               "The afternoon is free at leisure to relax, explore Siem Reap at your own pace or enjoy the town's cafés, boutiques and lively atmosphere."],
         photos=[(19, "Floating village, Tonle Sap"), (20, "Rowing through the floating village"), (21, "Stilt houses on Tonle Sap")]),
    dict(n=6, stay="Luang Prabang", title="Siem Reap – Luang Prabang by Flight", meals="B", night="Hotel in Luang Prabang",
         text=["After breakfast, transfer to the airport for your flight to Luang Prabang. Upon arrival, meet your local representative and transfer to the hotel. The rest of the day is free to relax or explore this charming UNESCO-listed town at your own pace."],
         photos=[(22, "Nam Khan River, Luang Prabang"), (23, "Monk on a bamboo bridge"), (24, "Luang Prabang and its mountains")]),
    dict(n=7, stay="Luang Prabang", title="Luang Prabang – Almsgiving & City Tour", meals="BL", night="Hotel in Luang Prabang",
         text=["Rise early to witness the traditional Almsgiving Ceremony, as saffron-robed monks walk quietly through the streets collecting offerings from local residents. Continue to the lively Morning Market, where vendors gather to sell fresh produce, local ingredients and traditional snacks. Return to the hotel for breakfast.",
               "After breakfast, begin a full-day city tour with a visit to Wat Sene, one of the oldest temples in Luang Prabang, followed by Wat Xieng Thong, renowned for its elegant roofs and distinctive classical Lao architecture. Continue to the Traditional Arts and Ethnology Centre to learn about the diverse ethnic cultures and traditions of Laos.",
               "In the afternoon, visit Heuan Chan, a restored 19th-century aristocratic mansion offering insights into traditional Lao family life, customs and heritage. Enjoy a taste of authentic Lao coffee or tea before continuing to the Royal Palace Museum, the former residence of the royal family, which houses an interesting collection of historical artefacts.",
               "Late in the afternoon, climb Mount Phousi to explore its gilded stupa and enjoy panoramic views over the town and the Mekong River. End the day at the famous Night Market, where local artisans and ethnic communities display handmade textiles and crafts."],
         photos=[(25, "Morning almsgiving"), (26, "Wat Xieng Thong"), (27, "View from Mount Phousi")]),
    dict(n=8, stay="Luang Prabang", title="Pak Ou Cave & Kuang Si Waterfall", meals="BL", night="Hotel in Luang Prabang",
         text=["Take a traditional wooden boat upstream along the Mekong River to visit Pak Ou Cave, dramatically set into a limestone cliff overlooking the river. Inside, discover hundreds of Buddha images placed there by local people over the centuries. Along the way, stop at Ban Xanghai, a village known for its traditional rice wine distilling and weaving.",
               "Enjoy lunch on a terrace overlooking the Nam Ou River before continuing in the afternoon to Kuang Si Waterfall, located approximately 30 km south of Luang Prabang. Admire the cascading turquoise pools formed over layers of limestone and enjoy time exploring the surrounding area. A short walk around the falls is suggested. On the return journey, stop at Ban Tha Pen, a Hmong village, for a glimpse of local village life."],
         photos=[(28, "Buddha images, Pak Ou Cave"), (29, "Kuang Si Waterfall"), (30, "Pak Ou cliffs on the Mekong")]),
    dict(n=9, stay="Hanoi", title="Luang Prabang – Hanoi by Flight", meals="B", night="Hotel in Hanoi",
         text=["After breakfast, transfer to the airport for your flight to Hanoi. Upon arrival, meet your local representative and transfer to the hotel. The remainder of the day is free at leisure."],
         photos=[(31, "Tran Quoc Pagoda, West Lake"), (32, "St Joseph's Cathedral"), (33, "Hanoi's lively streets")]),
    dict(n=10, stay="Hanoi", title="Hanoi City Tour – Cyclo Experience – Water Puppet Show", meals="BL", night="Hotel in Hanoi",
         text=["Discover the highlights of Hanoi with a visit to the Ho Chi Minh Complex, including the area around the Mausoleum and the traditional stilt house, followed by the Temple of Literature, Vietnam's first national university and a fine example of traditional Vietnamese architecture.",
               "Enjoy lunch at a local restaurant before continuing to Ngoc Son Temple, set on a small island in Hoan Kiem Lake. Take a break to sample Hanoi's famous egg coffee, then enjoy a one-hour cyclo ride through the lively streets of the Old Quarter. End the day with a traditional water puppet show, a distinctive Vietnamese art form depicting scenes of rural life and local legends."],
         photos=[(34, "Ho Chi Minh Mausoleum"), (35, "Temple of Literature"), (36, "The Huc Bridge, Hoan Kiem Lake")]),
    dict(n=11, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(37, "Cruising among the karsts"), (38, "Kayaking under a limestone arch"), (39, "Kayaks ready for the bay")]),
    dict(n=12, stay="Hue", title="Lan Ha Bay – Hanoi – Hue by Flight", meals="B,Br", night="Hotel in Hue",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "After disembarkation, you transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Hue, where your guide meets you on arrival and takes you to your hotel. The evening is yours to rest or stroll along the Perfume River."],
         photos=[(41, "Sunrise over the bay"), ("wm_truongtien_night.jpg", "Truong Tien Bridge, Hue, at night"), (42, "Last morning on board")]),
    dict(n=13, stay="Hue", title="Hue City Tour", meals="BL", night="Hotel in Hue",
         text=["After breakfast, discover the imperial heritage of Hue, beginning with the Imperial Citadel, a vast complex of palaces, temples and royal residences that once served as the political and cultural centre of the Nguyen Dynasty. Explore its historic gates and courtyards while learning about the lives of Vietnam's last royal family.",
               "Continue with a scenic cruise along the Perfume River to visit Thien Mu Pagoda, one of Hue's most recognisable landmarks, beautifully situated on a hill overlooking the river. After lunch at a local restaurant, visit the Tomb of Tu Duc, an elegant royal mausoleum set amidst tranquil gardens, lakes and traditional pavilions. Conclude the day at Tu Hieu Pagoda, a peaceful Buddhist temple closely associated with the life of Zen Master Thich Nhat Hanh."],
         photos=[(43, "Ngo Mon Gate, Imperial Citadel"), (44, "Thien Mu Pagoda and the Perfume River"), (45, "Tu Duc Tomb")]),
    dict(n=14, stay="Hoi An", title="Hue – Hoi An", meals="B", night="Hotel in Hoi An",
         text=["After breakfast, depart Hue for Hoi An, travelling along one of Central Vietnam's most scenic coastal routes. Enjoy beautiful views of the countryside and coastline along the way, with a journey across the spectacular Hai Van Pass, weather and road conditions permitting.",
               "Upon arrival in Hoi An, check in at the hotel and enjoy the remainder of the day at leisure. You may wish to wander through the atmospheric Ancient Town, browse its colourful lantern shops or simply relax at a riverside café."],
         photos=[(46, "Hai Van Pass"), (47, "Lang Co Lagoon"), (48, "Hoi An from above")]),
    dict(n=15, stay="Hoi An", title="My Son – Hoi An Walking Tour", meals="BL", night="Hotel in Hoi An",
         text=["After breakfast, depart Hoi An for My Son Sanctuary, a UNESCO World Heritage Site nestled in a lush valley surrounded by forested mountains. Once the religious and political centre of the Champa Kingdom, this remarkable complex dates back to the 4th century and features an impressive collection of ancient brick temples and towers dedicated to Hindu deities. Accompanied by your guide, explore the temple ruins and learn about the history, architecture and spiritual beliefs of the Cham civilisation, as well as its enduring cultural influence in central Vietnam.",
               "After exploring the sanctuary, enjoy lunch at a local restaurant.",
               "In the afternoon, your walking tour of Hoi An's old town begins at the Japanese Covered Bridge, the town's emblem, built by Japanese merchants to link their quarter with the Chinese one. A short walk away, the Fujian Assembly Hall is dedicated to Thien Hau, the goddess who protects sailors, and Tan Ky Old House is a merchant home passed down through generations. The walk ends at Hoi An Market, where fruit, herbs, flowers and food stalls show the daily rhythm of local life."],
         photos=[(49, "My Son Sanctuary"), (50, "Japanese Covered Bridge"), (51, "Hoi An Central Market")]),
    dict(n=16, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Ho Chi Minh City by Flight", meals="B", night="Hotel in Ho Chi Minh City",
         text=["After breakfast, transfer to Da Nang International Airport for your flight to Ho Chi Minh City, Vietnam's dynamic southern metropolis. Upon arrival, meet your local guide and transfer to the hotel for check-in. The remainder of the day is free to relax or explore the city at your own pace."],
         photos=[(52, "Saigon skyline at dusk"), (54, "Ben Thanh Market"), ("saigon_post_office.jpg", "Saigon Central Post Office")]),
    dict(n=17, stay="Ho Chi Minh City", title="Ho Chi Minh City – Full-Day City Tour", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["After breakfast, you tour the heart of Ho Chi Minh City, where French colonial architecture sits alongside reminders of the war. You begin at the Independence Palace, the former presidential palace of South Vietnam, preserved much as it was on 30 April 1975, when the war ended here. Nearby is the Notre Dame Cathedral of Saigon, a red-brick cathedral with twin bell towers, built by the French in the late 19th century with materials brought from France (exterior visit, subject to restoration progress). Opposite it stands the Central Post Office, a grand colonial-era building with a vaulted hall, often credited to Gustave Eiffel and still in use today. The morning ends at the War Remnants Museum, a moving collection of photographs, documents and military equipment that records the human cost of the Vietnam War. Lunch is at a local restaurant.",
               "In the afternoon, explore Thien Hau Pagoda, dedicated to the Chinese sea goddess Mazu, before continuing to Binh Tay Market, a bustling wholesale market where you can observe local trading activities and discover the vibrant commercial life of the neighbourhood."],
         photos=[(55, "Independence Palace"), (56, "Notre Dame Cathedral, Saigon"), (57, "Incense coils, Thien Hau Pagoda")]),
    dict(n=18, stay="Ho Chi Minh City", title="Ho Chi Minh City – Mekong Delta – Ho Chi Minh City", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Depart Ho Chi Minh City for the Mekong Delta and embark on a boat journey along the river, visiting a traditional brick-making workshop to see how bricks are made by hand. Continue along Cai Son Canal through lush coconut groves and visit a coconut workshop to learn about the traditional processing methods.",
               "Stop at a local coconut candy workshop to watch the sweets being made, sample freshly made candy, enjoy tropical fruits and listen to traditional music. Continue with a short walk to a local farmer's house to discover the craft of making sleeping mats.",
               "Hop on a tuk-tuk through the coconut groves of Nhon Thanh – Thuan Dien village, followed by a rowing boat ride along a shady palm-lined canal. Enjoy lunch at a riverside restaurant before returning by boat to Chet Say Pier and transferring back to Ho Chi Minh City."],
         photos=[(58, "Brick kilns, Mekong Delta"), (59, "Making coconut candy"), (60, "Rowing along a palm-lined canal")]),
    dict(n=19, stay="Ho Chi Minh City", title="Ho Chi Minh City Departure", meals="B", night=None,
         text=["After breakfast, enjoy some free time until your scheduled transfer to the airport for your departure flight. Your memorable journey through Cambodia, Laos and Vietnam comes to an end. Safe travels!"],
         photos=[]),
]

GROUPS = ["3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [1395, 1176, 1156, 1084, 1045, 1033], 465),
               ("Premium 4★", [1663, 1444, 1422, 1351, 1312, 1299], 718),
               ("Deluxe 5★", [2326, 2108, 2095, 2015, 1978, 1966], 1392)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [1350, 1131, 1109, 1037, 1000, 986], 517),
               ("Premium 4★", [1528, 1309, 1287, 1215, 1178, 1165], 708),
               ("Deluxe 5★", [2119, 1901, 1879, 1808, 1771, 1759], 1390)]),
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
    ("Phnom Penh", 2, [("Okay Boutique Hotel", "Superior Double / Twin", "okay-boutiquehotel.com"),
                       ("Baitong Hotel & Resort", "Superior City View", "www.baitonghotel.asia"),
                       ("Palace Gate Hotel & Resort", "Royal Deluxe (King or Twin beds)", "www.palacegatepp.com")]),
    ("Siem Reap", 3, [("Bayon Modern Residence", "Premier Deluxe Room", "bayonmodernresidence.com"),
                      ("Koulen Central Hotel", "Superior Room", "www.koulencentralhotel.com"),
                      ("Sokha Angkor Resort", "Deluxe City View", "www.sokhahotels.com.kh/angkor")]),
    ("Luang Prabang", 3, [("My Dream Boutique", "Deluxe Garden", "mydreamresort.com"),
                          ("Le Bel Air Resort", "Garnier Room", "www.lebelair-resort.com"),
                          ("Pullman Hotel Luang Prabang", "Deluxe", "www.pullman-luangprabang.com")]),
    ("Hanoi", 2, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Lan Ha Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                              ("Halora Kairos Cruise", "Junior Suite", "www.halorakairoscruise.com"),
                              ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
    ("Hue", 2, [("Asia Hotel Hue", "Deluxe", "www.asiahotel.com.vn"),
                ("Thanh Lich Royal Boutique Hotel", "Premium Deluxe", "www.thanhlichhotel.com.vn"),
                ("Azerai La Residence Hotel & Spa", "Superior", "www.la-residence-hue.com")]),
    ("Hoi An", 2, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 3, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
]

PHOTO_CREDITS = [
    "Riverside promenade, Phnom Penh by Christophe95 (CC BY-SA 4.0)",
    "Truong Tien Bridge at night by Lưu Ly (public domain)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
