# All tour content, taken from "A Taste of Vietnam in 18 days" (original .docx).
# Edit this file to change content; layout lives in build.py.

TOUR = {
    "title_small": "A Taste of",
    "title_big": "Vietnam",
    "duration": "18 days / 17 nights",
    "route": ["Hanoi", "Ninh Binh", "Lan Ha Bay", "Hue", "Hoi An",
              "Ho Chi Minh City", "Vinh Long", "Phu Quoc Island"],
    "style": "Private tour",
    "group": "2–15 travellers",
    "currency": "GBP, net per person",
    "file": "A-Taste-of-Vietnam-18D17N",
    "theme": "Food & Culture",
    "hero": 2, "strip": [1, 29, 51], "map": "img6.png",
    "stats": [("18", "days / 17 nights"), ("8", "destinations"), ("3", "domestic flights"), ("4", "hands-on cooking experiences")],
    "intro": (
        "A north-to-south journey told through Vietnam's kitchens, markets and street stalls. "
        "Ride a vintage Minsk through Hanoi's backstreets, sleep on Lan Ha Bay, dine like an emperor in Hue, "
        "cook with chefs and families from Hoi An to the Mekong Delta, then unwind on the white sands of Phu Quoc."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo number.
HIGHLIGHTS = [
    ("Hands-on cooking", "Cooking classes in Hanoi, Hoi An and Ho Chi Minh City, plus Banh Xeo with a Mekong family", "Days 3, 9, 12, 13", 31),
    ("Street food by vintage ride", "Minsk motorbike food tour in Hanoi and a Saigon night food tour by Vespa", "Days 2, 10", 10),
    ("Imperial Hue", "UNESCO-listed Imperial Citadel, craft villages and a royal cuisine dinner", "Day 7", 25),
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters and limestone karsts", "Days 5–6", 19),
    ("Mekong homestay", "Boat, bike and kitchen time with the Ut Trinh family on An Binh Island", "Days 13–14", 45),
    ("Phu Quoc beach finale", "Island hopping, snorkelling and a sunset BBQ on the beach", "Days 15–17", 52),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 4, "1–4"),
    ("Lan Ha Bay", 1, "5"),
    ("Hue", 2, "6–7"),
    ("Hoi An", 2, "8–9"),
    ("Ho Chi Minh City", 3, "10–12"),
    ("Vinh Long", 1, "13"),
    ("Phu Quoc", 4, "14–17"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (4, "Hanoi ⇄ Ninh Binh (Hoa Lu, Tam Coc)", "~100 km each way", "~2 h each way", "Private car, expressway"),
    (5, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (6, "Cruise pier → Noi Bai Airport", "~150 km", "~2 h 30 min", "Private car"),
    (6, "Hanoi (HAN) → Hue (HUI)", "~540 km", "~1 h 10 min", "Domestic flight*"),
    (8, "Hue → Hai Van Pass → Da Nang → Hoi An", "~135 km", "~4 h with stops", "Private car"),
    (10, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (10, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (11, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~70 km each way", "~1 h 45 min each way", "Private car"),
    (13, "Ho Chi Minh City → Cai Thia Pier", "~110 km", "~2 h", "Private car, then boat"),
    (14, "Vinh Long → Can Tho Airport", "~45 km", "~1 h", "Boat, bicycle & private car"),
    (14, "Can Tho (VCA) → Phu Quoc (PQC)", "~230 km", "~55 min", "Domestic flight*"),
    (18, "Phu Quoc hotel → Phu Quoc Airport", "~10–20 km", "~20–30 min", "Private car"),
]

LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* Domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image file, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="", night="Hotel in Hanoi",
         text=["Welcome to Hanoi! Upon arrival at Noi Bai International Airport, meet your local driver and transfer to your hotel in the city centre. The remainder of the day is free to relax after your journey or take a gentle stroll around the neighbourhood, soaking up the atmosphere of Vietnam's capital."],
         photos=[(7, "The Huc Bridge to Ngoc Son Temple"), (8, "Turtle Tower, Hoan Kiem Lake"), (9, "St Joseph's Cathedral")]),
    dict(n=2, stay="Hanoi", title="Hanoi Street Food & Fun on Vintage Motorbike & Water Puppet Show", meals="BL", night="Hotel in Hanoi",
         text=["Discover Hanoi from a different perspective on a half-day adventure aboard a vintage Minsk motorcycle. Accompanied by an experienced driver and local guide, venture beyond the main tourist streets to explore the city's hidden backstreets, narrow alleys and bustling local markets. Get a glimpse of everyday life as you pass through neighbourhoods where locals live, work and trade.",
               "Continue towards Hanoi's iconic landmarks, passing Ba Dinh Square, the Ho Chi Minh Mausoleum, West Lake, Truc Bach Lake, the French Quarter and the historic Long Bien Bridge. Make a stop at the famous Hanoi Train Street, where you can enjoy a traditional Vietnamese coffee while experiencing the unique atmosphere of this railway-side neighbourhood.",
               "The experience concludes with a food adventure, sampling a selection of Hanoi specialties such as fresh spring rolls, fried spring rolls, Banh Mi, local noodles and the famous egg coffee.",
               "After the food tour, continue enjoying a walking tour to Dong Xuan Market, the largest covered market in Hanoi, and explore the lively trading atmosphere. Visit Thanh Ha Market to discover another glimpse of local life and traditional market culture. End the day with a traditional water puppet show, a uniquely Vietnamese art form featuring colourful wooden puppets performing folk tales and scenes of rural life accompanied by live traditional music."],
         photos=[(10, "Hanoi Train Street"), (11, "Long Bien Bridge at sunset"), (12, "Water puppet show")]),
    dict(n=3, stay="Hanoi", title="Hanoi – Cooking Class & Cultural Discovery", meals="BL", night="Hotel in Hanoi",
         text=["Start the day with a hands-on Vietnamese cooking class, where you will learn about local ingredients, traditional cooking techniques and the stories behind some of Vietnam's most beloved dishes. Prepare your own meal under the guidance of experienced instructors before sitting down to enjoy your cooking.",
               "In the afternoon, visit the Ho Chi Minh Complex, including the peaceful grounds and Ho Chi Minh's Stilt House, to learn about the life and legacy of Vietnam's beloved leader. Continue to the Temple of Literature, Vietnam's first national university, where traditional architecture, courtyards and historic stone steles offer insight into the country's longstanding respect for education."],
         photos=[(13, "Khue Van Cac, Temple of Literature"), (14, "Ho Chi Minh's Stilt House"), (15, "Hanoi cooking class")]),
    dict(n=4, stay="Hanoi", title="Hanoi – Ninh Binh Day Trip – Hanoi", meals="BL", night="Hotel in Hanoi",
         text=["Depart Hanoi in the morning for Ninh Binh, approximately 100 km south of the capital. Visit Hoa Lu, Vietnam's first capital in the 10th century under the Dinh Dynasty, later succeeded by the Le Dynasty. Explore the ancient temples dedicated to King Dinh Tien Hoang and the Le kings, where precious stone and wooden carvings remain preserved. Continue to Bich Dong Pagoda, a charming three-tiered pagoda nestled into the limestone mountains, offering beautiful views from the upper levels. Enjoy lunch at a local restaurant.",
               "In the afternoon, take a sampan boat ride through Tam Coc, a scenic landscape of limestone karsts, lush rice fields and winding waterways, often referred to as “Ha Long Bay on land.” Row through three natural caves and admire the tranquil countryside, with opportunities to observe local farmers working in the rice fields depending on the season. Return to Hanoi in the late afternoon."],
         photos=[(16, "Hoa Lu ancient capital"), (17, "Bich Dong Pagoda"), (18, "Sampan ride, Tam Coc")]),
    dict(n=5, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(19, "Cruising among the karsts"), (20, "Kayaking on emerald water"), (21, "Lan Ha Bay")]),
    dict(n=6, stay="Hue", title="Lan Ha Bay – Hanoi – Hue by Flight", meals="B,Br", night="Hotel in Hue",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "From there you transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Hue, where your guide meets you on arrival and takes you to your hotel. The evening is yours to rest or stroll along the Perfume River."],
         photos=[(22, "Lan Ha Bay from above"), (23, "Sunset on the bay"), (24, "Last morning on board")]),
    dict(n=7, stay="Hue", title="Hue City Tour & Cuisine", meals="BLD", night="Hotel in Hue",
         text=["The morning is devoted to the Imperial Citadel, the walled palace complex of the Nguyen emperors, who ruled from 1802 to 1945, and a UNESCO World Heritage Site. You tour its gates, courtyards and palace halls, then board a boat on the Perfume River and sail to Thien Mu Pagoda, the seven-storey pagoda dating from 1601 that has become a symbol of Hue. Lunch is a home-cooked meal at a local host's house, a chance to taste Hue's refined cuisine as a family prepares it.",
               "In the afternoon, explore the traditional craft villages of Thanh Tien, famous for its handmade paper flowers, and Sinh Village, known for its folk paintings and traditional cultural heritage. Continue to Bao Vinh, a historic riverside trading town with old houses and a nostalgic atmosphere. Visit Mạ's House for a hands-on experience making traditional Hue pháp lam decorative crafts, discovering the delicate techniques and colourful artistry behind this heritage craft.",
               "In the evening, enjoy a special Hue royal cuisine experience, sampling refined dishes inspired by the culinary traditions of the Nguyen emperors."],
         photos=[(25, "Ngo Mon Gate, Imperial Citadel"), (26, "Thien Mu Pagoda"), (27, "Paper flowers, Thanh Tien")]),
    dict(n=8, stay="Hoi An", title="Hue – Hai Van Pass – Hoi An", meals="BL", night="Hotel in Hoi An",
         text=["After breakfast, depart Hue for Hoi An via the spectacular Hai Van Pass, one of Vietnam's most scenic coastal routes. Enjoy panoramic views of mountains, coastline and the sea as you travel along this winding mountain road, with stops along the way to admire the scenery and take photos.",
               "Arrive in Da Nang and enjoy a seafood lunch at a local restaurant before continuing to Hoi An.",
               "In the afternoon or evening, discover Hoi An's culinary charm on a walking food tour through the Ancient Town. Wander through its lantern-lit streets, stopping at local eateries and food stalls to sample regional specialties such as Cao Lau, White Rose dumplings, Banh Mi and other traditional favourites. Along the way, experience the lively atmosphere and discover the flavours that make Hoi An's cuisine so distinctive."],
         photos=[(28, "Hai Van Pass"), (29, "Lantern-lit Hoi An"), (30, "Cao Lau")]),
    dict(n=9, stay="Hoi An", title="Hoi An – Cooking Class", meals="BL", night="Hotel in Hoi An",
         text=["Your morning begins around 8:15 am followed by a guided walk through Hoi An's colourful central market, where you meet local sellers and learn about the ingredients you will cook with. You then board a boat for a leisurely 25-minute cruise along the Hoi An River to the cooking school. After a stroll through its herb garden, a two-hour hands-on class begins, in which the chefs demonstrate each dish and you then prepare it yourself. You make rice paper from scratch, roll fresh shrimp rice paper rolls, cook crispy Hoi An pancakes and Quang Nam-style fresh noodles with chicken, and finish with a little food carving. Afterwards you sit down to a lunch of everything you have cooked.",
               "The afternoon is free at leisure. Relax at your hotel, visit the beach or explore the charming streets of Hoi An at your own pace."],
         photos=[(31, "Cooking with the chefs"), (32, "Hoi An Central Market"), (33, "Boats on the Hoi An River")]),
    dict(n=10, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Fly to Ho Chi Minh City – Street Food by Vespa", meals="BD", night="Hotel in Ho Chi Minh City",
         text=["Enjoy breakfast and some free time in Hoi An before transferring to Da Nang Airport for your flight to Ho Chi Minh City.",
               "Upon arrival, meet your driver and transfer to your hotel. In the evening, embark on an exciting street food adventure by Vespa, exploring the city from the back of a vintage scooter. Ride through lively streets and local neighbourhoods, stopping at authentic food spots to sample a variety of Saigon specialties, from savoury street snacks to local favourites and refreshing drinks.",
               "Experience the vibrant nightlife, bustling food scene and energetic atmosphere of Ho Chi Minh City in a fun and memorable way."],
         photos=[(34, "Saigon street food"), (35, "Banh Mi"), (36, "Saigon by night")]),
    dict(n=11, stay="Ho Chi Minh City", title="Cu Chi Tunnels – Ho Chi Minh City Half-Day City Tour", meals="BLD", night="Hotel in Ho Chi Minh City",
         text=["In the morning, depart for the Cu Chi Tunnels, an extensive underground network that played an important role during the Vietnam War. Explore the tunnels and learn about their construction, history and the extraordinary conditions in which people lived and operated underground.",
               "Return to Ho Chi Minh City for lunch before continuing with a city tour. Visit the Independence Palace, formerly the Presidential Palace of South Vietnam and a landmark associated with the end of the war in 1975. Continue to the Saigon Central Post Office, an impressive example of French colonial architecture, and the nearby Notre-Dame Cathedral Basilica of Saigon, admired for its distinctive architecture and historical significance (exterior visits, subject to restoration progress).",
               "In the evening, enjoy dinner on board a cruise along the Saigon River, taking in the city's illuminated skyline and lively riverside atmosphere."],
         photos=[(37, "Cu Chi Tunnels"), (38, "Independence Palace"), (39, "Saigon Central Post Office")]),
    dict(n=12, stay="Ho Chi Minh City", title="Ho Chi Minh City Cooking Class & Coffee Making", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Start the day with a hands-on cooking class, where you will discover the flavours of Vietnamese home cooking and learn how local ingredients are transformed into traditional dishes. Guided by the chef, prepare a selection of Vietnamese specialties before enjoying your freshly cooked lunch.",
               "In the afternoon, explore Vietnam's rich coffee culture through a coffee-making experience. Learn about the journey of Vietnamese coffee, from bean selection and roasting to brewing techniques, and discover the distinctive flavours and traditions behind the country's beloved coffee culture."],
         photos=[(40, "Vietnamese drip coffee"), (41, "Home-style Vietnamese dishes"), (42, "Fried spring rolls")]),
    dict(n=13, stay="Vinh Long", title="Ho Chi Minh City – Cai Thia – Ut Trinh Homestay – Vinh Long", meals="BLD", night="Homestay in Vinh Long",
         text=["Leave Ho Chi Minh City behind and travel to the Mekong Delta, where lush orchards, winding canals and traditional riverside communities await.",
               "Upon arrival at Cai Thia Pier, begin your journey by boat and visit a local artisan to discover the traditional craft of making rice paper. Continue with a cycling excursion through the peaceful countryside and the famous Hoa Loc mango orchards, passing fruit gardens, traditional houses and village schools along the way.",
               "Visit a local home to learn how to make Banh Tieu and enjoy freshly prepared treats with hot tea. Return to the pier and board your boat for a leisurely cruise towards An Binh Island, enjoying lunch on board along the way.",
               "Upon arrival, check in at Ut Trinh Homestay and meet your local hosts. In the afternoon, enjoy some time to relax before joining the family in the kitchen to prepare Banh Xeo, a traditional Vietnamese savoury pancake. Enjoy dinner together and experience the warm hospitality of a local Mekong Delta family."],
         photos=[(43, "Ut Trinh Homestay"), (44, "Banh Xeo"), (45, "Mekong Delta canal")]),
    dict(n=14, stay="Phu Quoc", title="Vinh Long – Can Tho – Phu Quoc Island by Flight", meals="B", night="Hotel on Phu Quoc Island",
         text=["Wake up to the sounds of the countryside and enjoy breakfast at the homestay before saying goodbye to your hosts.",
               "Travel by boat along the Mekong River, passing floating fish farms and riverside communities. Stop at Vinh Long Market, where colourful stalls display fresh produce, tropical fruits, seafood and local specialties, offering a glimpse into the lively trading culture of the delta.",
               "Continue to Duong Chua Bridge and enjoy a cycling excursion to Phuoc Hau Village, where you can explore local vegetable farms, rice fields and rural landscapes. Meet local farmers and learn about their daily work before cycling back to the boat.",
               "Conclude the Mekong experience at Vinh Long and transfer to Can Tho Airport for your flight to Phu Quoc. Upon arrival, transfer to your hotel and enjoy the remainder of the day at leisure."],
         photos=[(46, "Mekong islands from above"), (47, "Phuoc Hau vegetable farms"), (48, "Mekong riverside town")]),
    dict(n=15, stay="Phu Quoc", title="Phu Quoc on Land Tour", meals="BL", night="Hotel on Phu Quoc Island",
         text=["Discover the highlights of Phu Quoc on a full-day island tour. Begin with a visit to a pearl farm, where you can learn about the cultivation process and discover how pearls are produced. Continue to a local sim wine producer to learn about the island's signature fruit wine, followed by a visit to a pepper farm, where Phu Quoc's famous pepper is grown and harvested.",
               "Visit Ho Quoc Pagoda, a beautiful Buddhist temple overlooking the sea, offering peaceful surroundings and spectacular coastal views.",
               "Continue to Phu Quoc Prison, a historical site that provides insight into the island's wartime history. In the afternoon, relax at Sao Beach, known for its white sand and turquoise waters. Enjoy some free time to swim, unwind and soak up the tropical sunshine before returning to your hotel."],
         photos=[(49, "Ho Quoc Pagoda"), (50, "Phu Quoc Prison"), (51, "Sao Beach")]),
    dict(n=16, stay="Phu Quoc", title="Phu Quoc – Island Hopping, Snorkelling & Sunset BBQ on the Beach", meals="BD", night="Hotel on Phu Quoc Island",
         text=["Enjoy a leisurely morning at the hotel, with time to relax by the pool or beach. In the afternoon, embark on a speedboat excursion to the southern islands of Phu Quoc. Stop at Hon Xuong (or Hon Gam Ghi) for snorkelling and discover colourful coral reefs and marine life. Continue to Hon May Rut Trong, where you can swim, relax on the beach or enjoy optional water activities such as kayaking and SUP. As the sun sets, savour a delicious BBQ dinner on the beach, surrounded by the beautiful scenery of the island, before returning to the hotel in the evening."],
         photos=[(52, "May Rut Island"), (53, "Island hopping by boat"), (54, "Snorkelling over coral")]),
    dict(n=17, stay="Phu Quoc", title="Phu Quoc Island – Free at Leisure", meals="B", night="Hotel on Phu Quoc Island",
         text=["Enjoy a full day at leisure on Phu Quoc Island. Relax on the beach, swim in the sea, enjoy the facilities at your resort or treat yourself to a spa experience.",
               "Alternatively, explore the island at your own pace, visit local cafés or simply enjoy a peaceful day in the tropical surroundings."],
         photos=[(55, "Palm-fringed beach"), (56, "Kayaking on clear water"), (57, "Beachfront relaxation")]),
    dict(n=18, stay="Phu Quoc", title="Phu Quoc Island Departure", meals="B", night=None,
         text=["Enjoy your final breakfast on the island and some free time before checking out. At the scheduled time, transfer to Phu Quoc International Airport for your departure flight.",
               "Take home wonderful memories of Vietnam, from the vibrant street food culture of Hanoi and the imperial flavours of Hue to the charming streets of Hoi An, the culinary adventures of Ho Chi Minh City, the warm hospitality of the Mekong Delta and the tropical beauty of Phu Quoc."],
         photos=[]),
]

GROUPS = ["2", "3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [2275, 1360, 1150, 1122, 1060, 1021, 1006], 363),
               ("Premium 4★", [2501, 1586, 1377, 1349, 1286, 1247, 1233], 575),
               ("Deluxe 5★", [3309, 2396, 2186, 2159, 2097, 2058, 2045], 1396)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [2263, 1348, 1139, 1111, 1047, 1008, 995], 335),
               ("Premium 4★", [2419, 1505, 1295, 1267, 1204, 1165, 1150], 479),
               ("Deluxe 5★", [3079, 2166, 1957, 1930, 1867, 1829, 1815], 1150)]),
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
    ("Hanoi", 4, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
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
    ("Vinh Long", 1, [("Ut Trinh Homestay", "Same homestay for all categories", "")] * 3),
    ("Phu Quoc", 4, [("Haya Hotel", "Standard Double", "www.haya-hotels.com"),
                     ("Amarin Resort & Spa", "Deluxe Ocean View", "www.amarinresort.com.vn"),
                     ("La Veranda Resort", "Deluxe Garden", "laverandaresorts.com")]),
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
