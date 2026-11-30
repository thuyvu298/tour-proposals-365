# All tour content, taken from "Vietnam - Family Fun in 12 days" (original .docx).
# Edit this file to change content; layout lives in kit/build.py.

TOUR = {
    "title_small": "Vietnam",
    "title_big": "Family Fun",
    "duration": "12 days / 11 nights",
    "route": ["Hanoi", "Ninh Binh", "Hoi An", "Ho Chi Minh City", "Vinh Long"],
    "style": "Private tour",
    "group": "3–15 travellers",
    "currency": "GBP, net per person",
    "file": "Vietnam-Family-Fun-12D11N",
    "theme": "Family Adventure",
    "hero": 1, "strip": [11, 19, 36], "map": "img6.png",
    "stats": [("12", "days / 11 nights"), ("5", "destinations"), ("2", "domestic flights"), ("3", "boat adventures")],
    "intro": (
        "A hands-on family journey from north to south. Cook together in Hanoi, ride a cyclo through the Old Quarter, "
        "glide by sampan through Trang An, spin in a basket boat and make your own lantern in Hoi An, "
        "reach the Cu Chi Tunnels by speedboat and spend a night with a local family in the Mekong Delta."
    ),
}

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Hands-on Hanoi", "Family cooking class, cyclo ride through the Old Quarter, water puppets and Trang Tien ice cream", "Day 2", 10),
    ("Culture made fun", "Ho Chi Minh Complex and the Museum of Ethnology, home to Vietnam's 54 ethnic groups", "Day 3", 15),
    ("Trang An by boat & bike", "Sampan ride through caves and karsts, then a gentle countryside cycle", "Day 4", 17),
    ("Hoi An village life", "Basket boats, Tra Que farm village, lantern making and a herb garden experience", "Days 6–7", 24),
    ("Cu Chi by speedboat", "Cruise the Saigon River to the famous underground tunnels", "Day 9", 32),
    ("Mekong homestay", "A night with the Ut Trinh family among orchards and canals", "Day 10", 34),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 4, "1–4"),
    ("Hoi An", 3, "5–7"),
    ("Ho Chi Minh City", 2, "8–9"),
    ("Vinh Long", 1, "10"),
    ("Ho Chi Minh City (return)", 1, "11"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (4, "Hanoi ⇄ Trang An (Ninh Binh)", "~95 km each way", "~2 h each way", "Private car, expressway"),
    (5, "Hanoi city centre → Noi Bai Airport", "~30 km", "45 min", "Private car"),
    (5, "Hanoi (HAN) → Da Nang (DAD)", "~630 km", "~1 h 20 min", "Domestic flight*"),
    (5, "Da Nang Airport → Hoi An", "~30 km", "45 min", "Private car"),
    (8, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (8, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (8, "Tan Son Nhat Airport → city centre", "~8 km", "~30 min", "Private car"),
    (9, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~60 km each way", "~1 h 30 min each way", "Speedboat on the Saigon River"),
    (10, "Ho Chi Minh City → Vinh Long", "~135 km", "~3 h", "Private car"),
    (11, "Vinh Long → Ho Chi Minh City", "~135 km", "~3 h", "Private car"),
    (12, "Hotel → Tan Son Nhat Airport", "~8 km", "~30 min", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic, river conditions and flight schedules. "
             "* Domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="", night="Hotel in Hanoi",
         text=["Upon arrival at Noi Bai International Airport, meet your local driver and transfer to your hotel in the city centre. The remainder of the day is free to relax after your journey or explore the surrounding neighbourhood at your own pace."],
         photos=[(7, "The Huc Bridge to Ngoc Son Temple"), (8, "Turtle Tower, Hoan Kiem Lake"), (9, "Tran Quoc Pagoda at sunset")]),
    dict(n=2, stay="Hanoi", title="Hanoi – Vietnamese Cooking Class & City Adventure by Cyclo", meals="BL", night="Hotel in Hanoi",
         text=["Get ready for a fun introduction to Vietnamese food! Start the day with a hands-on cooking class, where the whole family can discover local ingredients, learn simple cooking techniques and try their hand at preparing some traditional Vietnamese dishes. It's a great opportunity for children to get involved in the kitchen and enjoy the food they've made themselves.",
               "In the afternoon, hop aboard a traditional cyclo for a leisurely one-hour ride through Hanoi's lively Old Quarter, taking in the colourful streets and everyday city life. Continue with a water puppet show, a fascinating traditional performance featuring wooden puppets dancing across the water to the sound of live music. Before heading back, stop at Trang Tien Ice Cream, a local favourite, for a refreshing treat!"],
         photos=[(10, "Cyclo ride, Old Quarter"), (11, "Water puppet show"), (12, "Family cooking class")]),
    dict(n=3, stay="Hanoi", title="Hanoi – History and Culture", meals="BL", night="Hotel in Hanoi",
         text=["Today, explore Hanoi through a combination of history, culture and fun discoveries. Begin at the Ho Chi Minh Complex, where the family can visit the peaceful gardens, Ho Chi Minh's Stilt House and the One Pillar Pagoda. Learn about the life of Vietnam's beloved leader while discovering some of the country's important historical landmarks.",
               "After lunch, head to the Vietnam Museum of Ethnology, an engaging place for both adults and children to discover the cultural diversity of Vietnam's 54 ethnic groups. Explore colourful traditional costumes, everyday objects and the impressive outdoor collection of traditional houses. Children can get a closer look at how different communities live and learn about their customs and traditions."],
         photos=[(13, "One Pillar Pagoda"), (14, "Ho Chi Minh's Stilt House"), (15, "Traditional house, Museum of Ethnology")]),
    dict(n=4, stay="Hanoi", title="Hanoi – Trang An – Countryside Cycling – Hanoi", meals="BL", night="Hotel in Hanoi",
         text=["Leave the city behind and head to Trang An, a beautiful landscape of limestone mountains, winding rivers and lush green valleys. Upon arrival, board a traditional sampan boat and enjoy a relaxing journey through the waterways, passing beneath natural caves and discovering hidden temples along the way. Keep an eye out for local wildlife and enjoy the spectacular scenery surrounding you.",
               "After lunch at a local restaurant, get on your bicycles for a gentle ride through the countryside. Follow quiet village paths, passing green rice fields, small farms and traditional homes. It's a wonderful opportunity for the family to enjoy the fresh air and experience rural Vietnamese life at a slower pace.",
               "In the afternoon, return to Hanoi by private vehicle."],
         photos=[(16, "Sampans between the karsts"), (17, "Rowing beneath a cave, Trang An"), (18, "Cycling through the rice fields")]),
    dict(n=5, stay="Hoi An", title="Hanoi – Da Nang by Flight – Hoi An", meals="B", night="Hotel in Hoi An",
         text=["After breakfast, transfer to the airport for your flight to Da Nang. Upon arrival, meet your driver and continue to Hoi An, a charming town known for its colourful lanterns, old merchant houses and peaceful riverside setting.",
               "Check in to your hotel and enjoy some free time with the family. Take a refreshing swim, relax by the pool or enjoy a gentle walk around the neighbourhood."],
         photos=[(19, "Hoi An riverside at dusk"), (20, "Old Town rooftops"), (21, "Silk lanterns")]),
    dict(n=6, stay="Hoi An", title="Hoi An – Basket Boat – Tra Que Village & Cycling to the Rice Fields – Lantern Making", meals="BL", night="Hotel in Hoi An",
         text=["Start the day with an exciting basket boat adventure at Cam Thanh Coconut Village. Climb aboard a traditional round bamboo boat and glide through the narrow waterways surrounded by lush nipa palm trees. Watch local boatmen demonstrate their rowing skills and traditional fishing techniques, making this a fun experience for both children and adults.",
               "Continue to Tra Que Vegetable Village, where the family can discover how local farmers grow their fresh herbs and vegetables using traditional methods. Enjoy a delicious lunch featuring fresh local ingredients and regional specialties.",
               "In the afternoon, hop on bicycles for a leisurely ride from Tra Que through the surrounding countryside, passing rice fields and quiet village lanes. End the day with a lantern-making workshop, where everyone can get creative and make their own colourful Hoi An lantern to take home as a special souvenir."],
         photos=[(22, "Basket boats, Cam Thanh"), (23, "Farmer at Tra Que Village"), (24, "Lantern-making workshop")]),
    dict(n=7, stay="Hoi An", title="Hoi An – Connecting with Herbs", meals="BL", night="Hotel in Hoi An",
         text=["Enjoy a hands-on family experience, where children and adults can discover the fascinating world of Vietnamese herbs. Explore the garden, learn to recognise different herbs through their colours and aromas, and discover how they are used in everyday cooking and traditional remedies.",
               "Through fun and interactive activities, the family will have the opportunity to connect with nature, learn about local ingredients and experience a different side of Vietnamese daily life.",
               "Enjoy a fresh local lunch before returning to the hotel. The afternoon is free for the family to relax, swim or explore Hoi An at their own pace."],
         photos=[(25, "Planting in the herb garden"), ("wm_vietnamese-coriander.jpg", "Vietnamese coriander (rau răm)"), (27, "Herb and vegetable gardens")]),
    dict(n=8, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Ho Chi Minh City", meals="B", night="Hotel in Ho Chi Minh City",
         text=["Enjoy a relaxed morning in Hoi An before transferring to Da Nang Airport for your flight to Ho Chi Minh City.",
               "Upon arrival, meet your driver and transfer to the hotel. The rest of the day is free to recharge after the journey or venture out to discover the city's lively streets, colourful shops and local food scene."],
         photos=[(28, "Saigon skyline at sunset"), (29, "Ben Thanh Market"), (30, "Saigon Central Post Office")]),
    dict(n=9, stay="Ho Chi Minh City", title="Cu Chi Tunnels by Speedboat", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Today, embark on an exciting journey to the Cu Chi Tunnels by speedboat! Leave the city behind and cruise along the Saigon River, passing riverside neighbourhoods and green countryside along the way.",
               "Upon arrival, explore the remarkable underground tunnel network that played an important role during the Vietnam War. Accompanied by your guide, discover how people lived, worked and survived underground, and learn about the clever ways the tunnels were constructed. Children can gain a better understanding of this important chapter in Vietnamese history through stories and interesting demonstrations.",
               "After the visit, return to Ho Chi Minh City by speedboat and enjoy lunch before heading back to the hotel."],
         photos=[(31, "Hidden tunnel entrance"), (32, "Tunnel demonstration"), (33, "Shelter in the Cu Chi forest")]),
    dict(n=10, stay="Vinh Long", title="Ho Chi Minh City – Mekong Delta – Ut Trinh Homestay", meals="BLD", night="Homestay in Vinh Long",
         text=["Today, leave the bustling city behind and travel to Vinh Long, in the heart of the Mekong Delta. As you journey south, watch the scenery change from busy urban streets to peaceful countryside, with green orchards, winding canals and traditional riverside homes.",
               "Arrive at Ut Trinh Homestay, a welcoming family-run home surrounded by the lush landscape of the Mekong Delta. Enjoy a home-cooked lunch featuring local specialties and spend time getting to know your hosts.",
               "This is a lovely opportunity for children to experience a different way of life, discover the warmth of Vietnamese family hospitality and enjoy the peaceful atmosphere of the countryside.",
               "In the evening, sit down to a home-cooked dinner with your host family at the homestay."],
         photos=[(34, "Ut Trinh Homestay"), (35, "Banh Xeo, a Mekong favourite"), (36, "Rowing along a palm-lined canal")]),
    dict(n=11, stay="Ho Chi Minh City (return)", title="Vinh Long – Ho Chi Minh City", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Enjoy breakfast with your hosts and take in the peaceful surroundings of the Mekong Delta. Spend a little more time enjoying the countryside before saying goodbye to your local hosts and travelling back to Ho Chi Minh City.",
               "Stop for lunch along the way and arrive in the city in the afternoon. Check in to your hotel and enjoy the rest of the day at leisure, perhaps with a family swim or a relaxed evening exploring the city."],
         photos=[(37, "Mekong islands from above"), ("wm_an-binh-lane.jpg", "Village lane on An Binh Island"), ("wm_my-thuan-bridge.jpg", "My Thuan Bridge over the Mekong")]),
    dict(n=12, stay="Ho Chi Minh City (return)", title="Ho Chi Minh City – Departure", meals="B", night=None,
         text=["Enjoy your final breakfast in Vietnam before checking out. At the scheduled time, meet your driver for a private transfer to Tan Son Nhat International Airport for your departure flight.",
               "Take home wonderful memories of family adventures, new discoveries and special moments shared together in Vietnam."],
         photos=[]),
]

GROUPS = ["3–4", "5–6", "7–8", "9–10", "11–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("First Class 3★", [795, 676, 660, 620, 604, 591], 305),
               ("Premium 4★", [959, 841, 824, 784, 768, 756], 456),
               ("Deluxe 5★", [1256, 1138, 1121, 1083, 1067, 1055], 763)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027",
         rows=[("First Class 3★", [758, 641, 623, 584, 568, 555], 270),
               ("Premium 4★", [846, 728, 710, 671, 655, 643], 346),
               ("Deluxe 5★", [1106, 990, 973, 934, 919, 906], 615)]),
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
    ("Hoi An", 3, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 3, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window (Queen-bed, Twin-bed)", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
    ("Vinh Long", 1, [("Ut Trinh Homestay", "Same homestay for all categories", "")] * 3),
]

PHOTO_CREDITS = [
    "Vietnamese coriander by Mokkie (CC BY-SA 3.0)",
    "An Binh Island lane by Milei.vencel (CC BY-SA 3.0)",
    "My Thuan Bridge by Bùi Thụy Đào Nguyên (CC BY-SA 3.0)",
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
