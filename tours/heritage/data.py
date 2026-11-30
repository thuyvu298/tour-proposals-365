# All tour content, taken from "Vietnam Through Local Hands - 14-Day Heritage Journey" (original .docx).
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Vietnam Through Local Hands",
    "title_big": "Heritage Journey",
    "name": "Vietnam Through Local Hands – Heritage Journey",
    "duration": "14 days / 13 nights",
    "route": ["Hanoi", "Lan Ha Bay", "Hue", "Hoi An", "Ho Chi Minh City", "Vinh Long"],
    "style": "Private tour",
    "group": "2–15 travellers",
    "currency": "GBP, net per person",
    "file": "Vietnam-Through-Local-Hands-Heritage-Journey-14D13N",
    "theme": "Heritage & Craft Villages",
    "hero": 1, "strip": [2, 13, 45], "map": "img6.png",
    "stats": [("14", "days / 13 nights"), ("6", "destinations"), ("2", "domestic flights"), ("10+", "craft villages & workshops")],
    "intro": (
        "A journey through Vietnam guided by the people who keep its traditions alive. "
        "Share a home-cooked welcome dinner in Hanoi, ride a vintage jeep to the ancient Co Loa Citadel, sleep on Lan Ha Bay, "
        "shape clay and paper flowers in the craft villages of Hue, watch boat-builders and weave sleeping mats on Cam Kim island, "
        "and end in the Mekong Delta with a family homestay and the brick kilns of Vinh Long's “Red Kingdom”."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Living craft villages", "Pottery, bamboo weaving, paper flowers and woodblock prints around Hue, plus woodwork and mat-weaving on Cam Kim", "Days 7, 9", 25),
    ("Vintage jeep to Co Loa", "Army jeep ride over Long Bien Bridge to a 3rd-century BC citadel, with lunch in a village home", "Day 3", 14),
    ("Imperial Hue", "UNESCO-listed Imperial Citadel, Perfume River boat to Thien Mu Pagoda and Tu Duc Tomb", "Day 6", 22),
    ("Night on Lan Ha Bay", "Overnight cruise among emerald waters and limestone karsts", "Days 4–5", 16),
    ("Hoi An by hand", "Market-to-table cooking class, lantern making and a bike ride to Tra Que herb gardens", "Day 10", 36),
    ("Mekong homestay", "Ut Trinh family homestay on An Binh island and a boat trip through the brick-kiln “Red Kingdom”", "Days 13–14", 44),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 3, "1–3"),
    ("Lan Ha Bay", 1, "4"),
    ("Hue", 3, "5–7"),
    ("Hoi An", 3, "8–10"),
    ("Ho Chi Minh City", 2, "11–12"),
    ("Vinh Long", 1, "13"),
]

# Route & transfers. Distances/times are INDICATIVE (only some are stated in the original) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi Old Quarter", "~30 km", "45–60 min", "Private car"),
    (3, "Hanoi ⇄ Co Loa Citadel (via Long Bien Bridge)", "~25 km each way", "~1 h each way with stops", "Vintage army jeep"),
    (4, "Hanoi → Lan Ha Bay cruise pier", "~150 km", "~2 h 30 min", "Private car, expressway"),
    (5, "Cruise pier → Noi Bai Airport", "~150 km", "~2 h 30 min", "Private car"),
    (5, "Hanoi (HAN) → Hue (HUI)", "~540 km", "~1 h 10 min", "Domestic flight*"),
    (7, "Hue ⇄ Phuoc Tich & Bao La craft villages", "~40 km each way", "~1 h each way", "Private car"),
    (8, "Hue → Hai Van Pass → Hoi An", "~135 km", "3 h 30 min – 4 h with stops", "Private car"),
    (11, "Hoi An → Da Nang Airport", "~30 km", "~45 min", "Private car"),
    (11, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (12, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~70 km each way", "1 h 30 min – 2 h each way", "Private car"),
    (13, "Ho Chi Minh City → Vinh Long tourist pier", "~135 km", "3 h – 3 h 30 min", "Private car, then boat"),
    (14, "Vinh Long pier → Ho Chi Minh City (airport)", "~140 km", "~3 h", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* Domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image ref, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="D", night="Hotel in Hanoi",
         text=["Your journey begins in Vietnam's thousand-year-old capital with a warm family-style welcome.",
               "On arrival at Noi Bai International Airport, your guide will meet you and take you by private car to your hotel in Hanoi's Old Quarter, a journey of about 45 to 60 minutes depending on traffic. Free at leisure until dinner time. You are welcomed into the home of a local host for a home-cooked dinner, where you can meet the family, taste traditional northern dishes and ease into Vietnam in a warm, friendly setting."],
         photos=[(7, "Hanoi Old Quarter from above"), (8, "Hat seller in the Old Quarter"), (9, "Old Quarter by night")]),
    dict(n=2, stay="Hanoi", title="Hanoi City Tour", meals="BL", night="Hotel in Hanoi",
         text=["After breakfast, the morning begins with a half-day walking tour of the French Quarter. You start at Ly Thai To Square, where the statue of the emperor who founded Thang Long, today's Hanoi, stands beside Hoan Kiem Lake, and continue past the colonial-era State Bank of Vietnam and the Sofitel Legend Metropole, the landmark hotel that opened in 1901. From there you reach the neo-classical Hanoi Opera House, then the Vietnam National Museum of History, which traces the country's story from prehistory to the early twentieth century, and pass the historic campus of the Hanoi University of Pharmacy. The walk ends at the Hoa Lo Prison Relic, built by the French and later nicknamed the “Hanoi Hilton” by American pilots held there. Lunch follows at a local restaurant.",
               "In the afternoon you continue to the Ho Chi Minh Complex, the memorial grounds dedicated to President Ho Chi Minh. The Mausoleum is closed on Mondays and Fridays and during its annual maintenance period, though the surrounding grounds remain open. Nearby you also visit the One Pillar Pagoda, built in 1049 under Emperor Ly Thai Tong and designed to resemble a lotus blossom rising from a pond, set on a single stone pillar. Next is the Temple of Literature, Vietnam's first national university, founded in 1070 and dedicated to Confucius and scholarship, and the day closes at the Vietnam Fine Arts Museum, where traditional and modern art, from lacquer painting to folk sculpture, is on show. You return to the hotel for a free evening."],
         photos=[(10, "Turtle Tower, Hoan Kiem Lake"), (11, "Presidential Palace, Ho Chi Minh Complex"), (12, "One Pillar Pagoda")]),
    dict(n=3, stay="Hanoi", title="Hanoi Jeep Tour – Co Loa Citadel", meals="BL", night="Hotel in Hanoi",
         text=["Leave the city streets behind and ride out to the countryside to one of Vietnam's oldest capitals.",
               "After breakfast your guide and driver collect you from the hotel in a vintage army jeep. You start in the motorbike-filled streets of the Old Quarter and cross the historic Long Bien Bridge over the Red River, with a stop for photos of the old bridge and the view over the river and the city. The jeep then threads through the back alleys of Hanoi's outskirts, a side of the city few visitors see, and crosses Dong Tru Bridge over the Duong River into the rural villages beyond, where you see farmers working in the fields and livestock being raised and get a sense of how everyday life changes outside the city.",
               "The main destination is Co Loa Ancient Citadel, a fortified settlement dating back to the 3rd century BC, built of rammed earth with circular walls and moats. Its preserved architecture introduces the origins, history and mythology of the Vietnamese people. From there you explore Co Loa village, a living museum of rural culture where you learn about wet rice farming, visit local markets and see handicrafts being made. The day ends with a home-hosted lunch prepared by a local family, a chance for cultural exchange and authentic home-cooked food, before the jeep takes you back to Hanoi. The afternoon is free for your own exploration of the Old Quarter."],
         photos=[("wm_long_bien_bridge.jpg", "Long Bien Bridge"), (14, "Vintage army jeep tour"), (15, "Co Loa Ancient Citadel")]),
    dict(n=4, stay="Lan Ha Bay", title="Hanoi – Lan Ha Bay – Overnight on Cruise", meals="BLD", night="On the cruise",
         text=["Depart Hanoi for a scenic journey to the coast, passing through the countryside of northern Vietnam. Upon arrival at the harbour, board your cruise and begin exploring Lan Ha Bay, known for its emerald waters, secluded beaches and spectacular limestone karsts.",
               "Enjoy lunch on board while the cruise sails through the bay. Spend the afternoon discovering the surrounding scenery and participating in the cruise's activities, before enjoying dinner and an overnight stay on board."],
         photos=[(16, "Red-sail junk among the karsts"), (17, "Kayaks on a secluded beach"), (18, "Floating vendor on emerald water")]),
    dict(n=5, stay="Hue", title="Lan Ha Bay – Hanoi – Hue by Flight", meals="B,Br", night="Hotel in Hue",
         text=["You wake up early and enjoy traditional Vietnamese coffee, tea and breakfast pastries in the dining room. Back on board, a hearty breakfast or brunch is served while the ship cruises back to the disembarkation point, and you can savour the last moments of the voyage on the terrace deck before a speedboat takes you back to the pier.",
               "After disembarkation, you transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Hue, where your guide meets you on arrival and takes you to your hotel. The evening is yours to rest or stroll along the Perfume River."],
         photos=[(19, "Lan Ha Bay from above"), (20, "Sunrise over the bay"), ("wm_truong_tien_bridge.jpg", "Truong Tien Bridge over the Perfume River")]),
    dict(n=6, stay="Hue", title="Hue City", meals="BL", night="Hotel in Hue",
         text=["The morning is devoted to the Imperial Citadel, the walled palace complex of the Nguyen emperors, who ruled from 1802 to 1945, and a UNESCO World Heritage Site. You tour its gates, courtyards and palace halls, then board a boat on the Perfume River and sail to Thien Mu Pagoda, the seven-storey pagoda dating from 1601 that has become a symbol of Hue.",
               "Lunch is a home-cooked meal at a local host's house, a chance to taste Hue's refined cuisine as a family prepares it. In the afternoon you visit Tu Duc Tomb, the serene lakeside resting place of Emperor Tu Duc, set among pine trees and pavilions, and finish at Tu Hieu Pagoda, a peaceful forest monastery home to a community of monks, before returning to the hotel."],
         photos=[(22, "Ngo Mon Gate, Imperial Citadel"), (23, "Thien Mu Pagoda"), (24, "Tu Duc Tomb")]),
    dict(n=7, stay="Hue", title="Hue Villages", meals="BL", night="Hotel in Hue",
         text=["Leaving the royal city behind, you drive into the quiet countryside around Hue, where centuries-old crafts are still made by hand much as they were generations ago. The morning begins at Phuoc Tich, an ancient village of about 500 years beside the O Lau River, where time seems to move more slowly among its old garden houses. Here families still shape clay on the wheel and by hand, and fire their earthenware in traditional wood-fired kilns. You watch the potters at work, feel the clay for yourself and try your hand at shaping a small piece. Next is Bao La, a village of skilled weavers who turn bamboo and rattan into baskets, trays and everyday household items. You see how the strips are split, smoothed and woven with practised speed, and are invited to try a few rows yourself.",
               "After lunch at a local restaurant, the afternoon moves from clay and bamboo to paper. At Thanh Tien, a village with a tradition of several centuries, families make paper flowers by hand, cutting, dyeing and layering the sheets into lotus blossoms and other flowers that decorate ancestral altars and festivals, especially around Tet. You can watch the petals take shape and make a flower to take home. The day ends at Sinh village, known for its woodblock folk prints, where carved wooden blocks are inked and pressed onto paper to create bold, colourful images traditionally made for worship and festive offerings."],
         photos=[("wm_phuoc_tich_house.jpg", "Old garden house, Phuoc Tich"), (26, "Bamboo craft"), (25, "Paper flowers, Thanh Tien")]),
    dict(n=8, stay="Hoi An", title="Hue – Hoi An", meals="BL", night="Hotel in Hoi An",
         text=["After breakfast you check out and set off by private car for Hoi An, a drive of about three and a half to four hours including stops. The route crosses the Hai Van Pass, where the road climbs between mountains and sea, with photo stops along the way, and lunch is taken at a restaurant en route. You arrive in Hoi An and check in to your hotel, and the rest of the day is free to relax, swim or wander the old town at your own pace."],
         photos=[(28, "Hai Van Pass"), (29, "Hoi An riverside at dusk"), (30, "Hoi An from above")]),
    dict(n=9, stay="Hoi An", title="Hoi An Walking Tour – Cam Kim Village", meals="BL", night="Hotel in Hoi An",
         text=["Your morning begins on foot in Hoi An's old town at the Japanese Covered Bridge, the town's emblem, built by Japanese merchants to link their quarter with the Chinese one. A short walk away, the Fujian Assembly Hall is dedicated to Thien Hau, the goddess who protects sailors, and Tan Ky Old House is a merchant home passed down through generations. The walk ends at Hoi An Market, where fruit, herbs, flowers and food stalls show the daily rhythm of local life.",
               "After lunch at a local restaurant, you cross the Thu Bon River to Cam Kim, a quiet island village where everyday life and traditional crafts go hand in hand. You begin in Kim Bong, the island's centuries-old woodworking village, whose carpenters built many of Hoi An's old houses, and visit a traditional shipyard where wooden boats are still built plank by plank. Next is a Mi Quang workshop, where rice is soaked, ground into batter and steamed into thin sheets for the region's signature noodle dish. At the mat workshop, weavers dry sedge and weave it on a loom into sleeping mats, and you can try a few rows yourself. At the wine workshop, a local family shows how rice is cooked, fermented and distilled into rice wine, followed by a tasting. Your last stop is the Whale Temple (Bon Van Duy Vinh), shaped like a fishing boat facing the sea and dedicated to the whale that fishermen revere as a protector, before you return to Hoi An for a free evening."],
         photos=[(31, "Japanese Covered Bridge"), (32, "Hoi An Market"), ("wm_kim_bong_carver.jpg", "Wood carver, Kim Bong village")]),
    dict(n=10, stay="Hoi An", title="Cooking Class, Lantern Making & Cycling to Tra Que", meals="BL", night="Hotel in Hoi An",
         text=["Your morning begins around 8:15 am followed by a guided walk through Hoi An's colourful central market, where you meet local sellers and learn about the ingredients you will cook with. You then board a boat for a leisurely 25-minute cruise along the Hoi An River to the cooking school. After a stroll through its herb garden, a two-hour hands-on class begins, in which the chefs demonstrate each dish and you then prepare it yourself. You make rice paper from scratch, roll fresh shrimp rice paper rolls, cook crispy Hoi An pancakes and Quang Nam-style fresh noodles with chicken, and finish with a little food carving. Afterwards you sit down to a lunch of everything you have cooked.",
               "In the afternoon you visit a lantern workshop, where a local artisan shows how the lanterns that light up Hoi An's old town are made. You see how a bamboo frame is shaped, then stretch and glue brightly coloured silk over it, and you make a lantern of your own to take home as a souvenir.",
               "You then set off by bicycle for Tra Que, riding along quiet country lanes and past green rice paddies, with local farmers and water buffalo for company. Tra Que is a small village renowned for its organic vegetable and herb gardens, which supply many of the fresh herbs used in Hoi An's cooking. You walk among the neat garden beds, learn how the villagers grow their produce with natural fertiliser, and see the herbs you used in the morning growing in the soil. You return to your hotel for a free evening."],
         photos=[(34, "Cooking class"), (35, "Making a silk lantern"), (36, "Tra Que vegetable village")]),
    dict(n=11, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Ho Chi Minh City by Flight", meals="BD", night="Hotel in Ho Chi Minh City",
         text=["After breakfast you check out and drive about 45 minutes from Hoi An to Da Nang Airport for your flight to Ho Chi Minh City. Your guide meets you on arrival and takes you to your hotel, where you have time to rest.",
               "In the early evening, set off on a street food tour, riding as a passenger on a vintage Vespa with a local driver-guide. You ride through the city's busy streets and local districts, stopping at several places to enjoy street food and local specialities, with your guide sharing stories about the dishes and southern culture along the way. There are photo stops at a viewpoint and a city landmark, and a chance to watch Saigon's nightlife unfold around you. Food, dessert and drinks are included, so dinner is covered along the way."],
         photos=[(37, "Saigon street food"), (38, "Saigon by night"), (39, "Saigon skyline")]),
    dict(n=12, stay="Ho Chi Minh City", title="Cu Chi Tunnels – Ho Chi Minh City Half-Day City Tour", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["The morning takes you about one and a half to two hours north-west of the city to the Cu Chi Tunnels. This vast underground network, stretching for more than 200 kilometres, was dug by local villagers, first during the resistance against the French and then expanded during the Vietnam War, when it served as a hidden world of living quarters, kitchens, hospitals and command rooms. You explore the hidden entrances and camouflaged air vents, learn how people lived and fought underground, and can crawl through a section of tunnel widened for visitors. Lunch at a local restaurant.",
               "In the afternoon you tour the heart of Ho Chi Minh City, where French colonial architecture sits alongside reminders of the war. You begin at the Independence Palace, the former presidential palace of South Vietnam, preserved much as it was on 30 April 1975, when the war ended here. Nearby is the Notre Dame Cathedral of Saigon, a red-brick cathedral with twin bell towers, built by the French in the late 19th century with materials brought from France (exterior visit, subject to restoration progress). Opposite it stands the Central Post Office, a grand colonial-era building with a vaulted hall, often credited to Gustave Eiffel and still in use today. The tour ends at the War Remnants Museum, a moving collection of photographs, documents and military equipment that records the human cost of the Vietnam War."],
         photos=[("wm_cu_chi_entry.jpg", "Hidden entrance, Cu Chi Tunnels"), (41, "Independence Palace"), (42, "Notre Dame Cathedral")]),
    dict(n=13, stay="Vinh Long", title="Ho Chi Minh City – Vinh Long – Ut Trinh Homestay", meals="BLD", night="Homestay in Vinh Long",
         text=["After breakfast you check out and drive about three to three and a half hours from Ho Chi Minh City to Vinh Long. At the Vinh Long tourist pier, a private boat takes you across to Ut Trinh Homestay on An Binh island at no extra charge. After lunch and check-in there is time to rest, and the afternoon offers a choice of optional activities, each at an additional cost: picking sam leaves and pressing them into grass jelly, picking jackfruit leaves to make steamed jackfruit-leaf cakes, cycling around the village past orchards and local homes, a sunset boat trip on the Co Chien River with afternoon tea, or a motorboat ride out to a floating fishing raft. In the evening you can cook banh xeo, savoury pancakes, in the homestay kitchen, followed by dinner and an overnight stay at the homestay."],
         photos=[(43, "Ut Trinh Homestay garden"), ("wm_banh_xeo.jpg", "Banh xeo, savoury pancake"), (45, "Life on the Mekong")]),
    dict(n=14, stay="Vinh Long", title="Vinh Long – Ho Chi Minh City Departure", meals="BL", night=None,
         text=["After breakfast at the homestay and check-out, you board the boat to explore the “Red Kingdom,” stopping first to learn about Vinh Long's red clay pottery. The boat continues downstream on the Co Chien River to the Thay Cai canal, known for its hundred-year-old brick and tile kilns, where you see rows of kiln chimneys, some still smoking, and then cycle along a village road with time for photos. Lunch is served on board as the boat passes the My An canal, Hoa Tinh creek and Long Ho creek. In the afternoon you disembark at the Vinh Long pier and transfer to Ho Chi Minh City, arriving in time for your onward flight."],
         photos=[(44, "Kilns along the river"), ("wm_mang_thit_kilns.jpg", "Brick kilns of the “Red Kingdom”"), ("wm_vinh_long_kiln.jpg", "A working kiln, Vinh Long")]),
]

GROUPS = ["2", "3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [1695, 972, 810, 792, 742, 708, 699], 258),
               ("Premium 4★", [1835, 1112, 950, 932, 882, 848, 838], 383),
               ("Deluxe 5★", [2381, 1659, 1497, 1479, 1431, 1397, 1388], 941)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [1679, 957, 795, 776, 728, 692, 683], 246),
               ("Premium 4★", [1790, 1068, 905, 887, 837, 803, 794], 345),
               ("Deluxe 5★", [2288, 1566, 1405, 1387, 1338, 1305, 1295], 852)]),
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
    ("Lan Ha Bay cruise", 1, [("Verdure Lotus Classic", "Deluxe", "www.verdurelotuscruises.com"),
                              ("Halora Kairos Cruise", "Junior Suite", "www.halorakairoscruise.com"),
                              ("Indochine Grand Lan Ha Bay", "Junior Suite", "www.indochinasails.com")]),
    ("Hue", 3, [("Asia Hotel Hue", "Deluxe", "www.asiahotel.com.vn"),
                ("Thanh Lich Royal Boutique Hotel", "Premium Deluxe", "www.thanhlichhotel.com.vn"),
                ("Azerai La Residence Hotel & Spa", "Superior", "www.la-residence-hue.com")]),
    ("Hoi An", 3, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 2, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
    ("Vinh Long", 1, [("Ut Trinh Homestay", "Same homestay for all categories", "")] * 3),
]

PHOTO_CREDITS = [
    "Long Bien Bridge by Quangpraha (CC0)",
    "Truong Tien Bridge by Lưu Ly (public domain)",
    "Phuoc Tich house by Duy Nguyen (CC BY-SA 3.0)",
    "Kim Bong wood carver by Dragfyre (CC BY-SA 3.0)",
    "Cu Chi tunnel entrance by Thomas Schoch (CC BY-SA 3.0)",
    "Banh xeo by pelican from Tokyo (CC BY-SA 2.0)",
    "Mang Thit kilns by Tuong Lam Photos (CC0)",
    "Vinh Long kiln by Trantuonglam (CC BY-SA 4.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
