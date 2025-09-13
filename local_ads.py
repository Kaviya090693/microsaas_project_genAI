from flask import Flask, render_template, request
import random

app = Flask(__name__)

# ============================
# LOCAL AD COPY TEMPLATES
# ============================
local_templates = {
    "Chennai": {
        "Paan Shop": [
            "Chennai la paan? Ippadiyum irukku! 🔥 20 rupees la kadaiyil oru paan, free nuttum da! Yaar, enna vasantham!",
            "Adi pannanum, adi paanum — Chennai kooda paan shop la vandhu kettu pakkama! 😎",
            "Auto driver-ku special! Paan kudutha, auto start agidhu! Free mint with every 3rd paan — Thiruvanmiyur style!"
        ],
        "Tailor": [
            "Madurai silk saree stitch pannalam? 3 days-la ready! Free thread match, or else refund! 🙏",
            "Wedding season la? 50+ sarees stitched last week! ‘Mami’-ku 10% discount — Anna Nagar la only!",
            "Saree kattu problem? Namma tailor ‘saree doctor’! Free tucking service — no more ‘poda pesi’!"
        ],
        "Tea Stall": [
            "Chennai tea? Idhu kedaivum illa — idhu ‘kombu’! ☕️ 10 rupees, 2 vada, 1 free ‘coffee kuda thaan’!",
            "Morning office ku? Enna ippadiyum irukku — tea + murukku, 10 minutes la tension pochu! Egmore la best!",
            "‘Thengai paal’ tea special! Coconut milk + masala — unga body ku thirumbi poga mudiyum! Porandha porandha!"
        ],
        "Salon": [
            "Hair problem? Namma salon la ‘kattu’ pannitu varuven! 💇‍♀️ 99 rupees la full hair spa — no ‘bhaiya, thoda kuraiya’ drama!",
            "Wedding day ku? We do ‘bride glow’ — free henna + hair oil massage! Book now, or else ‘poda pesi’!",
            "Men’s cut? ‘Rockstar look’ or ‘office simple’? 79 rupees — 30 mins, 100% cool! Near Bus Stand la best!",
            "Pondy-style curls? Namma stylist ‘tension-free’ pannitu varuven — no ‘mami, I don’t like it’ after! 😎",
            "Free shampoo with every haircut! Because Chennai ladies say: ‘Hair clean aadum, mood clear aagum!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ guaranteed! 🙏 80 rupees la full thali — rice, sambar, curd, payasam, and love!",
            "Temple visitors special: Breakfast at 6 AM — pongal + coconut chutney + free prasadam vibes! Kottaimedu la only!",
            "‘Ammachi cooking’ style! 40+ years old recipes — no masala powder, just home taste. Come, feel your grandma’s kitchen!",
            "Office workers ku: Lunch combo — 99 rupees, 3 rotis, 2 curries, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just pure ‘sathiyam’! Book ahead, or else ‘vada sell out’ by 1 PM!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 120 rupees la plate — extra spice? Free ‘sweat’ with it!",
            "Fish fry lovers? Fresh Kaveri fish — fried in gingelly oil, served with lime & ‘thenga chutney’! 150 rupees — eat fast, before ‘maami’ sells out!",
            "Mutton biryani? 3 hours slow cook — smell will make you cry! 🤤 200 rupees — come hungry, leave happy!",
            "Weekend special: ‘Chettinad Chicken Curry’ — spices brought from Karaikudi! 180 rupees — no online delivery, only walk-in glory!",
            "Auto drivers ku: ‘Rice + gravy’ combo — 80 rupees, 2 pieces chicken, 1 egg curry — fill your belly, not your stress!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 499 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? Don’t panic! We use ‘Salem sun’ method — dry it under heat, not rice! 399 rupees — works 9/10 times!",
            "Battery dying? ‘New battery’ illa — ‘original’ nu only! No fake Chinese stuff — we’re from Chennai, not China!",
            "WhatsApp call not working? Namma technician ‘thirumbi poga’ pannitu varuven — free software reset with every repair!",
            "‘Phone doctor’ ku trust pannu! 5000+ phones fixed — still no one said ‘potha poda’! Koyambedu main road la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 12 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 30 rupees — taste like childhood in Chennai!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Chennai style’ — cardamom + cinnamon — 70 rupees per slice. Eat it with tea — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 60 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    },
    "Coimbatore": {
        "Paan Shop": [
            "Coimbatore la paan? Oda paanum, oda moodum! 🍃 15 rupees la thirumbi pakkuma — ‘Kovai style’!",
            "Machan, paan kudutha, work tension pochu! Free cardamom with every pack — Singanallur la only!",
            "Azhagappa kodi paan — ‘katti’ panam illa, ‘katti’ flavour alla! Vellakoil road la 500+ customers daily!"
        ],
        "Tailor": [
            "Loom weaving? Namma tailor kooda! 3 days-la kurta ready — free button change, or else ‘potha poda’! 😆",
            "Wedding dress ku? 100+ brides trusted us! Free blouse stitching with saree order — Sulur Road la!",
            "Jeans torn? Namma tailor ‘patch’ pannitu varuven — 1 hour la ready! No WhatsApp call needed!"
        ],
        "Tea Stall": [
            "Coimbatore tea? ‘Kombu’ illa, ‘kambu’ tha! ☕️ 12 rupees, 2 murukku, 1 free ‘puli kuzhambu’ memory!",
            "Factory workers ku special: Tea + samosa — 10 rupees, 2 cups, 1 free ‘boss-ku report’ chill!",
            "Evening la ‘kadai’ open? 7PM to 11PM — tea, paniyaram, and gossip guaranteed! Pollachi main road!"
        ],
        "Salon": [
            "Hair fall problem? Namma salon la ‘oil therapy’ pannitu varuven! 💇‍♂️ 120 rupees — 45 mins, free scalp massage!",
            "Wedding hair? ‘Bridal glam’ package — free bindi + hair spray! Book 2 days ahead — Kovai girls love us!",
            "Men’s beard trim? ‘Kovai style’ — sharp edges, no pain! 69 rupees — no ‘poda pesi’ after!",
            "Color change? We use ‘natural henna’ — no chemicals! 180 rupees — lasts 3 weeks!",
            "Free comb + mirror with every cut! Because Coimbatore says: ‘Look good, feel good!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ — even the sambar is temple-style! 🙏 75 rupees la thali — rice, poriyal, curd, payasam!",
            "Breakfast special: 6 AM — pongal + coconut chutney + filter coffee — 40 rupees! Temple-goers queue till 8 AM!",
            "Office lunch? 99 rupees — 2 rotis, 2 veggies, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just ‘sathiyam’ flavor! Book ahead — ‘vada’ sells out by 12:30 PM!",
            "Ammachi’s secret: Sambar made with 12 spices — taste it once, you’ll come back weekly!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 130 rupees — extra spicy? Free sweat with it!",
            "Fish fry lovers? Fresh Kaveri fish — fried in gingelly oil + curry leaves! 160 rupees — eat fast, maami sells out!",
            "Mutton biryani? Slow-cooked 4 hours — smell makes you cry! 🤤 210 rupees — come hungry, leave happy!",
            "Weekend special: ‘Kovai Chicken Curry’ — spices from Erode! 190 rupees — no delivery, only walk-in glory!",
            "Auto drivers ku: Rice + gravy combo — 85 rupees — 2 chicken pieces, egg curry, pickle — fuel your ride!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 450 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? We use ‘coconut shell drying’ method — no rice! 350 rupees — works 9/10 times!",
            "Battery dying? ‘Original’ nu only! No fake Chinese stuff — we’re from Kovai, not Shenzhen!",
            "WhatsApp call not working? Free software reset with every repair! Our tech speaks ‘Tanglish’ fluently!",
            "‘Phone doctor’ ku trust pannu! 6000+ phones fixed — still no one said ‘potha poda’! RS Puram la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 10 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 25 rupees — taste like childhood in Coimbatore!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Kovai style’ — cardamom + cinnamon — 65 rupees per slice. Eat it with filter coffee — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 55 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    },
    "Madurai": {
        "Paan Shop": [
            "Meenakshi temple la paan? Ippadiyum irukku! 🕉️ 15 rupees la paan, free betel leaf with ‘temple blessing’!",
            "Madurai paan — ‘kottai’ la vendra paan! Yaar, enna kattu irukku? ‘Naanum paan kudikuren’!",
            "Temple visitors special! Buy 3 paan, get 1 free — free jasmine flower with it! Meenakshi amman ku arul!"
        ],
        "Tailor": [
            "Silk saree stitch pannalam? Meenakshi temple style! 2 days-la ready — free zari repair if broken!",
            "Bridal lehenga? 50+ weddings done! Free ‘pattu’ washing with order — Vaigai river water wash optional 😉",
            "Pothu kidaitha saree? Namma tailor ‘poda’ pannitu varuven — 1 hour la new pleat!"
        ],
        "Tea Stall": [
            "Madurai tea? ‘Kombu’ illa — ‘kavuni rice’ tea! ☕️ 10 rupees, 2 vadai, 1 free ‘temple prasadam’ vibe!",
            "Evening la temple crowd? Tea + jilebi — 12 rupees, 10 minutes la ‘bhakti’ complete!",
            "‘Kadai’ owner ku special: Free tea for any customer who sings ‘Kannan song’! Thiruppathi Murugan ku thirunamam!"
        ],
        "Salon": [
            "Hair problem? Namma salon la ‘kattu’ pannitu varuven! 💇‍♀️ 100 rupees la full hair spa — no ‘bhaiya, thoda kuraiya’ drama!",
            "Wedding day ku? We do ‘bride glow’ — free jasmine oil + hair wrap! Book now, or else ‘poda pesi’!",
            "Men’s cut? ‘Temple look’ or ‘office simple’? 85 rupees — 30 mins, 100% cool! Near Meenakshi la best!",
            "Pondy-style curls? Namma stylist ‘tension-free’ pannitu varuven — no ‘mami, I don’t like it’ after! 😎",
            "Free shampoo with every haircut! Because Madurai ladies say: ‘Hair clean aadum, mood clear aagum!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ guaranteed! 🙏 85 rupees la full thali — rice, sambar, curd, payasam, and love!",
            "Temple visitors special: Breakfast at 6 AM — pongal + coconut chutney + free prasadam vibes! Kottaimedu la only!",
            "‘Ammachi cooking’ style! 40+ years old recipes — no masala powder, just home taste. Come, feel your grandma’s kitchen!",
            "Office workers ku: Lunch combo — 100 rupees, 3 rotis, 2 curries, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just pure ‘sathiyam’! Book ahead, or else ‘vada sell out’ by 1 PM!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 125 rupees la plate — extra spice? Free ‘sweat’ with it!",
            "Fish fry lovers? Fresh Vaigai fish — fried in gingelly oil, served with lime & ‘thenga chutney’! 160 rupees — eat fast!",
            "Mutton biryani? 3 hours slow cook — smell will make you cry! 🤤 210 rupees — come hungry, leave happy!",
            "Weekend special: ‘Madurai Chicken Curry’ — spices from Theni! 185 rupees — no online delivery, only walk-in glory!",
            "Auto drivers ku: ‘Rice + gravy’ combo — 85 rupees, 2 pieces chicken, 1 egg curry — fill your belly, not your stress!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 480 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? We use ‘sun-dry method’ — no rice! 380 rupees — works 9/10 times!",
            "Battery dying? ‘Original’ nu only! No fake Chinese stuff — we’re from Madurai, not China!",
            "WhatsApp call not working? Namma technician ‘thirumbi poga’ pannitu varuven — free software reset with every repair!",
            "‘Phone doctor’ ku trust pannu! 5500+ phones fixed — still no one said ‘potha poda’! Periyar St la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 12 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 30 rupees — taste like childhood in Madurai!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Madurai style’ — cardamom + cinnamon — 75 rupees per slice. Eat it with tea — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 60 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    },
    "Tiruchirappalli (Trichy)": {
        "Paan Shop": [
            "Rockfort la paan? Rock solid taste! 🪨 15 rupees la paan, free ‘rock’ emoji with it! Trichy style!",
            "Srirangam temple visitors: Paan kuditha, God’s blessing pova! Free tulsi leaf — trust me, I’m from Trichy!",
            "Auto driver-ku special: Paan kuditha, engine start agidhu! Free supari — no need to honk anymore!"
        ],
        "Tailor": [
            "Saree stitch? Rockfort tailors ku trust! 2 days-la ready — free pleat adjustment, or else ‘podaa’!",
            "Wedding season la? 80+ sarees stitched! Free blouse matching with ‘Trichy silk’ — no extra charge!",
            "Jeans torn? Namma tailor ‘kattu’ pannitu varuven — 45 mins la ready! Kollamangalam la only!"
        ],
        "Tea Stall": [
            "Trichy tea? ‘Kombu’ illa — ‘pongal’ tea! ☕️ 10 rupees, 2 murukku, 1 free ‘rockfort view’!",
            "Temple visitors: Tea + pongal — 12 rupees, 10 minutes la ‘prasadam’ feel! Srirangam gate la best!",
            "Night shift workers: Tea + bun — 15 rupees, free ‘chill pill’ (imaginary)! Rockfort road la open till 2 AM!"
        ],
        "Salon": [
            "Hair problem? Namma salon la ‘kattu’ pannitu varuven! 💇‍♀️ 95 rupees la full hair spa — no ‘bhaiya, thoda kuraiya’ drama!",
            "Wedding day ku? We do ‘bride glow’ — free jasmine oil + hair wrap! Book now, or else ‘poda pesi’!",
            "Men’s cut? ‘Rockstar look’ or ‘office simple’? 75 rupees — 30 mins, 100% cool! Near Rockfort la best!",
            "Pondy-style curls? Namma stylist ‘tension-free’ pannitu varuven — no ‘mami, I don’t like it’ after! 😎",
            "Free shampoo with every haircut! Because Trichy ladies say: ‘Hair clean aadum, mood clear aagum!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ guaranteed! 🙏 80 rupees la full thali — rice, sambar, curd, payasam, and love!",
            "Temple visitors special: Breakfast at 6 AM — pongal + coconut chutney + free prasadam vibes! Srirangam gate la only!",
            "‘Ammachi cooking’ style! 40+ years old recipes — no masala powder, just home taste. Come, feel your grandma’s kitchen!",
            "Office workers ku: Lunch combo — 99 rupees, 3 rotis, 2 curries, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just pure ‘sathiyam’! Book ahead, or else ‘vada sell out’ by 1 PM!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 120 rupees la plate — extra spice? Free ‘sweat’ with it!",
            "Fish fry lovers? Fresh Kaveri fish — fried in gingelly oil, served with lime & ‘thenga chutney’! 150 rupees — eat fast!",
            "Mutton biryani? 3 hours slow cook — smell will make you cry! 🤤 200 rupees — come hungry, leave happy!",
            "Weekend special: ‘Trichy Chicken Curry’ — spices from Pudukottai! 180 rupees — no online delivery, only walk-in glory!",
            "Auto drivers ku: ‘Rice + gravy’ combo — 80 rupees, 2 pieces chicken, 1 egg curry — fill your belly, not your stress!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 470 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? We use ‘sun-dry method’ — no rice! 370 rupees — works 9/10 times!",
            "Battery dying? ‘Original’ nu only! No fake Chinese stuff — we’re from Trichy, not China!",
            "WhatsApp call not working? Namma technician ‘thirumbi poga’ pannitu varuven — free software reset with every repair!",
            "‘Phone doctor’ ku trust pannu! 5200+ phones fixed — still no one said ‘potha poda’! Chinnakadai la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 12 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 30 rupees — taste like childhood in Trichy!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Trichy style’ — cardamom + cinnamon — 70 rupees per slice. Eat it with tea — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 60 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    },
    "Salem": {
        "Paan Shop": [
            "Salem la paan? ‘Kottai’ style — strong, spicy, and sathiyam! 🌶️ 12 rupees, free cashew — no fake!",
            "Auto drivers ku special: Paan kuditha, speed limit forget pannu! Free mint — you drive, we handle the rest!",
            "Salem people say: ‘Paan kudikka, life set!’ — come try our ‘Salem special’ blend — no sugar, all soul!"
        ],
        "Tailor": [
            "Saree stitch? 2 days-la ready — free ‘thread matching’ or else ‘podaa’! Salem kooda tailor, no drama!",
            "Wedding dress? 60+ brides trusted us! Free blouse stitching — even if you bring ‘old saree’ from 2005!",
            "Jeans cut pannalam? Namma tailor ‘patch’ pannitu varuven — 1 hour la ready! Kondalampatti la best!"
        ],
        "Tea Stall": [
            "Salem tea? ‘Kombu’ illa — ‘kambu’ tha! ☕️ 10 rupees, 2 murukku, 1 free ‘Salem chill’ vibe!",
            "Workplace ku? Tea + vada — 12 rupees, 5 minutes la tension pochu! Udhagamandalam road la only!",
            "Evening la ‘kadai’ open? Tea + banana fritter — 15 rupees, free gossip with aunty behind counter!"
        ],
        "Salon": [
            "Hair problem? Namma salon la ‘kattu’ pannitu varuven! 💇‍♀️ 99 rupees la full hair spa — no ‘bhaiya, thoda kuraiya’ drama!",
            "Wedding day ku? We do ‘bride glow’ — free henna + hair oil massage! Book now, or else ‘poda pesi’!",
            "Men’s cut? ‘Rockstar look’ or ‘office simple’? 79 rupees — 30 mins, 100% cool! Near Bus Stand la best!",
            "Pondy-style curls? Namma stylist ‘tension-free’ pannitu varuven — no ‘mami, I don’t like it’ after! 😎",
            "Free shampoo with every haircut! Because Salem ladies say: ‘Hair clean aadum, mood clear aagum!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ guaranteed! 🙏 80 rupees la full thali — rice, sambar, curd, payasam, and love!",
            "Temple visitors special: Breakfast at 6 AM — pongal + coconut chutney + free prasadam vibes! Kottaimedu la only!",
            "‘Ammachi cooking’ style! 40+ years old recipes — no masala powder, just home taste. Come, feel your grandma’s kitchen!",
            "Office workers ku: Lunch combo — 99 rupees, 3 rotis, 2 curries, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just pure ‘sathiyam’! Book ahead, or else ‘vada sell out’ by 1 PM!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 120 rupees la plate — extra spice? Free ‘sweat’ with it!",
            "Fish fry lovers? Fresh Kaveri fish — fried in gingelly oil, served with lime & ‘thenga chutney’! 150 rupees — eat fast, before ‘maami’ sells out!",
            "Mutton biryani? 3 hours slow cook — smell will make you cry! 🤤 200 rupees — come hungry, leave happy!",
            "Weekend special: ‘Chettinad Chicken Curry’ — spices brought from Karaikudi! 180 rupees — no online delivery, only walk-in glory!",
            "Auto drivers ku: ‘Rice + gravy’ combo — 80 rupees, 2 pieces chicken, 1 egg curry — fill your belly, not your stress!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 499 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? Don’t panic! We use ‘Salem sun’ method — dry it under heat, not rice! 399 rupees — works 9/10 times!",
            "Battery dying? ‘New battery’ illa — ‘original’ nu only! No fake Chinese stuff — we’re from Salem, not China!",
            "WhatsApp call not working? Namma technician ‘thirumbi poga’ pannitu varuven — free software reset with every repair!",
            "‘Phone doctor’ ku trust pannu! 5000+ phones fixed — still no one said ‘potha poda’! Koyambedu main road la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 12 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 30 rupees — taste like childhood in Salem!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Salem style’ — cardamom + cinnamon — 70 rupees per slice. Eat it with tea — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 60 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    },
    "Thanjavur": {
        "Paan Shop": [
            "Thanjavur paan? ‘Briyani’ smell illa — ‘rice field’ smell! 🌾 15 rupees la paan, free betel leaf from Kaveri bank!",
            "Temple visitors special: Paan kuditha, ‘marapu’ (spiritual peace) pakka! Free jasmine garland — Saraswathi blesses you!",
            "Saravana Stores la paan? 100+ years old recipe — still same taste. ‘Kadai’ owner is my grandpa!"
        ],
        "Tailor": [
            "Bridal saree? Thanjavur silk stitch — 3 days-la ready! Free zari repair — if it breaks, we cry too 😭",
            "Pothu kidaitha saree? Namma tailor ‘poda’ pannitu varuven — 1 hour la new pleat! ‘Marapu’ guarantee!",
            "Men’s shirt? Free collar starching — ‘Iyengar style’! No ironing needed — just wear & walk!"
        ],
        "Tea Stall": [
            "Thanjavur tea? ‘Kombu’ illa — ‘koozh’ tea! ☕️ 10 rupees, 2 murukku, 1 free ‘Brahmin silence’!",
            "Temple goers: Tea + payasam — 12 rupees, 10 minutes la ‘divine calm’! Big temple road la best!",
            "Evening la ‘kadai’ open? Tea + banana chips — 15 rupees, free ‘Thanjavur painting’ story from owner!"
        ],
        "Salon": [
            "Hair problem? Namma salon la ‘kattu’ pannitu varuven! 💇‍♀️ 95 rupees la full hair spa — no ‘bhaiya, thoda kuraiya’ drama!",
            "Wedding day ku? We do ‘bride glow’ — free jasmine oil + hair wrap! Book now, or else ‘poda pesi’!",
            "Men’s cut? ‘Temple look’ or ‘office simple’? 75 rupees — 30 mins, 100% cool! Near Brihadeeswarar la best!",
            "Pondy-style curls? Namma stylist ‘tension-free’ pannitu varuven — no ‘mami, I don’t like it’ after! 😎",
            "Free shampoo with every haircut! Because Thanjavur ladies say: ‘Hair clean aadum, mood clear aagum!’"
        ],
        "Veg Food Hotel": [
            "Pure veg? Namma hotel la ‘no onion, no garlic’ guaranteed! 🙏 85 rupees la full thali — rice, sambar, curd, payasam, and love!",
            "Temple visitors special: Breakfast at 6 AM — pongal + coconut chutney + free prasadam vibes! Big temple road la only!",
            "‘Ammachi cooking’ style! 40+ years old recipes — no masala powder, just home taste. Come, feel your grandma’s kitchen!",
            "Office workers ku: Lunch combo — 100 rupees, 3 rotis, 2 curries, rasam, pickle — and free ‘peace of mind’!",
            "No eggs, no meat — just pure ‘sathiyam’! Book ahead, or else ‘vada sell out’ by 1 PM!"
        ],
        "NonVeg Food Hotel": [
            "Chicken 65? Namma la ‘fire’ aagum! 🔥 125 rupees la plate — extra spice? Free ‘sweat’ with it!",
            "Fish fry lovers? Fresh Kaveri fish — fried in gingelly oil, served with lime & ‘thenga chutney’! 155 rupees — eat fast!",
            "Mutton biryani? 3 hours slow cook — smell will make you cry! 🤤 205 rupees — come hungry, leave happy!",
            "Weekend special: ‘Thanjavur Chicken Curry’ — spices from Pudukottai! 185 rupees — no online delivery, only walk-in glory!",
            "Auto drivers ku: ‘Rice + gravy’ combo — 85 rupees, 2 pieces chicken, 1 egg curry — fill your belly, not your stress!"
        ],
        "Mobile Repair": [
            "Screen cracked? Namma shop la ‘magic glass’ pannitu varuven! 💻 485 rupees — 30 mins, 1-year warranty — or else ‘podaa’!",
            "Water damage? We use ‘sun-dry method’ — no rice! 385 rupees — works 9/10 times!",
            "Battery dying? ‘Original’ nu only! No fake Chinese stuff — we’re from Thanjavur, not China!",
            "WhatsApp call not working? Namma technician ‘thirumbi poga’ pannitu varuven — free software reset with every repair!",
            "‘Phone doctor’ ku trust pannu! 5100+ phones fixed — still no one said ‘potha poda’! Kumbakonam main road la open till 10 PM!"
        ],
        "Bakery": [
            "Fresh bun? Namma bakery la ‘buttery soft’ — 12 rupees each! 5 am fresh, sold out by 11 am — come early or ‘poda pesi’!",
            "Jalebi season? ‘Thayir jalebi’ — sweet + yogurt combo! 30 rupees — taste like childhood in Thanjavur!",
            "Wedding sweets? We make ‘mysore pak’, ‘laddu’, ‘halwa’ — no preservatives, only ghee & love! Pre-order 2 days ahead!",
            "Coffee cake? ‘Thanjavur style’ — cardamom + cinnamon — 75 rupees per slice. Eat it with tea — no fork needed!",
            "‘Grandma’s recipe’ special: Coconut burfi — 100g for 60 rupees! Sell out every evening — come before 6 PM, or regret forever!"
        ]
    }
}

# ============================
# FLASK ROUTES
# ============================
@app.route("/", methods=["GET", "POST"])
def index():
    cities = list(local_templates.keys())
    businesses = []

    selected_city = None
    selected_business = None
    ad_copy = None

    if request.method == "POST":
        selected_city = request.form.get("city")
        businesses = list(local_templates[selected_city].keys())
        selected_business = request.form.get("business")

        if selected_city and selected_business:
            ad_copy = random.choice(local_templates[selected_city][selected_business])

    return render_template(
        "index.html",
        cities=cities,
        businesses=businesses,
        selected_city=selected_city,
        selected_business=selected_business,
        ad_copy=ad_copy
    )


if __name__ == "__main__":
    app.run(debug=True)
