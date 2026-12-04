# All tour content, taken from "VIETNAM & CAMBODIA" (original .docx, 15 days), proofread.
# Edit this file to change content; layout lives in kit/build.py.
# Prices in the original are in USD (not GBP like the other tours), so CURRENCY_* below switch the kit to USD.

TOUR = {
    "title_small": "Vietnam &",
    "title_big": "Cambodia",
    "name": "Vietnam & Cambodia",
    "duration": "15 days / 14 nights",
    "route": ["Hanoi", "Ninh Binh", "Ha Long & Lan Ha Bay", "Da Nang", "Hoi An", "Ho Chi Minh City",
              "Mekong Delta", "Siem Reap"],
    "style": "Private tour",
    "group": "1–15 travellers",
    "currency": "USD, net per person",
    "file": "Vietnam-and-Cambodia-15D14N",
    "theme": "Vietnam & Cambodia Highlights",
    "hero": "t24.jpg", "strip": ["d17.jpg", "t29.jpg", "t18.jpg"], "map": "route_map.png",
    "stats": [("15", "days / 14 nights"), ("2", "countries"), ("8", "destinations"),
              ("3", "flights (1 international)")],
    "intro": (
        "From Hanoi's Old Quarter to the temples of Angkor in fifteen days. Ride a cyclo and a vintage motorbike "
        "through Hanoi, glide by sampan through Tam Coc, spend a night on Ha Long and Lan Ha Bay, cross the Golden "
        "Bridge at Ba Na Hills, discover Hoi An's countryside and My Son, then finish among the Mekong canals, "
        "the Cu Chi Tunnels and the great temples of Cambodia."
    ),
}

CURRENCY_SYMBOL = "$"
CURRENCY_CODE = "USD"
PRICE_NOTE = ("All rates are <b>net in USD per person</b>, sharing a double or twin room. "
              "Single supplement applies per person in a single room.")

# Trip highlights for the "at a glance" page: title, text, day(s), photo.
HIGHLIGHTS = [
    ("Hanoi by cyclo & motorbike", "Old Quarter cyclo ride, then a vintage motorbike evening with dinner in a local home and the Flag Ceremony", "Day 2", "f10.jpg"),
    ("Ninh Binh's karst country", "Hoa Lu ancient capital, a sampan through Tam Coc and the view from Mua Cave", "Day 3", "t18.jpg"),
    ("Night on the bay", "Overnight cruise through Ha Long and Lan Ha Bay, with kayaking at Tra Bau", "Days 4–5", "t20.jpg"),
    ("Hoi An countryside", "Basket boats at Cam Thanh, Tra Que gardens, a cooking class and a lantern boat ride", "Day 8", "f22.jpg"),
    ("My Son & Vietnamese coffee", "Cham temple ruins with a traditional dance, then a coffee-making class", "Day 9", "d49.jpg"),
    ("Temples of Angkor", "Bayon's stone faces, Ta Prohm's tree roots and Angkor Wat, with an Apsara dinner", "Day 14", "d18.jpg"),
]

# Destinations in route order: name, nights, days covered.
STAYS = [
    ("Hanoi", 3, "1⁠–⁠3"),
    ("Lan Ha Bay", 1, "4"),
    ("Da Nang", 2, "5⁠–⁠6"),
    ("Hoi An", 4, "7⁠–⁠10"),
    ("Ho Chi Minh City", 2, "11⁠–⁠12"),
    ("Siem Reap", 2, "13⁠–⁠14"),
]

# Route & transfers. Distances/times are INDICATIVE (not in the original file) - verify before sending.
LEGS = [
    (1, "Noi Bai Airport → Hanoi city centre", "~30 km", "45 min", "Private car"),
    (3, "Hanoi ⇄ Ninh Binh (Hoa Lu, Tam Coc, Mua Cave)", "~100 km each way", "~2 h each way", "Private car, expressway"),
    (4, "Hanoi → Tuan Chau Marina (Ha Long)", "~170 km", "~2 h 30 min", "Private car, expressway"),
    (5, "Tuan Chau Marina → Noi Bai Airport (Hanoi)", "~170 km", "~2 h 30 min", "Private car"),
    (5, "Hanoi (HAN) → Da Nang (DAD)", "~630 km", "~1 h 20 min", "Domestic flight*"),
    (5, "Da Nang Airport → hotel", "~5 km", "~15 min", "Private car"),
    (7, "Da Nang → Ba Na Hills cable car station", "~30 km", "~45 min", "Private car, then cable car"),
    (7, "Ba Na Hills → Hoi An", "~55 km", "~1 h 15 min", "Private car"),
    (9, "Hoi An ⇄ My Son Sanctuary", "~40 km each way", "~1 h each way", "Private car"),
    (11, "Hoi An → Da Nang Airport", "~30 km", "45 min", "Private car"),
    (11, "Da Nang (DAD) → Ho Chi Minh City (SGN)", "~610 km", "~1 h 25 min", "Domestic flight*"),
    (12, "Ho Chi Minh City ⇄ My Tho (Mekong Delta)", "~70 km each way", "~1 h 45 min each way", "Private car, then boat"),
    (13, "Ho Chi Minh City ⇄ Cu Chi Tunnels", "~70 km each way", "1 h 30 min – 2 h each way", "Private car"),
    (13, "Ho Chi Minh City (SGN) → Siem Reap (SAI)", "~400 km", "~1 h", "International flight*"),
    (13, "Siem Reap Angkor Airport → Siem Reap town", "~50 km", "~1 h", "Private car"),
    (15, "Siem Reap ⇄ Tonle Sap boat pier", "~15 km each way", "~30 min each way", "Private car, then boat"),
    (15, "Siem Reap town → Siem Reap Angkor Airport", "~50 km", "~1 h", "Private car"),
]
LEGS_NOTE = ("Distances and times are indicative and depend on traffic and flight schedules. "
             "* International and domestic flights are not included in the land package and can be booked on request.")

# Days. meals codes: B, L, D, Br.  photos: (image file, caption)
DAYS = [
    dict(n=1, stay="Hanoi", title="Hanoi Arrival", meals="D", night="Hotel in Hanoi",
         text=["Upon arrival at Noi Bai International Airport, meet your local guide and driver, then transfer to the hotel. Check in and relax after your flight. In the evening, enjoy a welcome dinner at a local restaurant, offering your first taste of Vietnamese cuisine."],
         photos=[("f7.jpg", "The Huc Bridge, Hoan Kiem Lake")]),
    dict(n=2, stay="Hanoi", title="Hanoi City Tour, Cyclo Ride & Vintage Motorbike Experience", meals="BLD", night="Hotel in Hanoi",
         text=["Explore Hanoi's rich history and cultural heritage, beginning with the Ho Chi Minh Complex, an important historical site dedicated to Vietnam's beloved leader, including the iconic One Pillar Pagoda. Continue to the Temple of Literature, Vietnam's first national university and a beautiful symbol of the country's long-standing respect for education. At the Vietnam Museum of Ethnology, discover the diverse traditions and lifestyles of Vietnam's 54 ethnic groups. Later, visit Tran Quoc Pagoda, one of Hanoi's oldest Buddhist temples, peacefully situated on a small island in West Lake.",
               "In the afternoon, enjoy a traditional cyclo ride through the Old Quarter, passing narrow streets, historic shop houses and lively local markets.",
               "As evening falls, embark on a vintage motorbike tour to discover Hanoi's vibrant streets and hidden neighbourhoods. Enjoy dinner with a local family for an authentic glimpse into Vietnamese daily life, before witnessing the solemn Flag Ceremony at Ba Dinh Square."],
         photos=[("t13.jpg", "Khue Van Cac, Temple of Literature"), ("f9.jpg", "Tran Quoc Pagoda, West Lake"), ("f10.jpg", "Cyclo ride, Old Quarter")]),
    dict(n=3, stay="Hanoi", title="Hanoi – Hoa Lu – Tam Coc – Mua Cave – Hanoi", meals="BL", night="Hotel in Hanoi",
         text=["Leave the busy streets of Hanoi behind and journey to Ninh Binh, a beautiful countryside of towering limestone mountains, winding rivers and lush rice fields.",
               "Visit Hoa Lu Ancient Capital, the former seat of Vietnam's early dynasties, before enjoying a traditional sampan boat ride through the scenic waterways of Tam Coc, often known as “Ha Long Bay on land”.",
               "Continue to Mua Cave and climb to its famous viewpoint for breathtaking panoramic views over the river valley and surrounding limestone karsts. In the late afternoon, return to Hanoi."],
         photos=[("t16.jpg", "Hoa Lu ancient capital"), ("t18.jpg", "Sampan ride, Tam Coc")]),
    dict(n=4, stay="Lan Ha Bay", title="Hanoi – Ha Long Bay – Lan Ha Bay – Tra Bau – Overnight on Cruise", meals="BLD", night="Peony Cruise",
         text=["Depart Hanoi for Tuan Chau Marina after breakfast, where your overnight cruise through the breathtaking landscapes of Ha Long Bay and Lan Ha Bay begins.",
               "Board the cruise, enjoy a welcome drink and settle into your cabin. Savour lunch onboard while cruising past magnificent limestone karsts and iconic islets.",
               "In the afternoon, explore the tranquil waters of Tra Bau by kayak, surrounded by dramatic limestone cliffs and hidden lagoons. Return to the cruise to relax and enjoy a sunset party on the sundeck, followed by a Vietnamese cooking demonstration.",
               "As evening falls, indulge in a delicious dinner onboard. Spend the rest of the evening at leisure, perhaps trying squid fishing or simply enjoying the peaceful atmosphere of the bay under the stars."],
         photos=[("t19.jpg", "Cruising among the karsts"), ("t20.jpg", "Kayaking on emerald water"), ("t21.jpg", "Limestone islets of the bay")]),
    dict(n=5, stay="Da Nang", title="Lan Ha Bay – Ha Long Bay – Hanoi – Flight to Da Nang", meals="B,Br", night="Hotel in Da Nang",
         text=["Wake up to the peaceful beauty of the bay and start the morning with a refreshing Tai Chi session on the sundeck as the first rays of sunlight illuminate the surrounding limestone islands.",
               "After a light breakfast, visit Thien Cung Cave, one of Ha Long Bay's most impressive natural caves, renowned for its spectacular stalactites and stalagmites formed over millions of years.",
               "Return to the cruise, check out of your cabin and enjoy a farewell brunch onboard while sailing back towards Tuan Chau Marina. After disembarking at the harbour, transfer back to Hanoi (about 2 h 30 min) and on to Noi Bai International Airport for your flight to Da Nang.",
               "Upon arrival in Da Nang, meet your local driver and transfer to the hotel for check-in."],
         photos=[("d41.jpg", "Sailing among the karsts"), ("t24.jpg", "Junks on the bay")]),
    dict(n=6, stay="Da Nang", title="Da Nang City Tour – Marble Mountains", meals="BL", night="Hotel in Da Nang",
         text=["Discover the charm of Da Nang, a coastal city where natural beauty, spiritual heritage and modern life come together. Begin at the Marble Mountains, a cluster of five limestone hills featuring ancient pagodas, sacred caves and panoramic views of the surrounding coastline. Continue to Linh Ung Pagoda on Son Tra Peninsula, home to the impressive Lady Buddha statue overlooking the sea and offering a peaceful retreat from the city.",
               "Later, explore Da Nang's vibrant urban life with a visit to Dragon Bridge, an iconic symbol of the city spanning the Han River, and Han Market, a lively traditional market where local specialities, handicrafts and everyday Vietnamese life come together."],
         photos=[]),
    dict(n=7, stay="Hoi An", title="Da Nang – Ba Na Hills – Hoi An", meals="BL", night="Hotel in Hoi An",
         text=["Leave the coastal city behind and head into the mountains to discover Ba Na Hills, a spectacular hilltop resort known for its cool climate and scenic landscapes. Take a scenic cable car ride through the clouds to the famous Golden Bridge, an architectural landmark seemingly held aloft by two giant stone hands, offering breathtaking views of the surrounding mountains.",
               "Continue to the charming French Village, inspired by classic European architecture, and enjoy the attractions at Fantasy Park, an indoor entertainment complex with activities for all ages. In the afternoon, descend by cable car and transfer to Hoi An, a charming riverside town renowned for its preserved heritage and timeless atmosphere."],
         photos=[]),
    dict(n=8, stay="Hoi An", title="Hoi An Countryside & Ancient Town Experience", meals="BL", night="Hotel in Hoi An",
         text=["Step beyond Hoi An's historic streets and discover the quieter rhythms of its surrounding countryside. Begin at Tra Que Vegetable Village, where local farmers introduce traditional organic farming methods and invite you to experience daily life in the gardens.",
               "Continue to Cam Thanh Coconut Village, a peaceful water coconut forest where you can enjoy a traditional round basket boat ride through narrow waterways shaded by lush palms. Later, join a hands-on Vietnamese cooking class, learning to prepare local specialities before enjoying your creations for lunch.",
               "In the afternoon, explore Hoi An Ancient Town, a UNESCO World Heritage Site celebrated for its well-preserved merchant houses, Chinese assembly halls and charming streets reflecting centuries of cultural exchange. As evening falls, enjoy a traditional lantern boat ride along the Hoai River, where the glowing lanterns create one of Hoi An's most enchanting scenes."],
         photos=[("f23.jpg", "Farmer at Tra Que Village"), ("f22.jpg", "Basket boats, Cam Thanh"), ("t29.jpg", "Lantern-lit Hoi An")]),
    dict(n=9, stay="Hoi An", title="Hoi An – My Son Sanctuary – Coffee-Making Class", meals="BL", night="Hotel in Hoi An",
         text=["Travel back in time with a visit to My Son Sanctuary, a UNESCO World Heritage Site and once the spiritual centre of the ancient Champa Kingdom. Nestled in a lush valley surrounded by mountains, this remarkable complex features centuries-old brick temples and towers dedicated to Hindu deities. Explore the atmospheric ruins and enjoy a traditional Cham dance performance, offering a glimpse into the artistic heritage of the Cham civilisation.",
               "Returning to Hoi An, take a break from sightseeing and discover another part of Vietnamese culture through a coffee-making class. Learn about local coffee beans, traditional brewing techniques and the stories behind Vietnam's distinctive coffee culture."],
         photos=[("d49.jpg", "My Son Sanctuary"), ("t40.jpg", "Vietnamese drip coffee")]),
    dict(n=10, stay="Hoi An", title="Hoi An at Leisure", meals="B", night="Hotel in Hoi An",
         text=["Enjoy a day entirely at your own pace in the charming town of Hoi An. Whether relaxing by the pool, unwinding on the nearby beach or wandering through the lantern-lit streets, the day is yours to enjoy. You may also explore the town's independent boutiques, art galleries and inviting cafés, discovering the little details that make Hoi An so special."],
         photos=[("f19.jpg", "Hoi An riverside at dusk"), ("d50.jpg", "Japanese Covered Bridge"), ("f21.jpg", "Silk lanterns")]),
    dict(n=11, stay="Ho Chi Minh City", title="Hoi An – Da Nang – Flight to Ho Chi Minh City", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Bid farewell to Central Vietnam and transfer to Da Nang Airport for your flight to Ho Chi Minh City, Vietnam's dynamic southern metropolis. Upon arrival, meet your local guide and enjoy lunch at a local restaurant before beginning your city exploration.",
               "Visit the Independence Palace, a landmark closely associated with the final chapter of the Vietnam War, where important historical events unfolded in 1975. Continue to the Central Post Office, an architectural gem from the French colonial period, admired for its elegant façade and historic interior. End the day at Ben Thanh Market, one of the city's most recognisable landmarks, where colourful stalls offer everything from local delicacies to traditional handicrafts."],
         photos=[("d55.jpg", "Independence Palace"), ("saigon_post_office.jpg", "Saigon Central Post Office"), ("d54.jpg", "Ben Thanh Market")]),
    dict(n=12, stay="Ho Chi Minh City", title="Ho Chi Minh City – Mekong Delta – Ho Chi Minh City", meals="BL", night="Hotel in Ho Chi Minh City",
         text=["Escape the energy of the city and journey into the lush waterways of the Mekong Delta, where life flows at a gentler pace along the river. Arrive in My Tho and board a local boat to explore the Mekong River, passing riverside villages and green islands.",
               "Visit a local fruit garden to taste seasonal tropical fruits while enjoying traditional folk music. Continue to discover the region's cottage industries, with stops for honey tea tasting and a visit to a coconut candy workshop, where you can learn about this popular local speciality. A peaceful sampan ride through narrow canals, shaded by water coconut palms, offers a closer look at the tranquil countryside. Before returning to Ho Chi Minh City, visit Vinh Trang Pagoda, a beautiful Buddhist complex blending Vietnamese, Chinese and European architectural influences."],
         photos=[("d60.jpg", "Sampan ride through a palm-lined canal"), ("d59.jpg", "Coconut candy in the making")]),
    dict(n=13, stay="Siem Reap", title="Ho Chi Minh City – Cu Chi Tunnels – Flight to Siem Reap", meals="BL", night="Hotel in Siem Reap",
         text=["Today offers a fascinating insight into Vietnam's wartime history with a journey to the Cu Chi Tunnels, an extensive underground network that played an important role during the Vietnam War. Explore sections of the tunnels and discover how local fighters lived, communicated and organised their daily activities beneath the ground.",
               "After the visit, return to Ho Chi Minh City and transfer to the airport for your flight to Siem Reap, Cambodia's gateway to the magnificent Angkor temples. Upon arrival, meet your local representative and transfer to the hotel for check-in."],
         photos=[("f32.jpg", "Hidden tunnel entrance, Cu Chi"), ("f33.jpg", "Shelter in the Cu Chi forest")]),
    dict(n=14, stay="Siem Reap", title="Siem Reap – Angkor Temples Exploration", meals="BLD", night="Hotel in Siem Reap",
         text=["Prepare for a remarkable journey into the heart of the ancient Khmer Empire as you explore the magnificent Angkor Archaeological Park, a UNESCO World Heritage Site.",
               "Begin at Angkor Thom, the former royal city, entering through its impressive South Gate before visiting Bayon Temple, famous for its mysterious smiling stone faces. Continue to Preah Khan, a sprawling temple complex known for its atmospheric corridors and intricate carvings, followed by Ta Prohm, where enormous tree roots embrace ancient stone structures, creating a captivating scene reclaimed by nature.",
               "Later, discover the magnificent Angkor Wat, the largest religious monument in the world and the masterpiece of Khmer architecture, adorned with detailed bas-reliefs and towering stone galleries.",
               "In the evening, enjoy a traditional Cambodian dinner accompanied by an Apsara dance performance, an elegant expression of Cambodia's classical arts and cultural heritage."],
         photos=[("d17.jpg", "Bayon Temple"), ("d18.jpg", "Ta Prohm"), ("d13.jpg", "Apsara dancers")]),
    dict(n=15, stay="Siem Reap", title="Siem Reap – Tonle Sap Lake – Departure", meals="B", night=None,
         text=["Before bidding farewell to Cambodia, discover another side of local life with an excursion to Tonle Sap Lake, Southeast Asia's largest freshwater lake and an essential part of Cambodian life. Take a boat trip through a traditional floating village, observing the unique way local communities adapt to the changing water levels and build their lives around the lake.",
               "After this memorable glimpse into Cambodia's river and lake culture, return to Siem Reap and transfer to the airport for your departure flight, bringing your Vietnam and Cambodia journey to a close."],
         photos=[("d19.jpg", "Floating village, Tonle Sap"), ("d20.jpg", "Rowing through the floating village"), ("d21.jpg", "Stilt houses on Tonle Sap")]),
]

GROUPS = ["1", "2", "3–4", "5–6", "7–9", "10–12", "13–15"]
PRICES = [
    dict(name="Season 1", validity="1 Nov 2026 – 30 Apr 2027 & 1 Oct – 31 Dec 2027 (except peak season)",
         rows=[("3★ hotels", [2518, 1634, 1417, 1191, 1160, 1074, 1051], 389),
               ("4★ hotels", [2741, 1859, 1640, 1415, 1383, 1298, 1275], 613),
               ("5★ hotels", [3294, 2411, 2193, 1967, 1937, 1850, 1827], 1166)]),
    dict(name="Season 2", validity="1 May – 30 Sep 2027 (except peak season)",
         rows=[("3★ hotels", [2448, 1579, 1364, 1142, 1111, 1025, 1003], 360),
               ("4★ hotels", [2635, 1765, 1551, 1329, 1298, 1212, 1189], 548),
               ("5★ hotels", [3132, 2263, 2048, 1826, 1795, 1710, 1687], 1045)]),
]

INCLUDED = [
    "Accommodation in a twin or double room with daily breakfast",
    "Meals (B = Breakfast, L = Lunch, D = Dinner) as specified in the itinerary",
    "Services of a driver and private air-conditioned vehicle during all tours and transfers",
    "Experienced English-speaking guide during all tours and transfers",
    "Entrance fees for all visits as mentioned in the itinerary",
    "2 bottles of mineral water per person per day, on days of transfer and sightseeing only",
]
EXCLUDED = [
    "International & domestic flight tickets",
    "Personal expenses such as laundry, telephone, drinks, etc. All other services not specified in the itinerary",
    "Meals, if not specified in the itinerary",
    "Visa, as per country requirements",
    "Gratuities for guides and drivers",
    "Travel insurance (we highly recommend that you purchase adequate insurance)",
    "Surcharge for public holidays (if any)",
    "Others not mentioned in the inclusions",
]

EXTRA_SECTIONS = [
    ("Important notes", [
        "All prices are quoted in USD per person, based on twin / double occupancy.",
        "Surcharge for booking during peak season at hotels: TBA.",
        "Surcharge for booking during the Tet holidays: GIT US$10 per person per day | FIT US$15 per person per day.",
        "Surcharge for other holidays (such as the Lantern Festival, Songkran Festival, etc.): TBA.",
        "The above quotation is based on our standard transportation agreement under stable fuel price conditions. "
        "In case of any significant fluctuation resulting in an increase in fuel prices at the time of travel, "
        "a transportation surcharge will be applied accordingly.",
    ]),
]

HOTEL_CATS = [("3★", "3★ hotel"), ("4★", "4★ hotel"), ("5★", "5★ hotel")]

# city, nights, [(hotel, room, url) per HOTEL_CATS column]
HOTELS = [
    ("Hanoi", 3, [("La Dolce Vita Hotel", "Superior", "www.ladolcevita-hotel.com"),
                  ("Le Jardin Hotel & Spa Hanoi", "Deluxe City View", "www.lejardinhotels.com"),
                  ("Apricot Hotel", "Canvas", "www.apricothotels.com")]),
    ("Lan Ha Bay cruise", 1, [("Peony Cruise", "Deluxe Balcony – same cruise for all categories", "www.peonycruises.com")] * 3),
    ("Da Nang", 2, [("Da Nang Han River Hotel", "Superior River View", "www.songhanhotel.com.vn"),
                    ("New Orient Hotel Danang", "Premier Deluxe City View", "www.neworienthoteldanang.com"),
                    ("Hilton Da Nang", "Guest Room River View", "")]),
    ("Hoi An", 4, [("Hoian Garden Palace & Spa", "Palace Suite", "www.hoiangardenpalace.com"),
                   ("Hoi An Central Boutique Hotel & Spa", "Deluxe", "www.hoiancentral.com"),
                   ("Hotel Royal Hoi An", "Grand Deluxe", "www.hotelroyalhoian.vn")]),
    ("Ho Chi Minh City", 2, [("Sen Viet Hotel Saigon", "Deluxe", "www.senviethotel.com.vn"),
                             ("Paragon Saigon", "Deluxe Window", "www.paragonsaigon.com"),
                             ("Hotel des Arts Saigon – MGallery Collection", "Deluxe", "www.hoteldesartssaigon.com")]),
    ("Siem Reap", 2, [("Pierre Hotel", "Deluxe City View", "www.pierrehotelspa.com"),
                      ("Somadevi Angkor Resort & Spa", "Superior", "www.somadeviangkor.com"),
                      ("Borei Angkor Resort & Spa", "Deluxe", "www.boreiangkor.com")]),
]

COMPANY = {
    "name": "365 TRAVEL & INVESTMENT COMPANY LIMITED",
    "address": "9th & 15th Floor, Ladeco Building, 266 Doi Can Street, Ngoc Ha Ward, Hanoi, Vietnam",
    "license": "Inbound and Outbound Tour Operator License No: 01304/2015/TCDLGP LHQT",
    "tel": "+84 24 3835 4899",
    "email": "info@365travel.asia",
    "web": "365travel.asia",
}
