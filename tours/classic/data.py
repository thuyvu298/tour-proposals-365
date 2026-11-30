# All tour content, taken from "Vietnam Classic in 15 Days" (original .docx), proofread.
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Vietnam",
    "title_big": "Classic",
    "duration": "15 days / 14 nights",
    "route": ["Hanoi", "Sapa", "Lan Ha Bay", "Hue", "Hoi An", "Ho Chi Minh City"],
    "style": "Private tour",
    "group": "2–15 travellers",
    "currency": "GBP, net per person",
    "file": "Vietnam-Classic-15D14N",
    "theme": "North to South",
    "hero": 1, "strip": [2, 32, 25], "map": "img6.png",
    "stats": [("15", "days / 14 nights"), ("6", "destinations"), ("2", "domestic flights"),
              ("2", "overnight journeys: sleeper train & bay cruise")],
    "intro": (
        "Vietnam's essential journey from north to south. Explore thousand-year-old Hanoi by cyclo and vintage jeep, "
        "trek to Red Dao villages among Sapa's rice terraces, sleep on Lan Ha Bay, discover imperial Hue, My Son and "
        "the old town of Hoi An, then taste Saigon's street food from the back of a vintage Vespa."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo number.
HIGHLIGHTS = [
    ("Hanoi, old and new", "Ho Chi Minh Complex, Temple of Literature, a cyclo ride, water puppets and a street food walk", "Day 2", 12),
    ("Vintage jeep to Bat Trang", "Army jeep across Long Bien Bridge to a centuries-old ceramic village", "Day 3", 14),
    ("Sapa & the Red Dao", "A local market, two nights at Topas Ecolodge and a 9.7 km trek to Red Dao villages", "Days 4–5", 19),
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters and limestone karsts", "Days 7–8", 26),
    ("Imperial Hue", "UNESCO-listed Citadel, Thien Mu Pagoda by boat, Tu Duc Tomb and street food by cyclo", "Day 9", 31),
    ("My Son & Hoi An", "UNESCO-listed Cham sanctuary and a walk through Hoi An's old town", "Day 11", 37),
]

# Destinations in route order: name, nights, days covered. Hanoi is split (Days 1–2 and Day 6).
STAYS = [
    ("Hanoi", 3, "1–2, 6"),
    ("Overnight train", 1, "3"),
    ("Sapa", 2, "4–5"),
    ("Lan Ha Bay", 1, "7"),
    ("Hue", 2, "8–9"),
    ("Hoi An", 3, "10–12"),
    ("Ho Chi Minh City", 2, "13–14"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (3, "Hanoi ⇄ Bat Trang via Long Bien Bridge", "~15 km each way", "~45 min each way", "Vintage army jeep"),
    (3, "Hanoi → Lao Cai", "~300 km", "~8 h overnight", "Overnight train"),
    (4, "Lao Cai Station → Sapa", "~35 km", "~1 h", "Private car"),
    (5, "Sapa ⇄ trek start (Silver Stone Mountain)", "18 km each way", "~1 h 30 min in total", "Private car, then ~9.7 km trek"),
    (6, "Sapa → Hanoi", "~320 km", "~5 h 30 min – 6 h", "Private car, expressway"),
    (7, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (8, "Cruise pier → Noi Bai Airport (Hanoi)", "~150 km", "~2 h 30 min", "Private car"),
    (8, "Hanoi (HAN) → Hue (HUI)", "~540 km", "~1 h 10 min", "Domestic flight*"),
    (8, "Phu Bai Airport → Hue city", "~15 km", "~25 min", "Private car"),
    (10, "Hue → Hai Van Pass → Hoi An", "~135 km", "3 h 30 min – 4 h with stops", "Private car"),
    (11, "Hoi An ⇄ My Son Sanctuary", "~40 km each way", "~1 h each way", "Private car"),
    (13, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (13, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (13, "Tan Son Nhat Airport → city centre", "~8 km", "~30 min", "Private car"),
    (15, "City centre → Tan Son Nhat Airport", "~8 km", "~30 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic, train and flight schedules. "
             "* Domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image number or wm_ file, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="", night="Hotel in Hanoi",
         text=["Your journey begins in Vietnam's thousand-year-old capital. On arrival at Noi Bai International Airport, your guide meets you and takes you to your hotel. The rest of the day is free to rest, or to take a first stroll through the lively lanes at your own pace."],
         photos=[(7, "Tran Quoc Pagoda"), (8, "St Joseph's Cathedral"), (9, "Hanoi's lively streets")]),
    dict(n=2, stay="Hanoi", title="Hanoi City Tour & Food Tour", meals="BL", night="Hotel in Hanoi",
         text=["After breakfast, your guide takes you through the historic heart of Hanoi. You begin at the Ho Chi Minh Mausoleum complex, the memorial grounds dedicated to President Ho Chi Minh. The Mausoleum is closed on Mondays and Fridays and during its annual maintenance period, though the surrounding grounds remain open. Nearby you also visit the One Pillar Pagoda, built in 1049 under Emperor Ly Thai Tong and designed to resemble a lotus blossom rising from a pond, set on a single stone pillar. Next is the Temple of Literature, Vietnam's first national university, founded in 1070 and dedicated to Confucius and scholarship. You then stop for lunch at a local restaurant to try Vietnamese cuisine in the northern style.",
               "In the afternoon you walk to Ngoc Son Temple, a small shrine on an island in Hoan Kiem Lake, reached by a graceful red wooden bridge and dedicated to national hero Tran Hung Dao. You then settle into a cyclo for a one-hour ride through the Old Quarter's narrow streets, and finish with a traditional water puppet show, an art form born in the rice fields of the Red River Delta, where wooden puppets dance on the surface of the water. After the show, join a walking food tour through the Old Quarter's streets, tasting local specialities at small family-run eateries while your guide explains the dishes and the stories behind them."],
         photos=[(10, "Ho Chi Minh Mausoleum"), (11, "The Huc Bridge to Ngoc Son Temple"), (12, "Cyclo ride through the Old Quarter")]),
    dict(n=3, stay="Overnight train", title="Hanoi – Jeep Tour to Bat Trang – Overnight Train to Lao Cai", meals="BL", night="On the train",
         text=["After breakfast, your guide meets you at your hotel with a short safety briefing, and you climb aboard a vintage army jeep. You wind through the lively streets of the Old Quarter, cross the Red River over the historic Long Bien Bridge, and head out into the countryside of the Red River Delta. Along the way you pass green farmland where you can watch local farmers at work.",
               "You arrive at Bat Trang, a centuries-old ceramic village beside the river. Walk through the workshops and kilns, talk with local artisans, and learn how the village's pottery is shaped and fired by hand. Lunch is served in the village.",
               "In the afternoon, you return to Hanoi and have free time to rest or explore before the evening. You then board the overnight train to Lao Cai and settle into your cabin for the journey north to the mountains."],
         photos=[(13, "Long Bien Bridge at sunset"), (14, "Ceramics in Bat Trang"), (15, "Hand-painted Bat Trang pottery")]),
    dict(n=4, stay="Sapa", title="Lao Cai – Sapa – Visit Local Market", meals="BL", night="Topas Ecolodge, Sapa",
         text=["Arrive in Lao Cai in the morning and continue the scenic drive uphill to Sapa, passing through winding mountain roads, lush valleys and terraced hillsides. Upon arrival, visit a local market where ethnic minority communities from the surrounding villages gather to trade local produce, household goods, handicrafts and traditional clothing. Take time to wander through the market, observe the daily activities of local vendors and get a glimpse into the vibrant life of the mountain communities.",
               "After the market visit, enjoy lunch at a local restaurant before transferring to Topas Ecolodge, nestled on a hillside overlooking the spectacular Hoang Lien Son mountain range and surrounding valleys. Check in and spend the remainder of the afternoon at leisure, relaxing in the peaceful surroundings, enjoying the panoramic mountain views or unwinding at the lodge after your journey."],
         photos=[(16, "Red Dao women at the market"), (17, "Hmong textiles for sale"), (18, "Terraced hills around Sapa")]),
    dict(n=5, stay="Sapa", title="Hiking to Red Dao Minority Villages", meals="BL", night="Topas Ecolodge, Sapa",
         text=["Depart Sapa by vehicle and travel approximately 18 km to the starting point of your trek. From here, begin walking along the foothills of Silver Stone Mountain, following quiet trails through the mountainous landscape. Along the way, enjoy panoramic views of deep valleys, rolling hills and rice terraces cascading down the mountainsides, with opportunities to observe the rhythms of local life in the surrounding villages.",
               "Around midday, arrive at Lech Village, home to the Red Dao community. Explore the village, learn about the local way of life and discover some of the community's distinctive cultural traditions. Enjoy lunch in a local village house, offering a chance to experience the warmth of local hospitality and a taste of home-cooked Vietnamese food.",
               "In the afternoon, continue trekking towards a nearby Red Dao village, following hillside paths that gradually lead back to the main road. Enjoy the scenery along the way, with views of scattered mountain peaks, expansive rice terraces and the beautiful Muong Bo River winding through the valley. Upon reaching the main road, your vehicle will be waiting for the transfer back to Sapa.",
               "Tour information – Grade: moderate · Trekking distance: approx. 9.7 km · Walking time: approx. 4.5 hours · Driving time: approx. 1.5 hours · Transfer distance: 18 km each way · Highlights: Red Dao culture, village life and rice terraces."],
         photos=[(19, "Red Dao women in the rice fields"), (20, "Red Dao embroidery"), (21, "Trekking through the terraces")]),
    dict(n=6, stay="Hanoi", title="Sapa – Hanoi", meals="B", night="Hotel in Hanoi",
         text=["Enjoy a leisurely morning, taking in the peaceful mountain surroundings and spectacular valley views. You may spend your free time relaxing at the lodge, enjoying its facilities or simply soaking up the fresh mountain air before check-out.",
               "At the scheduled time, board your vehicle for the journey back to Hanoi, enjoying the scenic mountain roads and countryside landscapes along the way. Upon arrival, check in to your hotel and enjoy the remainder of the day at leisure."],
         photos=[("wm_mh_Valley11.jpg", "Morning views over the Sapa valleys"), (23, "Thang Long Imperial Citadel, Hanoi"), (24, "Hanoi's Old Quarter by night")]),
    dict(n=7, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(25, "Lan Ha Bay from above"), (26, "Kayaking on emerald water"), (27, "Sailing among the karsts")]),
    dict(n=8, stay="Hue", title="Lan Ha Bay – Hanoi – Hue by Flight", meals="B,Br", night="Hotel in Hue",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "After disembarkation, you transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Hue, where your guide meets you on arrival and takes you to your hotel. The evening is yours to rest or stroll along the Perfume River."],
         photos=[(28, "Speedboat back to the pier"), (29, "Last morning on the bay"), ("wm_truongtien_night.jpg", "Truong Tien Bridge on the Perfume River")]),
    dict(n=9, stay="Hue", title="Hue City Tour", meals="BLD", night="Hotel in Hue",
         text=["The morning is devoted to the Imperial Citadel, the walled palace complex of the Nguyen emperors, who ruled from 1802 to 1945, and a UNESCO World Heritage Site. You tour its gates, courtyards and palace halls, then board a boat on the Perfume River and sail to Thien Mu Pagoda, the seven-storey pagoda dating from 1601 that has become a symbol of Hue. Lunch is a home-cooked meal at a local host's house, a chance to taste Hue's refined cuisine as a family prepares it.",
               "In the afternoon you visit Tu Duc Tomb, the serene lakeside resting place of Emperor Tu Duc, set among pine trees and pavilions, and finish at Tu Hieu Pagoda, a peaceful forest monastery home to a community of monks, before discovering the culinary charm of Hue on a leisurely cyclo ride through the city's streets. Explore the local food scene, stopping at traditional eateries and street food stalls to sample a variety of authentic Hue specialities. Along the way, experience the city's lively evening atmosphere, observe local daily life and enjoy the unique flavours that make Hue's cuisine so distinctive. It is a relaxed and delicious way to explore the city's food culture while seeing Hue from a different perspective."],
         photos=[(31, "Imperial Citadel, Hue"), (32, "Perfume River and Thien Mu Pagoda"), (33, "Tu Hieu Pagoda")]),
    dict(n=10, stay="Hoi An", title="Hue – Hai Van Pass – Hoi An", meals="B", night="Hotel in Hoi An",
         text=["After breakfast you check out and set off by private car for Hoi An, a drive of about three and a half to four hours including stops. The route crosses the Hai Van Pass, where the road climbs between mountains and sea, with photo stops along the way, and lunch is taken at a restaurant en route. You arrive in Hoi An and check in to your hotel, and the rest of the day is free to relax, swim or wander the old town at your own pace."],
         photos=[(34, "Hai Van Pass"), ("wm_haivan_gate2.jpg", "Hai Van Gate at the top of the pass"), (36, "Hoi An riverside at dusk")]),
    dict(n=11, stay="Hoi An", title="My Son Sanctuary – Hoi An Walking Tour", meals="BL", night="Hotel in Hoi An",
         text=["After breakfast, depart Hoi An for My Son Sanctuary, a UNESCO World Heritage Site nestled in a lush valley surrounded by forested mountains. Once the religious and political centre of the Champa Kingdom, this remarkable complex dates back to the 4th century and features an impressive collection of ancient brick temples and towers dedicated to Hindu deities. Accompanied by your guide, explore the temple ruins and learn about the history, architecture and spiritual beliefs of the Cham civilisation, as well as its enduring cultural influence in central Vietnam.",
               "After exploring the sanctuary, enjoy lunch at a local restaurant.",
               "In the afternoon, your walking tour begins in Hoi An's old town at the Japanese Covered Bridge, the town's emblem, built by Japanese merchants to link their quarter with the Chinese one. A short walk away, the Fujian Assembly Hall is dedicated to Thien Hau, the goddess who protects sailors, and Tan Ky Old House is a merchant home passed down through generations. The walk ends at Hoi An Market, where fruit, herbs, flowers and food stalls show the daily rhythm of local life."],
         photos=[(37, "My Son Sanctuary"), (38, "Japanese Covered Bridge"), (39, "Hoi An Market")]),
    dict(n=12, stay="Hoi An", title="Hoi An – Free at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Enjoy a leisurely day at your own pace in Hoi An. You may choose to wander through the charming streets of the Ancient Town, browse local boutiques and handicraft shops, or relax at one of the many riverside cafés. Alternatively, spend some time unwinding at the beach or cycling around the old town and the rice fields.",
               "The day is free for personal exploration, relaxation and enjoying the laid-back atmosphere of this charming riverside town."],
         photos=[(40, "An Bang Beach"), (41, "Cycling through Hoi An"), (42, "Hoi An silk lanterns")]),
    dict(n=13, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Fly to Ho Chi Minh City – Food Tour by Vespa", meals="BD", night="Hotel in Ho Chi Minh City",
         text=["After breakfast you check out and drive about 45 minutes from Hoi An to Da Nang Airport for your flight to Ho Chi Minh City. Your guide meets you on arrival and takes you to your hotel, where you have time to rest.",
               "In the early evening, set off on a street food tour, riding as a passenger on a vintage Vespa with a local driver-guide. You ride through the city's busy streets and local districts, stopping at several places to enjoy street food and local specialities, with your guide sharing stories about the dishes and southern culture along the way. There are photo stops at a viewpoint and a city landmark, and a chance to watch Saigon's nightlife unfold around you. Food, dessert and drinks are included, so dinner is covered along the way."],
         photos=[(43, "Saigon noodle soup"), (44, "Banh Mi"), (45, "Saigon by night")]),
    dict(n=14, stay="Ho Chi Minh City", title="Ho Chi Minh City – Full-Day City Tour", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["After breakfast, you tour the heart of Ho Chi Minh City, where French colonial architecture sits alongside reminders of the war. You begin at the Independence Palace, the former presidential palace of South Vietnam, preserved much as it was on 30 April 1975, when the war ended here. Nearby is the Notre Dame Cathedral of Saigon, a red-brick cathedral with twin bell towers, built by the French in the late 19th century with materials brought from France (exterior visit, subject to restoration progress). Opposite it stands the Central Post Office, a grand colonial-era building with a vaulted hall, often credited to Gustave Eiffel and still in use today. The morning ends at the War Remnants Museum, a moving collection of photographs, documents and military equipment that records the human cost of the Vietnam War. Lunch is at a local restaurant.",
               "In the afternoon, explore Thien Hau Pagoda, dedicated to the Chinese sea goddess Mazu, before continuing to Binh Tay Market, a bustling wholesale market where you can observe local trading activities and discover the vibrant commercial life of the neighbourhood."],
         photos=[(46, "Independence Palace"), (47, "Notre Dame Cathedral, Saigon"), (48, "Incense coils, Thien Hau Pagoda")]),
    dict(n=15, stay="Ho Chi Minh City", title="Ho Chi Minh City Departure", meals="B", night=None,
         text=["After breakfast, you check out and your guide transfers you to the airport for your onward flight, ending your journey through Vietnam."],
         photos=[]),
]

GROUPS = ["2", "3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [1834, 1191, 1047, 1026, 983, 957, 948], 526),
               ("Premium 4★", [1968, 1324, 1180, 1160, 1117, 1092, 1082], 645),
               ("Deluxe 5★", [2444, 1801, 1657, 1637, 1596, 1570, 1561], 1134)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [1826, 1183, 1038, 1018, 975, 949, 940], 515),
               ("Premium 4★", [1931, 1288, 1144, 1123, 1081, 1055, 1045], 608),
               ("Deluxe 5★", [2358, 1715, 1572, 1552, 1510, 1485, 1476], 1044)]),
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
    ("Hanoi", 3, [("La Dolce Vita Hotel", "Superior (Sgl/Dbl/Twn)", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Overnight train", 1, [("Overnight train Hanoi – Lao Cai", "Sleeper cabin (train and cabin class to be confirmed)", "")] * 3),
    ("Sapa", 2, [("Topas Ecolodge", "Same lodge for all categories (room type to be confirmed)", "")] * 3),
    ("Lan Ha Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                              ("Halora Kairos Cruise", "Junior Suite", "www.halorakairoscruise.com"),
                              ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
    ("Hue", 2, [("Asia Hotel Hue", "Deluxe", "www.asiahotel.com.vn"),
                ("Thanh Lich Royal Boutique Hotel", "Premium Deluxe", "www.thanhlichhotel.com.vn"),
                ("Azerai La Residence Hotel & Spa", "Superior", "www.la-residence-hue.com")]),
    ("Hoi An", 3, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 2, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
]

PHOTO_CREDITS = [
    "Muong Hoa Valley, Sapa by Christophe95 (CC BY-SA 4.0)",
    "Truong Tien Bridge at night by Lưu Ly (public domain)",
    "Hai Van Gate by David McKelvey (CC BY 2.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
