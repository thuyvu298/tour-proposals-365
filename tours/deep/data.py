# All tour content, taken from "Deep in Indochina" (original .docx), proofread.
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Deep in",
    "title_big": "Indochina",
    "name": "Deep in Indochina",
    "duration": "19 days / 18 nights",
    "route": ["Bangkok", "Phitsanulok", "Lampang", "Chiang Mai", "Hanoi", "Ha Long Bay", "Hoi An",
              "Ho Chi Minh City", "Ben Tre", "Phnom Penh", "Siem Reap"],
    "style": "Private tour",
    "group": "1–15 travellers",
    "currency": "GBP, net per person",
    "file": "Deep-in-Indochina-19D18N",
    "theme": "Thailand · Vietnam · Cambodia",
    "hero": 2, "strip": [3, 1, 33], "map": "map_fixed.png",
    "stats": [("19", "days / 18 nights"), ("3", "countries"), ("11", "destinations"), ("4", "flights (2 international)")],
    "intro": (
        "Three kingdoms in one journey. Start among the royal temples of Bangkok and the Lanna heartland of northern "
        "Thailand, fly to Hanoi for a night on Ha Long Bay, slow down in lantern-lit Hoi An and the coconut canals of "
        "Ben Tre, then cross into Cambodia for Phnom Penh's history and the temples of Angkor."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Royal Bangkok", "Grand Palace, Emerald Buddha, Wat Pho and a long-tail boat to Wat Arun", "Day 2", 10),
    ("Lanna north", "Wat Lampang Luang, elephants, Doi Suthep and the temples of Chiang Mai", "Days 4–6", 23),
    ("Night on Ha Long Bay", "Overnight cruise among the karsts, back to Hanoi for the flight south", "Days 8–9", 28),
    ("Hoi An eco day", "Basket boats, fishing nets and farming with Tra Que herb growers", "Day 11", 37),
    ("Saigon & Mekong", "Street food by scooter, Cu Chi Tunnels and the coconut canals of Ben Tre", "Days 12–14", 46),
    ("Angkor & Phnom Penh", "Royal Palace, Tonle Sap stilt villages, Angkor Wat, Bayon and Ta Prohm", "Days 16–18", 56),
]

# Destinations in route order: name, nights, days covered. (\u00ad = soft hyphen so "Phitsanulok" can wrap in the narrow stay bar)
STAYS = [
    ("Bangkok", 2, "1–2"),
    ("Phitsa\u00adnulok", 1, "3"),
    ("Lampang", 1, "4"),
    ("Chiang Mai", 2, "5–6"),
    ("Hanoi", 1, "7"),
    ("Ha Long Bay", 1, "8"),
    ("Hoi An", 3, "9–11"),
    ("Ho Chi Minh City", 3, "12–14"),
    ("Phnom Penh", 2, "15–16"),
    ("Siem Reap", 2, "17–18"),
]

# Route & transfers. Times marked in the original are kept; other figures are INDICATIVE - verify before sending.
LEGS = [
    (1, "Bangkok Airport → Bangkok city centre", "~30 km", "~45 min – 1 h", "Private car"),
    (3, "Bangkok → Phitsanulok", "~380 km", "~6–7 h", "Private car"),
    (4, "Phitsanulok → Lampang", "~270 km", "~3–3.5 h", "Private car"),
    (5, "Lampang → Chiang Mai (with stops)", "~100 km", "~2–2.5 h", "Private car"),
    (7, "Chiang Mai (CNX) → Hanoi (HAN)", "~750 km", "~1 h 30 min", "International flight*"),
    (7, "Noi Bai Airport → Hanoi city centre", "~30 km", "50 min – 1 h", "Private car"),
    (8, "Hanoi → Ha Long jetty", "~170 km", "~2 h 30 min", "Private car, expressway"),
    (9, "Ha Long jetty → Noi Bai Airport (Hanoi)", "~170 km", "~2 h 30 min", "Private car"),
    (9, "Hanoi (HAN) → Da Nang (DAD)", "~630 km", "~1 h 20 min", "Domestic flight*"),
    (9, "Da Nang Airport → Hoi An", "~30 km", "45 min", "Private car"),
    (10, "Hoi An ⇄ My Son Sanctuary", "~40 km each way", "~1 h each way", "Private car"),
    (12, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (12, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (13, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~75 km each way", "~1 h 45 min each way", "Private car"),
    (14, "Ho Chi Minh City ⇄ Ben Tre", "~85 km each way", "~2 h each way", "Private car, then boat"),
    (15, "Ho Chi Minh City (SGN) → Phnom Penh (PNH)", "~210 km", "~50 min", "International flight*"),
    (17, "Phnom Penh → Siem Reap", "~320 km", "~5.5 h", "Private car"),
    (17, "Siem Reap ⇄ Kampong Phluk", "~22 km each way", "~45 min, then boat", "Private car & boat"),
    (19, "Siem Reap hotel → Siem Reap Airport", "~50 km", "~1 h", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic, border formalities and flight schedules. "
             "* International (Chiang Mai – Hanoi, Ho Chi Minh City – Phnom Penh) and domestic flights are not "
             "included in the land package; see the airfare supplement.")

# Days. meals codes: B, L, D, Br.  photos: (image number or file in img/, caption)
DAYS = [
    dict(n=1, stay="Bangkok", title="Bangkok Arrival", meals="", night="Hotel in Bangkok",
         text=["Upon arrival at Bangkok airport, you will be warmly welcomed by our driver and guide, then transferred to your hotel to relax (standard check-in time is 2 p.m.)."],
         photos=[(7, "Bangkok and the Chao Phraya at sunset"), (8, "Chinatown (Yaowarat Road) by night"), (9, "Tuk-tuk on a Bangkok street")]),
    dict(n=2, stay="Bangkok", title="Full-Day Highlights Tour of Bangkok", meals="B", night="Hotel in Bangkok",
         text=["After breakfast at the hotel, meet your guide and driver to experience Bangkok's highlights and history on a full-day tour through the heart of the city. The first visit is a must: the Royal Grand Palace, the nation's landmark and most celebrated royal monument, with the dazzling Wat Phra Kaew and its revered Emerald Buddha, the Golden Chedi, the Pantheon of the Chakri Kings and the Eight Coloured Towers. The former residence of the kings of Thailand, it is regarded by many as a living example of the classical Siamese court. Nearby Wat Pho is regarded as the first centre of public education and is sometimes called 'Thailand's first university'; its mural paintings, inscriptions and statues taught people about literature, warfare, archaeology, astronomy, geology and meditation, and it is considered the home of traditional Thai massage.",
               "After lunchtime, enjoy an afternoon trip along the bustling Chao Phraya River and the quiet klongs (canals) by long-tail boat or larger boat, watching life on the water. Gently passing the residential areas of Thonburi, you glimpse a more serene and traditional way of living, away from the high-rise buildings of central Bangkok. A stop is made at the Temple of Dawn (officially Wat Arun), one of the most spectacular and recognisable Thai landmarks, idyllically set amid picturesque river scenes in stunning contrast with the modern cityscape around it. The tour ends at your hotel.",
               "Please note: photography is permitted in the Royal Palace grounds and in the compound of the Emerald Buddha Temple, but not inside the buildings. Dress code: please dress respectfully, without sleeveless tops, shorts or sandals, when visiting the Grand Palace and temple complex. Sundays: the inner courts of the Grand Palace are frequently closed on Sundays, so we recommend not booking this excursion on a Sunday to avoid disappointment."],
         photos=[(10, "Grand Palace and Wat Phra Kaew"), (11, "Chedis of Wat Pho"), (12, "Climbing Wat Arun")]),
    dict(n=3, stay="Phitsa\u00adnulok", title="Bangkok – Phitsanulok", meals="B", night="Hotel in Phitsanulok",
         text=["After breakfast at the hotel, meet your driver and guide for the transfer to Phitsanulok (travel time about 6–7 hours). On arrival, visit Wat Yai and stroll along the Nan River, explore Wat Ratchaburana, then visit Chan Palace and walk through Chaloem Park before checking in at your hotel to relax."],
         photos=[(13, "Phra Phuttha Chinnarat, Wat Yai"), ("wm_nan_river.jpg", "Nan River, Phitsanulok"), (15, "Temple prang, Phitsanulok")]),
    dict(n=4, stay="Lampang", title="Phitsanulok – Lampang", meals="B", night="Hotel in Lampang",
         text=["After breakfast at the hotel, meet your driver and guide for the overland transfer from Phitsanulok to Lampang, which takes about 3–3.5 hours by car.",
               "Explore Wat Phra That Lampang Luang, take a horse-carriage ride through the old town, visit Wat Phra Kaew Don Tao and Wat Chedi Sao, stroll across the Ratsadapisek Bridge, then visit the Kad Kong Ta night market.",
               "Transfer to your hotel for check-in; the rest of the time is free at leisure."],
         photos=[(16, "Kad Kong Ta old street, Lampang"), (17, "Wang River, Lampang"), (18, "Wat Phra That Lampang Luang")]),
    dict(n=5, stay="Chiang Mai", title="Lampang – Chiang Mai", meals="B", night="Hotel in Chiang Mai",
         text=["After breakfast at the hotel, meet your driver and guide for the transfer to Chiang Mai (travel time about 2–2.5 hours). On the way, visit the Thai Elephant Conservation Center, stop at Khun Tan Tunnel and National Park, and continue to the Wiang Kum Kam archaeological site (about 1 hour).",
               "Arrive in Chiang Mai and check in at your hotel. The evening is free, or visit the Chiang Mai Night Bazaar."],
         photos=[(19, "Thai Elephant Conservation Center"), ("wm_khun_tan.jpg", "Khun Tan Tunnel"), ("wm_wiang_kum_kam.jpg", "Wat Chedi Liam, Wiang Kum Kam")]),
    dict(n=6, stay="Chiang Mai", title="Chiang Mai – Full-Day City Tour", meals="B", night="Hotel in Chiang Mai",
         text=["Pick-up from the hotel lobby and depart for Wat Chedi Luang, built at the end of the 14th century. Its great chedi long remained the tallest structure in Chiang Mai and was once the home of the Emerald Buddha, Thailand's most sacred religious image.",
               "Visit Wat Phra Singh, built in 1345. The temple holds marvellous examples of Lanna art, including a Lanna-style vihara and the finest scripture repository of its type in the north.",
               "Proceed to Wat Phra That Doi Suthep, one of northern Thailand's most sacred temples, built in 1383 at 1,050 metres above sea level. See the golden chedi, which contains holy relics of the Buddha, and enjoy the panoramic view over Chiang Mai and the Ping Valley from Doi Suthep. The temple can be approached on foot by climbing 306 steep steps flanked by mythical nagas, symbolising humanity's progress from earth to nirvana."],
         photos=[(22, "Wat Chedi Luang at dusk"), (23, "Doi Suthep's golden chedi"), ("wm_phra_singh.jpg", "Wat Phra Singh, Chiang Mai")]),
    dict(n=7, stay="Hanoi", title="Chiang Mai – Flight to Hanoi – City Tour", meals="B", night="Hotel in Hanoi",
         text=["Breakfast at the hotel, then free time until your transfer to the airport for the flight to Hanoi.",
               "Upon arrival at Hanoi's Noi Bai International Airport, you will be welcomed by our guide holding a sign with your name. After a transfer of approximately 50 minutes to 1 hour, check in at your hotel (standard check-in time 14:00).",
               "In the afternoon, start your half-day city tour with a visit to the Temple of Literature, known as the first university of Vietnam, built in 1070 under the Ly Dynasty to honour Confucius, sages and outstanding Vietnamese scholars. Then head to the city centre to visit Hoan Kiem Lake and Ngoc Son Temple, set on an islet in the lake. Hoan Kiem Lake is the heart of Hanoi, and its name, 'Lake of the Returned Sword', comes from the legend of a sacred sword lent to an ancient Vietnamese king by a holy turtle from the lake and later returned to it. Finally, enjoy a cup of coffee at a street-corner café while watching the daily life of the city."],
         photos=[(25, "Temple of Literature"), (26, "Turtle Tower, Hoan Kiem Lake"), (27, "The Huc Bridge to Ngoc Son Temple")]),
    dict(n=8, stay="Ha Long Bay", title="Hanoi – Ha Long Bay – Overnight on Board", meals="BLD", night="On the Ha Long cruise",
         text=["Following breakfast, leave Hanoi for a 2.5-hour drive to Ha Long Bay, including a 20-minute stop on the way. Arrive at the jetty in Ha Long City towards noon and complete check-in formalities. You are welcomed on board, and lunch is served while cruising towards the bay. In the afternoon, enjoy visits and/or activities (depending on each boat's itinerary) or simply relax on board. Towards the end of the day, the boat anchors for the night among the karst formations, and dinner is served on board."],
         photos=[(28, "Cruise boat beside a limestone islet"), (29, "Kayaking between karst cliffs"), (30, "Overnight cruise ship, Ha Long Bay")]),
    dict(n=9, stay="Hoi An", title="Ha Long Bay – Hanoi – Flight to Da Nang – Hoi An", meals="BL", night="Hotel in Hoi An",
         text=["Enjoy a fresh morning in the middle of the bay as the sun rises over Ha Long. Breakfast is served (brunch on some boats) while the boat cruises slowly through the magnificent rock formations back towards port. Disembark and transfer back to Hanoi (about 2 h 30 min), arriving in the late afternoon for your flight from Noi Bai to Da Nang.",
               "On arrival at Da Nang Airport, our guide meets you and transfers you to your hotel in Hoi An by air-conditioned vehicle (about 45 minutes)."],
         photos=[(31, "Morning tai chi on the sundeck"), (32, "Islets of Ha Long Bay from above"), (33, "Hoi An riverside by night")]),
    dict(n=10, stay="Hoi An", title="Full Day My Son Sanctuary & Hoi An Ancient Town", meals="B", night="Hotel in Hoi An",
         text=["In the morning, meet your guide at the hotel and drive about 40 km west of Hoi An to My Son Sanctuary, a UNESCO World Heritage Site. My Son is a cluster of abandoned and partially ruined Hindu temples in central Vietnam, built between the 4th and 14th centuries by the kings of Champa, an Indianised kingdom of the Cham people. During this period, the valley was a site of religious ceremony for the ruling dynasties of Champa, as well as a burial place for Cham royalty and national heroes.",
               "In the afternoon, discover the charm of Hoi An, a renowned World Heritage Site. Once a bustling maritime trading port of Asia between the 15th and 19th centuries, Hoi An is now a peaceful town of exceptionally well-preserved architecture, lifestyles and traditions, a fascinating fusion of Vietnamese culture with influences from China, Japan, Thailand and the Philippines.",
               "Sightseeing highlights include the town's iconic 400-year-old Covered Bridge, with a small temple attached to one side, a prominent example of Japanese architecture; the Museum of Trade Ceramics, an elegant Vietnamese-style wooden house built in 1858 displaying antique ceramics; the 200-year-old Tan Ky House, typical of an old Chinese merchant's residence; and Ong Temple, built in 1653 by Chinese settlers to worship Guan Yu, an ancient Chinese general whose character stands for loyalty, bravery and justice."],
         photos=[(34, "Cham towers, My Son Sanctuary"), (35, "Japanese Covered Bridge"), (36, "Street vendor, Hoi An Ancient Town")]),
    dict(n=11, stay="Hoi An", title="Full-Day Eco Tour: “Rice, Herb and Fish Talks”", meals="BL", night="Hotel in Hoi An",
         text=["8:00 am: We collect you from your hotel by minivan and drive to the docks on the Co Co River, where the day's adventure starts.",
               "8:20 am: Board our boat and head downstream to the first fishing spot. Here you meet and chat with local fishermen about their work, learn how to lift the big fishing net out of the water, and try casting the unique 'ro' net in a professional circle to catch fish, alongside other daily activities of local fishermen.",
               "9:00 am: Arrive at the coconut palm area and meet a local fishing family, who bring traditional round basket boats (thung chai) for us to board. Learn the technique of paddling the round boat, discover the plant life of the waterways at a relaxed pace, and have fun catching the special purple crabs.",
               "10:20 am: A family home built from bamboo and water coconut is our tea stop, offering a taste of life for traditional fisherfolk. Then return to the vehicle pick-up point.",
               "11:00 am: After a short drive through the countryside, arrive at Tra Que organic herb village and the home of your host, Mr Tuan. A welcome drink of freshly picked fruit awaits before a walk around the village to learn about its history and customs. Walk through the organic herb gardens, where hundreds of local farmers still work their fields with the traditional methods of centuries past, with no electrical machinery.",
               "Back at Mr Tuan's home, the real fun begins. Everyone is given farming tools, and you join the farmers in preparing the land for sowing or planting. Your host explains the traditional methods while you help fertilise the garden with seaweed from the local river, then water it using large tin cans strapped to your back. Time is then spent picking vegetables and herbs and learning how to wrap them to prevent damage, and many of these herbs are used by the farmers in traditional village medicines. You can also enjoy a herbal foot massage, farmer style.",
               "Spending half a day in the farmer's house gives you the chance to interact with local farmers and learn about the ingredients used in everyday cooking. Now it's time to try our hands at making the village speciality, 'Tam Huu' spring rolls, with the herbs and vegetables just picked, or Banh Xeo (Vietnamese crispy pancake), before sitting down to enjoy a lovely local meal."],
         photos=[(37, "Basket boats among the coconut palms"), (38, "Fishermen with lift nets at sunset"), (39, "Planting herbs at Tra Que village")]),
    dict(n=12, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Flight to Ho Chi Minh City – City Tour – Street Food Tour by Scooter", meals="BD", night="Hotel in Ho Chi Minh City",
         text=["Our guide picks you up at your hotel in Hoi An and transfers you to Da Nang Airport by air-conditioned vehicle (about 45 minutes) for your flight to Ho Chi Minh City.",
               "On arrival at Tan Son Nhat International Airport, you are welcomed by our guide and transferred to your hotel for check-in.",
               "Meet your guide in the hotel lobby for a half-day city tour. First, discover the popular War Remnants Museum, with its comprehensive collection of machinery, weapons, photographs and documents from the Vietnam wars, including old military equipment and larger exhibits such as an F-5A fighter and a UH-1 'Huey' helicopter. Next is the Reunification Palace, witness to the historic events of old Saigon and famous for its architecture, which saw the growth of the city in peacetime and throughout the Vietnam War until its end in 1975.",
               "Then visit Ben Thanh Market, a lively and central market in District 1, popular with visitors, where you can browse a wide selection of goods before the tour ends with a transfer back to your hotel or a drop-off at another central location if you wish.",
               "In the evening, set off on a street food tour by scooter (departure 6:00 pm, by motorbike or private car, about 3.5–4 hours). Ho Chi Minh City is a world-renowned street food destination, where small vendors line the streets offering convenient and affordable meals. Meet your English-speaking guide and ride through residential neighbourhoods to sample some of the city's best street food. This Michelin street food tour guides you to some of the city's most renowned street food spots, offering a delightful mix of traditional Vietnamese tastes and modern culinary innovations. Enjoy your meal."],
         photos=[(40, "War Remnants Museum"), (41, "Ben Thanh Market from above"), (42, "Saigon street food")]),
    dict(n=13, stay="Ho Chi Minh City", title="Full-Day Ho Chi Minh City Tour & Cu Chi Tunnels", meals="B", night="Hotel in Ho Chi Minh City",
         text=["In the morning, take a half-day tour to the Cu Chi Tunnels, 75 km northwest of downtown Ho Chi Minh City, once a major underground hideout and resistance base during the wars against the French and later the Americans. Entirely hand-dug, the tunnels formed an intricate network of interlinked, multi-level passageways stretching at times as far as the Cambodian border and totalling over 120 km. They contained meeting rooms, kitchens, wells, clinics, schools, depots, trenches and emergency exits, all designed for guerrilla warfare, and were deep and strong enough to withstand bombing and self-contained enough to outlast long sieges.",
               "In the afternoon, continue to the Reunification Palace, once the home and workplace of the President of South Vietnam, and Saigon Notre-Dame Basilica, a neo-Roman cathedral built over 130 years ago by the colonial French with materials entirely imported from Marseilles (exterior visit, subject to restoration progress). Call in at the Saigon Central Post Office, a fine colonial building designed and built in the early 20th century by the famous French architect Gustave Eiffel. Move on to Cho Lon, the city's Chinatown, where you visit the Jade Emperor Temple (Phuoc Hai), a rare Taoist structure in Vietnam built in 1909 in dedication to the Lord of Heaven."],
         photos=[(43, "Hidden entrance, Cu Chi Tunnels"), (44, "Reunification Palace"), (45, "Saigon Notre-Dame Basilica")]),
    dict(n=14, stay="Ho Chi Minh City", title="Full Day Ho Chi Minh City – Ben Tre with Lunch", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Travel by boat on the river to a traditional brickworks to see how bricks are made by hand. Turn into the Cai Son canal, winding through the coconut jungle, and visit a coconut workshop to see each stage of coconut processing by hand, from husking to peeling. Continue along a small waterway to a coconut candy workshop to watch sweets being made by hand, try some, enjoy tropical fruit and listen to local music. Continue by boat, step ashore and take a short walk to a farmer's house where sleeping mats are woven.",
               "Hop on a tuk-tuk through the coconut groves of Nhon Thanh – Thuan Dien village, deep in the countryside, then continue by rowing boat along a shady palm-lined canal to Cai Tac pier. Stop for lunch at a local riverside restaurant, then return by boat to Chet Say pier and drive back to Ho Chi Minh City."],
         photos=[(46, "Water coconut canal, Ben Tre"), (47, "Fresh green coconuts"), (48, "Coconut groves from above")]),
    dict(n=15, stay="Phnom Penh", title="Ho Chi Minh City – Flight to Phnom Penh", meals="B", night="Hotel in Phnom Penh",
         text=["After breakfast at the hotel, enjoy some free time at leisure until your transfer to Tan Son Nhat International Airport for the flight to Phnom Penh, Cambodia. Upon arrival at Phnom Penh International Airport, meet your local guide and driver and transfer to the hotel for check-in. The rest of the day is free to relax or explore the city at your own pace."],
         photos=[("wm_pp_skyline.jpg", "Phnom Penh skyline"), ("wm_pp_independence.jpg", "Independence Monument"), ("wm_wat_phnom.jpg", "Wat Phnom")]),
    dict(n=16, stay="Phnom Penh", title="Phnom Penh – Full-Day City Tour", meals="B", night="Hotel in Phnom Penh",
         text=["After breakfast, our guide and driver pick you up at your hotel for the morning city tour, including the Victory Monument and the National Museum (once called the Musée des Beaux-Arts), designed in Khmer style in 1917 by the French archaeologist and painter Georges Groslier. The museum houses a collection of Khmer art, notably sculptures, from throughout the ages. You also discover the Royal Palace, built by King Norodom in 1866 on the site of the old town, and the Silver Pagoda within its grounds, named after its floor of 5,000 silver tiles. Its treasures include a solid gold Buddha weighing 90 kilograms and a small 17th-century emerald and Baccarat crystal Buddha.",
               "In the afternoon, continue to the Tuol Sleng Genocide Museum (S-21), followed by the Killing Fields of Choeung Ek, about 15 km from the city, where you witness Cambodia's tragic recent past. We also visit the Russian Market (Psah Tuol Thom Pong), a lively market selling antiques, silver and gold jewellery, gems, silk, kramas, stone and wood carvings, T-shirts and other souvenirs. Return to the hotel at the end of the day."],
         photos=[(49, "Royal Palace, Phnom Penh"), (50, "National Museum of Cambodia"), (51, "Tuol Sleng Genocide Museum (S-21)")]),
    dict(n=17, stay="Siem Reap", title="Phnom Penh – Siem Reap – Half-Day Kampong Phluk Floating Village", meals="B", night="Hotel in Siem Reap",
         text=["After breakfast, our guide and driver pick you up in the hotel lobby for the transfer to Siem Reap, about 320 km and around 5.5 hours.",
               "On arrival, continue to Kampong Phluk (22 km from Siem Reap). This remarkable village is built on stilts 8 to 10 metres high and sits amid a mangrove forest that is home to hundreds of species of freshwater fish and birds, with traditional stilt houses rising above the water. Its inhabitants, mostly Khmer, number about 3,000, most of whom live in stilt houses and depend largely on fishing and tourism. Board a traditional wooden boat through the flooded forest of the great Tonle Sap Lake, a habitat for many bird species, to Kampong Phluk. After the tour, transfer back to your hotel."],
         photos=[(52, "Boats at Kampong Phluk"), (53, "Stilt houses on the Tonle Sap"), (54, "Village life on the water")]),
    dict(n=18, stay="Siem Reap", title="Siem Reap – Full-Day Angkor Tour", meals="B", night="Hotel in Siem Reap",
         text=["After breakfast, visit the ancient capital of Angkor Thom (12th century): the South Gate with its huge statues depicting the Churning of the Ocean of Milk; the Bayon Temple, unique for its 54 towers decorated with over 200 smiling faces of Avalokiteshvara; the Phimeanakas; the Royal Enclosure; the Elephant Terrace; and the Terrace of the Leper King. Continue to the most famous of all the temples on the plain of Angkor, Angkor Wat. The temple complex covers 81 hectares, comparable in size to the Imperial Palace in Beijing; its distinctive five towers appear on the Cambodian flag, and this 12th-century masterpiece is considered by art historians the prime example of classical Khmer art and architecture.",
               "In the afternoon, visit Ta Prohm, one of the most beautiful temples of the area, left relatively untouched since its discovery and still full of mystery. Afterwards, if time and energy permit, visit the Old Market for souvenirs for friends and family."],
         photos=[(55, "Angkor Wat reflected in the lotus pond"), (56, "Bayon Temple, Angkor Thom"), (57, "Cycling at the South Gate of Angkor Thom")]),
    dict(n=19, stay="Siem Reap", title="Siem Reap Departure", meals="B", night=None,
         text=["Breakfast at the hotel, then free time until your transfer to Siem Reap Airport for your departure flight (check-out time is 12:00 noon)."],
         photos=[]),
]

GROUPS = ["1", "2", "3–4", "5–6", "7–9", "10–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 (except 5–8 Feb 2027) & 1 Oct – 31 Dec 2027 (except 24 & 31 Dec 2027)",
         rows=[("4★ hotel", [4674, 2502, 2080, 1677, 1757, 1556, 1483], None),
               ("5★ hotel", [5630, 2946, 2524, 2122, 2202, 2001, 1928], None),
               ("5★ luxury hotel", [10777, 5596, 5174, 4772, 4851, 4649, 4577], None)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("4★ hotel", [4580, 2455, 2031, 1630, 1709, 1509, 1437], None),
               ("5★ hotel", [5376, 2844, 2422, 2019, 2099, 1899, 1825], None),
               ("5★ luxury hotel", [9941, 5191, 4767, 4367, 4446, 4245, 4173], None)]),
]
PRICE_NOTE = ("All rates are <b>net in GBP per person</b>, based on twin/double occupancy, "
              "except for peak season. The “1” column is the rate for a solo traveller.")

INCLUDED = [
    "Accommodation in a twin or double room with daily breakfast",
    "Lunch or dinner as specified in the itinerary",
    "Services of a driver and private air-conditioned vehicle during all tours and transfers",
    "Experienced English-speaking guide during all tours and transfers",
    "Boats for sightseeing as mentioned in the programme",
    "Entrance fees for all visits as mentioned in the itinerary",
    "Complimentary mineral water",
    "Local logistics fees (government tax, expressway fees, parking fees)",
]
EXCLUDED = [
    "International & domestic flight tickets",
    "Personal expenses such as laundry, telephone, drinks, etc. All other services not specified in the itinerary",
    "Meals, if not specified in the itinerary",
    "Vietnam visa approval letter on arrival: USD 5 per person",
    "Visa stamping fee at the airport (USD 25 single entry to Vietnam, paid in cash at the airport)",
    "Visa fees for Thailand and Cambodia",
    "Gratuities for guides and drivers",
    "Travel insurance (we highly recommend that you purchase adequate insurance)",
    "Surcharge for public holidays (if any)",
]
EXTRA_SECTIONS = [
    ("Supplement for airfare", [
        "Subject to change without prior notice",
        "Chiang Mai – Hanoi: USD 185–260 per person, one way",
        "Ho Chi Minh City – Phnom Penh: USD 215–260 per person, one way",
    ]),
    ("Important note", [
        "All prices are quoted in GBP per person, based on twin/double occupancy.",
        "Surcharge for bookings during peak season at hotels: TBA",
        "Surcharge for other holidays: TBA",
    ]),
]

HOTEL_CATS = [("3★", "3 Star"), ("4★", "4 Star"), ("5★", "5 Star")]

# city, nights, [(hotel, room, url) per HOTEL_CATS column]
TBC = ("Hotel to be confirmed", "", "")
HOTELS = [
    ("Bangkok", 2, [("W22 Hotel by Burasari", "Standard Room", ""),
                    ("Ambassador Hotel Bangkok", "Superior Room (Square Wing)", "www.ambassadorbkk.com"),
                    ("Amari Bangkok", "Deluxe", "")]),
    ("Phitsa\u00adnulok", 1, [("Ayara Grand Palace Hotel", "Superior Room", "ayaragrandpalacehotel.com"),
                        ("The Imperial Hotel and Convention Centre", "Deluxe Premium", "www.imperialphitsanulok.com"),
                        ("–", "", "")]),
    ("Lampang", 1, [TBC] * 3),
    ("Chiang Mai", 2, [("Chiang Mai Orchid", "Superior Room", "www.chiangmaiorchid.com"),
                       ("Mercure Chiang Mai", "Standard Room", ""),
                       ("The Empress Premier", "Premier Room", "empresshotels.com/theEmpressPremier")]),
    ("Hanoi", 1, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Ha Long Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                               ("Halora Kairos Cruise", "Junior Suite", "www.halorakairoscruise.com"),
                               ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
    ("Hoi An", 3, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 3, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
    ("Phnom Penh", 2, [("Okay Boutique Hotel", "Superior Double / Twin", "okay-boutiquehotel.com"),
                       ("Baitong Hotel & Resort", "Superior City View", "www.baitonghotel.asia"),
                       ("Palace Gate Hotel & Resort", "Royal Deluxe (King or Twin beds)", "www.palacegatepp.com")]),
    ("Siem Reap", 2, [("Bayon Modern Residence", "Premier Deluxe Room", "bayonmodernresidence.com"),
                      ("Koulen Central Hotel", "Superior Room", "www.koulencentralhotel.com"),
                      ("Sokha Angkor Resort", "Deluxe City View", "www.sokhahotels.com.kh/angkor")]),
]

PHOTO_CREDITS = [   # Day 3 Nan River; Day 5 Khun Tan, Wat Chedi Liam; Day 6 Wat Phra Singh; Day 15 skyline, Independence Monument, Wat Phnom
    "Christophe95 (CC BY-SA 4.0)", "Chit130512 (CC BY-SA 3.0)", "Supanut Arunoprayote (CC BY 4.0)",
    "Stefan Fussan (CC BY-SA 3.0)", "Mao Piseth (CC BY-SA 4.0)", "PsamatheM (CC BY-SA 4.0)", "Marcin Konsek (CC BY-SA 4.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
