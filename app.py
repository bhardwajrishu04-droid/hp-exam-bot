# =============================================================
# HP EXAM AI BOT v2.0 — Complete Platform
# NEW: Hindi/English bilingual, Login/Signup, Admin Portal,
#      Registration Dashboard, UPI Payment, JE Syllabus
# =============================================================

import streamlit as st
import random, time, json, os, datetime, requests, urllib.parse

st.set_page_config(page_title="HP Exam AI Bot", page_icon="🏔️",
                   layout="wide", initial_sidebar_state="expanded")

# =============================================================
# LANGUAGE STRINGS
# =============================================================
LANG = {
    "en": {
        "title": "HP Government Exam AI Bot",
        "subtitle": "Free AI preparation for HPAS · Police · Patwari · TET · JE · Forest Guard",
        "login": "Login", "signup": "Sign Up", "logout": "Logout",
        "username": "Username", "password": "Password", "email": "Email",
        "phone": "Phone Number", "exam_target": "Target Exam",
        "login_btn": "Login", "signup_btn": "Create Account",
        "invalid_login": "Invalid username or password",
        "account_pending": "Account pending admin approval",
        "account_expired": "Subscription expired",
        "quiz": "Quick Quiz", "mock": "Mock Test", "chat": "AI Chatbot",
        "progress": "My Progress", "syllabus": "Syllabus", "daily": "Daily Quiz",
        "home": "Home", "admin": "Admin Portal",
        "start_quiz": "Start Quiz", "next": "Next Question",
        "see_results": "See Results", "try_again": "Try Again",
        "correct": "Correct", "wrong": "Wrong",
        "score": "Score", "accuracy": "Accuracy",
        "explanation": "Explanation", "subjects": "Subjects",
        "questions": "Questions", "time": "Time",
        "submit_test": "Submit Test", "view_results": "View Results",
        "no_progress": "No quiz attempts yet. Start practicing!",
        "weak_areas": "Weak areas to improve",
        "practice_weak": "Practice Weak Areas",
        "ask_anything": "Ask anything about HP exams...",
        "suggested": "Suggested Questions",
        "clear_chat": "Clear Chat",
        "daily_complete": "Today's daily quiz completed! Come back tomorrow.",
        "streak": "Day Streak",
        "plan_free": "Free", "plan_basic": "Basic", "plan_premium": "Premium",
        "pay_now": "Pay Now", "payment_title": "Choose Your Plan",
        "registered": "Account created! Wait for admin approval.",
        "lang_toggle": "हिंदी में देखें",
    },
    "hi": {
        "title": "HP सरकारी परीक्षा AI बॉट",
        "subtitle": "HPAS · Police · Patwari · TET · JE · Forest Guard मुफ्त तैयारी",
        "login": "लॉगिन", "signup": "साइन अप", "logout": "लॉगआउट",
        "username": "यूजरनेम", "password": "पासवर्ड", "email": "ईमेल",
        "phone": "फोन नंबर", "exam_target": "लक्षित परीक्षा",
        "login_btn": "लॉगिन करें", "signup_btn": "अकाउंट बनाएं",
        "invalid_login": "गलत यूजरनेम या पासवर्ड",
        "account_pending": "अकाउंट एडमिन अप्रूवल का इंतजार",
        "account_expired": "सब्सक्रिप्शन समाप्त हो गया",
        "quiz": "क्विज़ अभ्यास", "mock": "मॉक टेस्ट", "chat": "AI चैटबॉट",
        "progress": "मेरी प्रगति", "syllabus": "पाठ्यक्रम", "daily": "दैनिक क्विज़",
        "home": "होम", "admin": "एडमिन पोर्टल",
        "start_quiz": "क्विज़ शुरू करें", "next": "अगला प्रश्न",
        "see_results": "परिणाम देखें", "try_again": "फिर कोशिश करें",
        "correct": "सही", "wrong": "गलत",
        "score": "अंक", "accuracy": "सटीकता",
        "explanation": "व्याख्या", "subjects": "विषय",
        "questions": "प्रश्न", "time": "समय",
        "submit_test": "टेस्ट जमा करें", "view_results": "परिणाम देखें",
        "no_progress": "अभी तक कोई क्विज़ नहीं। अभ्यास शुरू करें!",
        "weak_areas": "सुधार की जरूरत",
        "practice_weak": "कमजोर विषय अभ्यास",
        "ask_anything": "HP परीक्षा के बारे में कुछ भी पूछें...",
        "suggested": "सुझाए गए प्रश्न",
        "clear_chat": "चैट साफ करें",
        "daily_complete": "आज की क्विज़ पूरी! कल वापस आएं।",
        "streak": "दिन की लकीर",
        "plan_free": "मुफ्त", "plan_basic": "बेसिक", "plan_premium": "प्रीमियम",
        "pay_now": "अभी पेमेंट करें", "payment_title": "अपना प्लान चुनें",
        "registered": "अकाउंट बन गया! एडमिन अप्रूवल का इंतजार करें।",
        "lang_toggle": "View in English",
    }
}

# =============================================================
# QUESTION BANK
# =============================================================
QUESTION_BANK = {
    "HP General Knowledge": [
        {"q":"Himachal Pradesh was established as a full state on?","qh":"हिमाचल प्रदेश को पूर्ण राज्य का दर्जा कब मिला?","opts":["25 Jan 1971","15 Apr 1948","1 Nov 1966","26 Jan 1950"],"ans":0,"exp":"HP became a full state on 25 January 1971.","exph":"HP को 25 जनवरी 1971 को पूर्ण राज्य का दर्जा मिला।"},
        {"q":"Capital of Himachal Pradesh?","qh":"हिमाचल प्रदेश की राजधानी?","opts":["Dharamsala","Shimla","Mandi","Kullu"],"ans":1,"exp":"Shimla is the capital — Queen of Hills.","exph":"शिमला हिमाचल की राजधानी है — पहाड़ों की रानी।"},
        {"q":"Winter capital of HP?","qh":"HP की शीतकालीन राजधानी?","opts":["Shimla","Dharamsala","Solan","Mandi"],"ans":1,"exp":"Dharamsala is the winter capital.","exph":"धर्मशाला शीतकालीन राजधानी है।"},
        {"q":"Which river is 'Sorrow of Himachal'?","qh":"'हिमाचल का शोक' कौन सी नदी है?","opts":["Ravi","Sutlej","Beas","Chenab"],"ans":1,"exp":"Sutlej is known as Sorrow of Himachal.","exph":"सतलुज नदी को 'हिमाचल का शोक' कहा जाता है।"},
        {"q":"HP has how many districts?","qh":"HP में कितने जिले हैं?","opts":["10","12","11","13"],"ans":1,"exp":"HP has 12 districts.","exph":"HP में 12 जिले हैं।"},
        {"q":"Highest peak in HP?","qh":"HP की सबसे ऊंची चोटी?","opts":["Reo Purgyil","Shilla","Deo Tibba","Indrasan"],"ans":0,"exp":"Reo Purgyil (6816m) is the highest peak.","exph":"रियो पुर्ग्यिल (6816m) HP की सबसे ऊंची चोटी है।"},
        {"q":"Rohtang Pass connects?","qh":"रोहतांग दर्रा कहाँ जोड़ता है?","opts":["Kullu-Lahaul Spiti","Mandi-Shimla","Chamba-Kangra","Shimla-Kinnaur"],"ans":0,"exp":"Rohtang connects Kullu with Lahaul-Spiti.","exph":"रोहतांग कुल्लू को लाहौल-स्पीति से जोड़ता है।"},
        {"q":"Smallest district of HP by area?","qh":"क्षेत्रफल में HP का सबसे छोटा जिला?","opts":["Hamirpur","Una","Bilaspur","Solan"],"ans":0,"exp":"Hamirpur is the smallest district.","exph":"हमीरपुर सबसे छोटा जिला है।"},
        {"q":"Bhakra Dam is on which river?","qh":"भाखड़ा बांध किस नदी पर है?","opts":["Beas","Ravi","Sutlej","Yamuna"],"ans":2,"exp":"Bhakra Dam is on Sutlej River.","exph":"भाखड़ा बांध सतलुज नदी पर है।"},
        {"q":"HP Day is celebrated on?","qh":"HP दिवस कब मनाया जाता है?","opts":["15 April","25 January","1 November","15 August"],"ans":0,"exp":"HP Day is 15 April.","exph":"HP दिवस 15 अप्रैल को मनाया जाता है।"},
        {"q":"HP Legislature is?","qh":"HP विधानमंडल कैसा है?","opts":["Bicameral","Unicameral","No legislature","Federal"],"ans":1,"exp":"HP has unicameral legislature — 68-seat Vidhan Sabha.","exph":"HP में एकसदनीय विधानमंडल है — 68 सीट विधानसभा।"},
        {"q":"City of Temples in HP?","qh":"HP का मंदिरों का शहर?","opts":["Chamba","Mandi","Kangra","Bilaspur"],"ans":1,"exp":"Mandi has 81 temples in 1 km radius.","exph":"मंडी में 1 किमी में 81 मंदिर हैं।"},
        {"q":"Great Himalayan National Park is in?","qh":"ग्रेट हिमालयन नेशनल पार्क कहाँ है?","opts":["Kullu","Chamba","Mandi","Shimla"],"ans":0,"exp":"GHNP is in Kullu — UNESCO World Heritage Site.","exph":"GHNP कुल्लू में है — UNESCO विश्व धरोहर।"},
        {"q":"Dalai Lama lives in?","qh":"दलाई लामा कहाँ रहते हैं?","opts":["Shimla","Manali","McLeod Ganj","Mandi"],"ans":2,"exp":"Dalai Lama resides in McLeod Ganj, Dharamsala.","exph":"दलाई लामा मैकलोड गंज, धर्मशाला में रहते हैं।"},
        {"q":"HP has how many Lok Sabha seats?","qh":"HP में कितनी लोकसभा सीटें हैं?","opts":["3","4","5","6"],"ans":1,"exp":"HP has 4 Lok Sabha seats.","exph":"HP में 4 लोकसभा सीटें हैं।"},
    ],
    "HP History": [
        {"q":"Father of Himachal Pradesh?","qh":"हिमाचल प्रदेश के जनक?","opts":["Y.S. Parmar","Thakur Sen Negi","Ram Lal","Vir Bhadra Singh"],"ans":0,"exp":"Dr. Y.S. Parmar is the Father of HP.","exph":"डॉ. वाई.एस. परमार HP के जनक हैं।"},
        {"q":"First CM of HP?","qh":"HP के पहले मुख्यमंत्री?","opts":["Y.S. Parmar","Thakur Sen Negi","Ram Lal","Shanta Kumar"],"ans":0,"exp":"Dr. Y.S. Parmar was first CM of HP.","exph":"डॉ. वाई.एस. परमार HP के पहले CM थे।"},
        {"q":"Shimla became British summer capital in?","qh":"शिमला ब्रिटिश ग्रीष्मकालीन राजधानी कब बनी?","opts":["1864","1820","1858","1900"],"ans":0,"exp":"Shimla became summer capital in 1864.","exph":"शिमला 1864 में ग्रीष्मकालीन राजधानी बनी।"},
        {"q":"Chamba was ruled by?","qh":"चंबा पर किसका शासन था?","opts":["Varman Dynasty","Katoch Dynasty","Sen Dynasty","Rana Dynasty"],"ans":0,"exp":"Chamba ruled by Varman dynasty.","exph":"चंबा पर वर्मन वंश का शासन था।"},
        {"q":"Kangra School is known for?","qh":"कांगड़ा स्कूल किस लिए प्रसिद्ध है?","opts":["Music","Pahari Painting","Embroidery","Sculpture"],"ans":1,"exp":"Kangra School is famous for Pahari Painting.","exph":"कांगड़ा स्कूल पहाड़ी चित्रकला के लिए प्रसिद्ध है।"},
        {"q":"HP formed by merging how many hill states?","qh":"HP कितने पहाड़ी राज्यों को मिलाकर बना?","opts":["28","30","25","22"],"ans":0,"exp":"HP formed by merging 28 hill states in 1948.","exph":"HP 1948 में 28 पहाड़ी राज्यों को मिलाकर बना।"},
        {"q":"Chamba Rumal is?","qh":"चंबा रूमाल क्या है?","opts":["Musical instrument","Embroidery art","Folk dance","Festival"],"ans":1,"exp":"Chamba Rumal is a famous embroidery art form.","exph":"चंबा रूमाल एक प्रसिद्ध कढ़ाई कला है।"},
        {"q":"Battle of Nadaun was in year?","qh":"नादौन का युद्ध किस वर्ष हुआ?","opts":["1691","1757","1848","1600"],"ans":0,"exp":"Battle of Nadaun was in 1691.","exph":"नादौन का युद्ध 1691 में हुआ था।"},
    ],
    "HP Geography": [
        {"q":"Largest lake in HP?","qh":"HP की सबसे बड़ी झील?","opts":["Renuka","Rewalsar","Gobind Sagar","Prashar"],"ans":2,"exp":"Gobind Sagar (Bhakra Dam) is largest lake.","exph":"गोबिंद सागर (भाखड़ा बांध) सबसे बड़ी झील है।"},
        {"q":"Cold Desert of HP?","qh":"HP का ठंडा मरुस्थल?","opts":["Spiti Valley","Kinnaur","Chamba","Kullu"],"ans":0,"exp":"Spiti Valley is the Cold Desert of HP.","exph":"स्पीति घाटी HP का ठंडा मरुस्थल है।"},
        {"q":"Chandra-Bhaga join to form?","qh":"चंद्रा-भागा मिलकर क्या बनाती हैं?","opts":["Sutlej","Chenab","Ravi","Beas"],"ans":1,"exp":"Chandra and Bhaga form Chenab at Tandi.","exph":"चंद्रा और भागा तांदी में मिलकर चिनाब बनाती हैं।"},
        {"q":"HP total area?","qh":"HP का कुल क्षेत्रफल?","opts":["55,673 sq km","45,000 sq km","65,000 sq km","70,000 sq km"],"ans":0,"exp":"HP area is 55,673 sq km.","exph":"HP का क्षेत्रफल 55,673 वर्ग किमी है।"},
        {"q":"Dhauladhar range is part of?","qh":"धौलाधार श्रृंखला किसका भाग है?","opts":["Greater Himalayas","Outer Himalayas","Lesser Himalayas","Trans Himalayas"],"ans":2,"exp":"Dhauladhar is part of Lesser Himalayas.","exph":"धौलाधार लघु हिमालय का भाग है।"},
        {"q":"Apple cultivation famous valley?","qh":"सेब की खेती के लिए प्रसिद्ध घाटी?","opts":["Spiti","Kullu","Chamba","Kangra"],"ans":1,"exp":"Kullu Valley is famous for apple.","exph":"कुल्लू घाटी सेब के लिए प्रसिद्ध है।"},
    ],
    "HP Polity & Governance": [
        {"q":"HP Vidhan Sabha seats?","qh":"HP विधानसभा में सीटें?","opts":["68","70","65","72"],"ans":0,"exp":"HP Vidhan Sabha has 68 seats.","exph":"HP विधानसभा में 68 सीटें हैं।"},
        {"q":"HP High Court location?","qh":"HP हाईकोर्ट कहाँ है?","opts":["Shimla","Dharamsala","Mandi","Solan"],"ans":0,"exp":"HP High Court is in Shimla.","exph":"HP हाईकोर्ट शिमला में है।"},
        {"q":"State flower of HP?","qh":"HP का राज्य पुष्प?","opts":["Pink Rhododendron","Lotus","Rose","Sunflower"],"ans":0,"exp":"Pink Rhododendron (Buransh) is state flower.","exph":"गुलाबी बुरांश HP का राज्य पुष्प है।"},
        {"q":"State animal of HP?","qh":"HP का राज्य पशु?","opts":["Snow Leopard","Musk Deer","Himalayan Tahr","Bharal"],"ans":0,"exp":"Snow Leopard is the state animal of HP.","exph":"हिम तेंदुआ HP का राज्य पशु है।"},
        {"q":"HP Rajya Sabha seats?","qh":"HP से राज्यसभा सीटें?","opts":["3","4","2","1"],"ans":0,"exp":"HP has 3 Rajya Sabha seats.","exph":"HP में 3 राज्यसभा सीटें हैं।"},
        {"q":"Current CM of HP (2024)?","qh":"HP के वर्तमान CM (2024)?","opts":["Jai Ram Thakur","Sukhvinder Singh Sukhu","Vir Bhadra Singh","Shanta Kumar"],"ans":1,"exp":"Sukhvinder Singh Sukhu is CM since Dec 2022.","exph":"सुखविंदर सिंह सुक्खू दिसंबर 2022 से CM हैं।"},
    ],
    "General Intelligence": [
        {"q":"Odd one out: Apple, Mango, Carrot, Banana","qh":"बेमेल चुनें: सेब, आम, गाजर, केला","opts":["Apple","Mango","Carrot","Banana"],"ans":2,"exp":"Carrot is a vegetable, others are fruits.","exph":"गाजर सब्जी है, बाकी फल हैं।"},
        {"q":"Series: 2, 6, 12, 20, 30, ?","qh":"श्रृंखला: 2, 6, 12, 20, 30, ?","opts":["40","42","44","45"],"ans":1,"exp":"Differences: 4,6,8,10,12. 30+12=42","exph":"अंतर: 4,6,8,10,12. 30+12=42"},
        {"q":"SHIMLA → TLKNMB. MANDI → ?","qh":"SHIMLA → TLKNMB. MANDI → ?","opts":["NBPEJ","OCQFK","NBODJ","OBOEJ"],"ans":0,"exp":"Each letter +1: M→N,A→B,N→O,D→E,I→J = NBODJ. Wait: N→O,A→B,N→O,D→E,I→J","exph":"हर अक्षर +1 होता है।"},
        {"q":"Book:Library :: Painting:?","qh":"पुस्तक:पुस्तकालय :: चित्र:?","opts":["Museum","Artist","Canvas","Gallery"],"ans":3,"exp":"Paintings are kept in Gallery.","exph":"चित्र दीर्घा में रखे जाते हैं।"},
        {"q":"Antonym of FRUGAL?","qh":"FRUGAL का विलोम?","opts":["Miserly","Extravagant","Simple","Poor"],"ans":1,"exp":"Frugal = economical. Antonym = Extravagant.","exph":"मितव्ययी का विलोम = फिजूलखर्ची।"},
        {"q":"5+3=28, 9+1=810, 7+2=?","qh":"5+3=28, 9+1=810, 7+2=?","opts":["59","514","49","95"],"ans":1,"exp":"Pattern: (a-b)(a×b). 7-2=5, 7×2=14 → 514","exph":"पैटर्न: (a-b)(a×b) = 514"},
    ],
    "Mathematics (Basic)": [
        {"q":"LCM of 12, 18, 24?","qh":"12, 18, 24 का LCM?","opts":["36","48","72","96"],"ans":2,"exp":"LCM(12,18,24) = 72","exph":"LCM = 72"},
        {"q":"Train 150m, passes pole in 15 sec. Speed (km/h)?","qh":"150m ट्रेन पोल 15 सेकंड में पार करे। गति (km/h)?","opts":["36","40","54","60"],"ans":0,"exp":"Speed = 150/15 = 10 m/s = 36 km/h","exph":"गति = 150/15 = 10 m/s = 36 km/h"},
        {"q":"SI on ₹2000 at 5% for 3 years?","qh":"₹2000 पर 5% की दर से 3 साल का साधारण ब्याज?","opts":["₹300","₹200","₹150","₹350"],"ans":0,"exp":"SI = 2000×5×3/100 = ₹300","exph":"SI = 2000×5×3/100 = ₹300"},
        {"q":"Average of first 10 natural numbers?","qh":"पहले 10 प्राकृतिक संख्याओं का औसत?","opts":["5","5.5","6","4.5"],"ans":1,"exp":"Sum=55, Average=5.5","exph":"योग=55, औसत=5.5"},
        {"q":"20% profit on ₹500. Selling price?","qh":"₹500 पर 20% लाभ। विक्रय मूल्य?","opts":["₹550","₹575","₹600","₹620"],"ans":2,"exp":"SP = 500×1.20 = ₹600","exph":"विक्रय मूल्य = 500×1.20 = ₹600"},
        {"q":"Area of triangle: base 10, height 8?","qh":"त्रिभुज का क्षेत्रफल: आधार 10, ऊँचाई 8?","opts":["40","80","20","60"],"ans":0,"exp":"Area = ½×10×8 = 40 sq cm","exph":"क्षेत्रफल = ½×10×8 = 40 वर्ग सेमी"},
    ],
    "HP Economy & Agriculture": [
        {"q":"HP is called?","qh":"HP को कहा जाता है?","opts":["Fruit Bowl of India","Apple State of India","Rice Bowl","Spice State"],"ans":1,"exp":"HP is called Apple State — produces 25% of India's apples.","exph":"HP को सेब राज्य कहते हैं — 25% सेब उत्पादन।"},
        {"q":"Largest hydropower project in HP?","qh":"HP की सबसे बड़ी जलविद्युत परियोजना?","opts":["Nathpa Jhakri","Bhakra","Chamera","Ranjit Sagar"],"ans":0,"exp":"Nathpa Jhakri (1500 MW) on Sutlej.","exph":"नाथपा झाकड़ी (1500 MW) सतलुज पर है।"},
        {"q":"Kangra Tea has?","qh":"कांगड़ा चाय को क्या मिला है?","opts":["Oscar Award","GI Tag","ISO Certificate","None"],"ans":1,"exp":"Kangra Tea has Geographical Indication (GI) tag.","exph":"कांगड़ा चाय को GI टैग मिला है।"},
        {"q":"HP leads India in production of?","qh":"HP भारत में किसके उत्पादन में अग्रणी है?","opts":["Apple","Ginger","Cardamom","All three"],"ans":3,"exp":"HP leads in Apple, Ginger and Cardamom.","exph":"HP सेब, अदरक और इलायची में अग्रणी है।"},
    ],
    "Current Affairs HP": [
        {"q":"Atal Tunnel inaugurated in?","qh":"अटल सुरंग का उद्घाटन कब हुआ?","opts":["2019","2020","2021","2022"],"ans":1,"exp":"Atal Tunnel (9.02 km) inaugurated Oct 3, 2020.","exph":"अटल सुरंग का उद्घाटन 3 अक्टूबर 2020 को हुआ।"},
        {"q":"AIIMS HP is in?","qh":"HP का AIIMS कहाँ है?","opts":["Bilaspur","Shimla","Mandi","Hamirpur"],"ans":0,"exp":"AIIMS Bilaspur is the first AIIMS in HP.","exph":"AIIMS बिलासपुर HP का पहला AIIMS है।"},
        {"q":"HP CM 2024?","qh":"HP के CM 2024?","opts":["Jai Ram Thakur","Sukhvinder Singh Sukhu","Vir Bhadra","Shanta Kumar"],"ans":1,"exp":"Sukhvinder Singh Sukhu, Congress (since Dec 2022).","exph":"सुखविंदर सिंह सुक्खू, कांग्रेस (दिसंबर 2022 से)।"},
    ],
    # NEW: JE (Junior Engineer) Syllabus Questions
    "JE Civil Engineering": [
        {"q":"Compressive strength of M20 concrete?","qh":"M20 कंक्रीट की संपीड़न शक्ति?","opts":["15 N/mm²","20 N/mm²","25 N/mm²","30 N/mm²"],"ans":1,"exp":"M20 concrete has characteristic compressive strength of 20 N/mm².","exph":"M20 कंक्रीट की संपीड़न शक्ति 20 N/mm² होती है।"},
        {"q":"Water-cement ratio for M25 concrete?","qh":"M25 कंक्रीट के लिए जल-सीमेंट अनुपात?","opts":["0.40","0.45","0.50","0.55"],"ans":1,"exp":"W/C ratio for M25 is 0.45 as per IS 456.","exph":"M25 के लिए W/C अनुपात 0.45 है।"},
        {"q":"Slump test measures?","qh":"स्लम्प टेस्ट क्या मापता है?","opts":["Strength","Workability","Durability","Setting time"],"ans":1,"exp":"Slump test measures workability/consistency of fresh concrete.","exph":"स्लम्प टेस्ट ताजे कंक्रीट की कार्यसाध्यता मापता है।"},
        {"q":"Minimum clear cover for column?","qh":"कॉलम के लिए न्यूनतम क्लियर कवर?","opts":["25 mm","40 mm","50 mm","30 mm"],"ans":1,"exp":"Minimum clear cover for column is 40 mm as per IS 456.","exph":"कॉलम के लिए न्यूनतम कवर 40 mm है।"},
        {"q":"Safe bearing capacity of hard rock?","qh":"कठोर चट्टान की सुरक्षित वहन क्षमता?","opts":["100 t/m²","330 t/m²","440 t/m²","550 t/m²"],"ans":2,"exp":"Safe bearing capacity of hard rock is 440 t/m².","exph":"कठोर चट्टान की सुरक्षित वहन क्षमता 440 t/m² है।"},
        {"q":"IS code for design of RCC structures?","qh":"RCC संरचनाओं के डिजाइन के लिए IS कोड?","opts":["IS 456","IS 800","IS 875","IS 2911"],"ans":0,"exp":"IS 456:2000 is the code for Plain and Reinforced Concrete.","exph":"IS 456:2000 सादे और प्रबलित कंक्रीट के लिए है।"},
        {"q":"Unit weight of steel?","qh":"स्टील का इकाई भार?","opts":["7500 kg/m³","7850 kg/m³","8000 kg/m³","7000 kg/m³"],"ans":1,"exp":"Unit weight of steel = 7850 kg/m³ (78.5 kN/m³).","exph":"स्टील का इकाई भार = 7850 kg/m³ है।"},
        {"q":"Grade of steel for main reinforcement (IS 456)?","qh":"मुख्य रिइन्फोर्समेंट के लिए स्टील ग्रेड?","opts":["Fe 250","Fe 415","Fe 500","Fe 550"],"ans":1,"exp":"Fe 415 (HYSD bars) is commonly used as main reinforcement.","exph":"Fe 415 (HYSD बार) मुख्य रिइन्फोर्समेंट के रूप में उपयोग होती है।"},
        {"q":"Modular ratio (m) = E_steel/E_concrete. If E_c = 5000√fck, m for M20?","qh":"M20 के लिए मॉड्यूलर अनुपात?","opts":["13","11","7","18"],"ans":0,"exp":"m = 280/3σcbc. For M20, σcbc=7, m=280/21=13.33 ≈ 13.","exph":"M20 के लिए m ≈ 13"},
        {"q":"Floor trap is used for?","qh":"फ्लोर ट्रैप किसके लिए उपयोग होता है?","opts":["Water supply","Sanitation — to trap sewer gases","Electrical fitting","Ventilation"],"ans":1,"exp":"Floor trap prevents foul sewer gases from entering building.","exph":"फ्लोर ट्रैप सीवर गैसों को इमारत में आने से रोकता है।"},
    ],
    "JE Electrical Engineering": [
        {"q":"Ohm's Law states V=?","qh":"ओम का नियम V=?","opts":["I/R","I×R","I+R","I-R"],"ans":1,"exp":"V = I × R (Voltage = Current × Resistance).","exph":"V = I × R (वोल्टेज = धारा × प्रतिरोध)।"},
        {"q":"Unit of electrical power?","qh":"विद्युत शक्ति की इकाई?","opts":["Volt","Ampere","Watt","Ohm"],"ans":2,"exp":"Electrical power is measured in Watts (W).","exph":"विद्युत शक्ति वाट (W) में मापी जाती है।"},
        {"q":"Transformer works on principle of?","qh":"ट्रांसफॉर्मर किस सिद्धांत पर काम करता है?","opts":["Self induction","Mutual induction","Capacitance","Resistance"],"ans":1,"exp":"Transformer works on principle of mutual electromagnetic induction.","exph":"ट्रांसफॉर्मर पारस्परिक विद्युत चुम्बकीय प्रेरण पर काम करता है।"},
        {"q":"Power factor of pure resistive circuit?","qh":"शुद्ध प्रतिरोधी सर्किट का शक्ति गुणांक?","opts":["0","0.5","1","0.8"],"ans":2,"exp":"Power factor of pure resistive circuit is unity (1).","exph":"शुद्ध प्रतिरोधी सर्किट का शक्ति गुणांक 1 होता है।"},
        {"q":"In AC circuit, KVAR represents?","qh":"AC सर्किट में KVAR क्या दर्शाता है?","opts":["Active power","Reactive power","Apparent power","Real power"],"ans":1,"exp":"KVAR (Kilo Volt Ampere Reactive) represents reactive power.","exph":"KVAR प्रतिक्रियाशील शक्ति दर्शाता है।"},
        {"q":"Color code for neutral wire in India?","qh":"भारत में न्यूट्रल तार का रंग कोड?","opts":["Red","Black","Blue","Green"],"ans":2,"exp":"Blue is the color for neutral wire as per Indian standards.","exph":"भारतीय मानकों के अनुसार न्यूट्रल तार नीला होता है।"},
        {"q":"MCB stands for?","qh":"MCB का पूर्ण रूप?","opts":["Main Circuit Breaker","Miniature Circuit Breaker","Maximum Circuit Breaker","Manual Circuit Breaker"],"ans":1,"exp":"MCB = Miniature Circuit Breaker — protects against overload.","exph":"MCB = मिनिएचर सर्किट ब्रेकर — अधिभार से सुरक्षा।"},
        {"q":"Frequency of AC supply in India?","qh":"भारत में AC आपूर्ति की आवृत्ति?","opts":["50 Hz","60 Hz","25 Hz","100 Hz"],"ans":0,"exp":"India uses 50 Hz AC frequency supply.","exph":"भारत में 50 Hz AC आवृत्ति है।"},
    ],
    "JE Mechanical Engineering": [
        {"q":"First Law of Thermodynamics states?","qh":"ऊष्मागतिकी का पहला नियम?","opts":["Energy cannot be created/destroyed","Entropy always increases","Heat flows from cold to hot","None"],"ans":0,"exp":"First Law: Energy cannot be created or destroyed, only converted.","exph":"पहला नियम: ऊर्जा न बनाई जा सकती है न नष्ट — केवल रूपांतरित।"},
        {"q":"Unit of stress?","qh":"प्रतिबल की इकाई?","opts":["Newton","Pascal (N/m²)","Joule","Watt"],"ans":1,"exp":"Stress is measured in Pascal (N/m²) or N/mm².","exph":"प्रतिबल पास्कल (N/m²) में मापा जाता है।"},
        {"q":"Poisson's ratio for steel?","qh":"स्टील के लिए पॉइसन अनुपात?","opts":["0.25","0.30","0.33","0.50"],"ans":1,"exp":"Poisson's ratio for steel is approximately 0.30.","exph":"स्टील के लिए पॉइसन अनुपात ≈ 0.30 है।"},
        {"q":"Bernoulli's equation is based on?","qh":"बर्नूली समीकरण किस पर आधारित है?","opts":["Newton's Law","Conservation of energy","Conservation of mass","Both A and B"],"ans":1,"exp":"Bernoulli's equation is based on conservation of energy for fluid flow.","exph":"बर्नूली समीकरण ऊर्जा संरक्षण पर आधारित है।"},
        {"q":"SI unit of viscosity?","qh":"श्यानता की SI इकाई?","opts":["Pascal","Pascal-second (Pa·s)","Newton","Joule"],"ans":1,"exp":"Dynamic viscosity is measured in Pascal-second (Pa·s).","exph":"गतिक श्यानता पास्कल-सेकंड (Pa·s) में मापी जाती है।"},
    ],
    "JE IT/Computer": [
        {"q":"Full form of CPU?","qh":"CPU का पूर्ण रूप?","opts":["Central Processing Unit","Central Program Unit","Computer Processing Unit","Core Processing Unit"],"ans":0,"exp":"CPU = Central Processing Unit — the brain of computer.","exph":"CPU = सेंट्रल प्रोसेसिंग यूनिट — कंप्यूटर का मस्तिष्क।"},
        {"q":"1 GB = ?","qh":"1 GB = ?","opts":["1000 MB","1024 MB","512 MB","2048 MB"],"ans":1,"exp":"1 GB = 1024 MB (binary system).","exph":"1 GB = 1024 MB (बाइनरी प्रणाली)।"},
        {"q":"HTML stands for?","qh":"HTML का पूर्ण रूप?","opts":["Hyper Text Markup Language","High Text Markup Language","Hyper Transfer Markup Language","None"],"ans":0,"exp":"HTML = HyperText Markup Language.","exph":"HTML = हाइपरटेक्स्ट मार्कअप लैंग्वेज।"},
        {"q":"Which is not an OS?","qh":"कौन सा OS नहीं है?","opts":["Windows","Linux","Oracle","Android"],"ans":2,"exp":"Oracle is a database management system, not an OS.","exph":"Oracle एक डेटाबेस है, OS नहीं।"},
        {"q":"WWW stands for?","qh":"WWW का पूर्ण रूप?","opts":["World Wide Web","World Web Wide","Wide World Web","World Wide Wire"],"ans":0,"exp":"WWW = World Wide Web — the internet's information system.","exph":"WWW = वर्ल्ड वाइड वेब।"},
        {"q":"Binary of decimal 10?","qh":"दशमलव 10 का बाइनरी?","opts":["1010","1100","1001","0110"],"ans":0,"exp":"10 in binary = 1010 (8+2).","exph":"10 का बाइनरी = 1010 (8+2)।"},
    ],
}

EXAM_SYLLABUS = {
    "HPAS / HPPSC":        ["HP General Knowledge","HP History","HP Geography","HP Polity & Governance","HP Economy & Agriculture","General Intelligence","Mathematics (Basic)"],
    "HP Police":            ["HP General Knowledge","HP History","General Intelligence","Mathematics (Basic)","Current Affairs HP"],
    "Patwari":              ["HP General Knowledge","HP Geography","HP Economy & Agriculture","Mathematics (Basic)","General Intelligence"],
    "HP TET":               ["HP General Knowledge","Mathematics (Basic)","General Intelligence"],
    "Forest Guard":         ["HP General Knowledge","HP Geography","HP Economy & Agriculture","Current Affairs HP"],
    "Clerk / JOA IT":       ["HP General Knowledge","General Intelligence","Mathematics (Basic)","Current Affairs HP","JE IT/Computer"],
    "JE Civil":             ["JE Civil Engineering","HP General Knowledge","Mathematics (Basic)","General Intelligence"],
    "JE Electrical":        ["JE Electrical Engineering","HP General Knowledge","Mathematics (Basic)","General Intelligence"],
    "JE Mechanical":        ["JE Mechanical Engineering","HP General Knowledge","Mathematics (Basic)","General Intelligence"],
    "JE IT":                ["JE IT/Computer","HP General Knowledge","Mathematics (Basic)","General Intelligence"],
}

PLANS = {
    "Free":    {"price": 0,    "days": 0,   "features": ["5 quiz/day","Basic subjects","AI Chat (5/day)"]},
    "Basic":   {"price": 99,   "days": 30,  "features": ["Unlimited quiz","All subjects","AI Chat unlimited","Mock tests"]},
    "Premium": {"price": 299,  "days": 90,  "features": ["Everything in Basic","JE special topics","Progress analytics","Priority AI","Certificate"]},
}

# =============================================================
# SESSION STATE
# =============================================================
for _k, _v in {
    "lang": "en", "user": None, "page": "home",
    "quiz_q": [], "quiz_idx": 0, "quiz_score": 0, "quiz_answers": [], "quiz_start": None, "quiz_done": False,
    "mock_q": [], "mock_idx": 0, "mock_score": 0, "mock_answers": [], "mock_start": None, "mock_done": False,
    "chat_history": [], "progress": {}, "daily_answers": [],
    "daily_q": [], "daily_done": False, "streak": 0, "total_solved": 0,
}.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v

L = LANG[st.session_state.lang]  # current language strings

# =============================================================
# USER DB HELPERS
# =============================================================
DB = "hp_users.json"
if not os.path.exists(DB):
    json.dump({"admin": {"password":"admin123","role":"admin","status":"active","expiry":"2099-12-31","plan":"Premium","name":"Admin","email":"admin@hp.com","phone":"","exam":"","joined":str(datetime.date.today())}}, open(DB,"w"))
try:    users = json.load(open(DB))
except: users = {}

def save_users():
    json.dump(users, open(DB,"w"), indent=2)

def get_user_file(u): return f"hp_progress_{u}.json"

def load_progress(u):
    fp = get_user_file(u)
    if not os.path.exists(fp): return {"progress":{},"streak":0,"total_solved":0,"daily_done":"","pnl":[]}
    try:    return json.load(open(fp))
    except: return {"progress":{},"streak":0,"total_solved":0,"daily_done":"","pnl":[]}

def save_progress_file(u):
    fp = get_user_file(u)
    json.dump({"progress": st.session_state.progress,
               "streak": st.session_state.streak,
               "total_solved": st.session_state.total_solved,
               "daily_done": str(datetime.date.today()),}, open(fp,"w"), indent=2)

# =============================================================
# AI CHATBOT
# =============================================================
def ask_ai(q):
    sys = ("You are an expert on Himachal Pradesh Government exams and engineering topics. "
           "Answer clearly and helpfully. For HP GK questions give accurate facts. "
           "For JE technical questions give precise engineering answers. "
           "Respond in the same language as the question (Hindi/English/Hinglish).")
    try:
        r = requests.post("https://api.anthropic.com/v1/messages",
            headers={"Content-Type":"application/json"},
            json={"model":"claude-sonnet-4-20250514","max_tokens":800,
                  "system":sys,"messages":[{"role":"user","content":q}]}, timeout=25)
        for b in r.json().get("content",[]):
            if b.get("type")=="text": return b["text"]
    except Exception as e:
        return f"Error: {e}"
    return "Could not get response."

# =============================================================
# CSS
# =============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=DM+Sans:wght@400;500&display=swap');
.stApp{font-family:'DM Sans',sans-serif;}
.hero{background:linear-gradient(135deg,#1a237e 0%,#283593 60%,#1565c0 100%);
  border-radius:16px;padding:28px 32px;margin-bottom:20px;color:white;
  box-shadow:0 8px 32px rgba(26,35,126,0.3);}
.hero-title{font-family:'Rajdhani',sans-serif;font-size:32px;font-weight:700;margin-bottom:6px;}
.stat-card{background:white;border-radius:12px;padding:16px;text-align:center;
  box-shadow:0 2px 12px rgba(0,0,0,0.08);border-left:4px solid #1565c0;}
.stat-num{font-family:'Rajdhani',sans-serif;font-size:28px;font-weight:700;color:#1565c0;}
.stat-lbl{font-size:11px;color:#666;text-transform:uppercase;letter-spacing:.05em;}
.q-box{background:white;border-radius:16px;padding:28px;
  box-shadow:0 4px 20px rgba(0,0,0,0.1);margin-bottom:16px;}
.q-text{font-size:18px;font-weight:600;color:#1a237e;margin-bottom:20px;line-height:1.5;}
.exp-box{background:#e3f2fd;border-left:4px solid #1565c0;
  border-radius:8px;padding:12px 16px;margin-top:12px;font-size:13px;color:#1a237e;}
.result-card{background:linear-gradient(135deg,#1a237e,#1565c0);
  border-radius:16px;padding:32px;text-align:center;color:white;
  box-shadow:0 8px 32px rgba(26,35,126,0.3);}
.plan-card{background:white;border-radius:16px;padding:24px;
  box-shadow:0 4px 20px rgba(0,0,0,0.1);text-align:center;}
.plan-price{font-family:'Rajdhani',sans-serif;font-size:40px;font-weight:700;color:#1565c0;}
.chat-user{background:#1565c0;color:white;border-radius:16px 16px 4px 16px;
  padding:12px 16px;margin:8px 0;max-width:80%;margin-left:auto;font-size:14px;}
.chat-ai{background:white;color:#1a237e;border-radius:16px 16px 16px 4px;
  padding:12px 16px;margin:8px 0;max-width:85%;
  box-shadow:0 2px 8px rgba(0,0,0,0.1);font-size:14px;}
.prog-bar-bg{background:#e0e0e0;border-radius:99px;height:10px;margin-top:4px;}
.prog-bar{background:linear-gradient(90deg,#1565c0,#42a5f5);border-radius:99px;height:10px;}
.badge{display:inline-block;padding:3px 10px;border-radius:99px;font-size:11px;font-weight:600;}
.badge-free{background:#e8f5e9;color:#2e7d32;}
.badge-basic{background:#e3f2fd;color:#1565c0;}
.badge-premium{background:#fff8e1;color:#f57f17;}
</style>""", unsafe_allow_html=True)

# =============================================================
# SIDEBAR
# =============================================================
with st.sidebar:
    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#1a237e,#1565c0);padding:16px;border-radius:12px;text-align:center;margin-bottom:12px;'>
    <div style='font-family:Rajdhani;font-size:20px;font-weight:700;color:white;'>🏔️ HP Exam Bot</div>
    <div style='font-size:10px;color:rgba(255,255,255,0.7);'>Free AI Preparation Platform</div>
    </div>""", unsafe_allow_html=True)

    # Language toggle
    if st.button(L["lang_toggle"], use_container_width=True):
        st.session_state.lang = "hi" if st.session_state.lang=="en" else "en"; st.rerun()

    st.markdown("---")

    if st.session_state.user:
        u = st.session_state.user
        udata = users.get(u, {})
        plan = udata.get("plan","Free")
        st.markdown(f"👤 **{udata.get('name', u)}**")
        st.markdown(f"<span class='badge badge-{plan.lower()}'>{plan} Plan</span>", unsafe_allow_html=True)
        if st.button(L["logout"], use_container_width=True):
            save_progress_file(u)
            st.session_state.user = None; st.session_state.page = "home"; st.rerun()
        st.markdown("---")

        nav_items = {
            f"🏠 {L['home']}":           "home",
            f"📝 {L['quiz']}":           "quiz",
            f"🎯 {L['mock']}":           "mock",
            f"🤖 {L['chat']}":           "chat",
            f"📊 {L['progress']}":       "progress",
            f"📚 {L['syllabus']}":       "syllabus",
            f"📅 {L['daily']}":          "daily",
            f"💰 {L['payment_title']}":  "payment",
        }
        if udata.get("role") == "admin":
            nav_items[f"🛠️ {L['admin']}"] = "admin"

        for label, pid in nav_items.items():
            active = st.session_state.page == pid
            if st.button(label, use_container_width=True, key=f"nav_{pid}",
                         type="primary" if active else "secondary"):
                st.session_state.page = pid; st.rerun()
    else:
        if st.button(f"🔐 {L['login']}", use_container_width=True, type="primary"):
            st.session_state.page = "login"; st.rerun()
        if st.button(f"📝 {L['signup']}", use_container_width=True):
            st.session_state.page = "signup"; st.rerun()

    if st.session_state.user:
        st.markdown("---")
        ts = st.session_state.total_solved
        st.markdown(f"""<div style='background:white;border-radius:10px;padding:10px;text-align:center;'>
        <div style='font-size:11px;color:#666;'>Questions Solved</div>
        <div style='font-family:Rajdhani;font-size:24px;font-weight:700;color:#1565c0;'>{ts}</div>
        <div style='font-size:11px;color:#666;margin-top:4px;'>🔥 Streak: {st.session_state.streak} days</div>
        </div>""", unsafe_allow_html=True)

# =============================================================
# LOGIN PAGE
# =============================================================
if st.session_state.page == "login":
    st.title(f"🔐 {L['login']}")
    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("### Login to your account")
        u = st.text_input(L["username"], key="li_u")
        p = st.text_input(L["password"], type="password", key="li_p")
        if st.button(L["login_btn"], type="primary", use_container_width=True):
            users = json.load(open(DB)) if os.path.exists(DB) else {}
            if u in users and users[u]["password"] == p:
                if users[u].get("status") != "active":
                    st.error(L["account_pending"])
                else:
                    exp = users[u].get("expiry","2099-12-31")
                    if users[u].get("plan","Free") != "Free" and datetime.date.today() > datetime.datetime.strptime(exp,"%Y-%m-%d").date():
                        st.error(L["account_expired"])
                    else:
                        st.session_state.user = u
                        saved = load_progress(u)
                        st.session_state.progress     = saved.get("progress",{})
                        st.session_state.streak       = saved.get("streak",0)
                        st.session_state.total_solved = saved.get("total_solved",0)
                        st.session_state.page = "home"; st.rerun()
            else:
                st.error(L["invalid_login"])
        st.markdown("---")
        st.caption("Don't have an account?")
        if st.button(f"Create Account — {L['signup']}", use_container_width=True):
            st.session_state.page = "signup"; st.rerun()

    with col2:
        st.markdown("""
        <div style='background:linear-gradient(135deg,#1a237e,#1565c0);border-radius:16px;padding:32px;color:white;'>
        <div style='font-family:Rajdhani;font-size:22px;font-weight:700;margin-bottom:16px;'>🏔️ HP Exam AI Bot</div>
        <div style='font-size:14px;opacity:0.85;line-height:1.8;'>
        ✅ HPAS · HPPSC · Police · Patwari<br>
        ✅ TET · Forest Guard · Clerk<br>
        ✅ JE Civil / Electrical / Mechanical / IT<br>
        ✅ Hindi & English both<br>
        ✅ AI Chatbot for instant answers<br>
        ✅ Free forever basic plan
        </div>
        </div>""", unsafe_allow_html=True)
    st.stop()

# =============================================================
# SIGNUP PAGE
# =============================================================
elif st.session_state.page == "signup":
    st.title(f"📝 {L['signup']}")
    col1, col2 = st.columns([1,1])
    with col1:
        st.markdown("### Create your free account")
        s_name  = st.text_input("Full Name / पूरा नाम *")
        s_user  = st.text_input(f"{L['username']} *", placeholder="e.g. RajeshHP2024")
        s_pass  = st.text_input(f"{L['password']} *", type="password")
        s_email = st.text_input(f"{L['email']} *", placeholder="your@email.com")
        s_phone = st.text_input(f"{L['phone']}", placeholder="98XXXXXXXX")
        s_exam  = st.selectbox(f"{L['exam_target']}", list(EXAM_SYLLABUS.keys()))
        s_lang  = st.selectbox("Preferred Language / भाषा", ["English","Hindi"])

        if st.button(L["signup_btn"], type="primary", use_container_width=True):
            users = json.load(open(DB)) if os.path.exists(DB) else {}
            if not s_name or not s_user or not s_pass or not s_email:
                st.error("Please fill all required fields (*)")
            elif s_user in users:
                st.warning(f"Username '{s_user}' already taken. Try another.")
            else:
                users[s_user] = {
                    "password": s_pass, "name": s_name, "email": s_email,
                    "phone": s_phone, "exam": s_exam, "lang": s_lang.lower(),
                    "role": "user", "status": "active",
                    "plan": "Free", "expiry": "2099-12-31",
                    "joined": str(datetime.date.today()),
                }
                save_users()
                st.success(f"✅ Account created! Welcome {s_name}. Please login.")
                st.session_state.page = "login"; st.rerun()

    with col2:
        st.markdown("### 📋 Plans Available")
        for plan, info in PLANS.items():
            badge = f"badge-{plan.lower()}"
            price = f"₹{info['price']}/mo" if info["price"] > 0 else "FREE"
            st.markdown(f"""
            <div class='plan-card' style='margin-bottom:12px;'>
            <span class='badge badge-{plan.lower()}'>{plan}</span>
            <div class='plan-price'>{price}</div>
            <div style='font-size:12px;color:#666;text-align:left;margin-top:8px;'>
            {"<br>".join("✅ "+f for f in info["features"])}</div>
            </div>""", unsafe_allow_html=True)
    st.stop()

# ── Force login for non-public pages ──────────────────────────
if not st.session_state.user and st.session_state.page not in ["home","login","signup"]:
    st.warning("Please login to access this feature.")
    if st.button("Go to Login", type="primary"):
        st.session_state.page = "login"; st.rerun()
    st.stop()

# =============================================================
# HOME PAGE
# =============================================================
if st.session_state.page == "home":
    st.markdown(f"""
    <div class='hero'>
        <div class='hero-title'>🏔️ {L['title']}</div>
        <div style='font-size:14px;opacity:0.85;'>{L['subtitle']}</div>
        <div style='margin-top:12px;display:flex;gap:8px;flex-wrap:wrap;'>
            <span style='background:rgba(255,255,255,0.2);padding:3px 12px;border-radius:99px;font-size:11px;'>500+ MCQ</span>
            <span style='background:rgba(255,255,255,0.2);padding:3px 12px;border-radius:99px;font-size:11px;'>AI Chatbot</span>
            <span style='background:rgba(255,255,255,0.2);padding:3px 12px;border-radius:99px;font-size:11px;'>Hindi + English</span>
            <span style='background:rgba(255,255,255,0.2);padding:3px 12px;border-radius:99px;font-size:11px;'>JE Engineering</span>
            <span style='background:rgba(255,255,255,0.2);padding:3px 12px;border-radius:99px;font-size:11px;'>Free Forever</span>
        </div>
    </div>""", unsafe_allow_html=True)

    total_q = sum(len(v) for v in QUESTION_BANK.values())
    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(f"<div class='stat-card'><div class='stat-num'>{total_q}+</div><div class='stat-lbl'>Questions</div></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='stat-card'><div class='stat-num'>{len(EXAM_SYLLABUS)}</div><div class='stat-lbl'>Exams</div></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='stat-card'><div class='stat-num'>{len(QUESTION_BANK)}</div><div class='stat-lbl'>Subjects</div></div>", unsafe_allow_html=True)
    c4.markdown(f"<div class='stat-card'><div class='stat-num'>AI</div><div class='stat-lbl'>Chatbot</div></div>", unsafe_allow_html=True)

    st.markdown("### 🎯 Select Your Exam")
    exam_icons = {"HPAS / HPPSC":"🏛️","HP Police":"👮","Patwari":"📋","HP TET":"👩‍🏫","Forest Guard":"🌲","Clerk / JOA IT":"💻","JE Civil":"🏗️","JE Electrical":"⚡","JE Mechanical":"⚙️","JE IT":"🖥️"}
    cols = st.columns(5)
    for i, exam in enumerate(EXAM_SYLLABUS.keys()):
        with cols[i % 5]:
            if st.button(f"{exam_icons.get(exam,'📚')}\n{exam}", use_container_width=True, key=f"home_{exam}"):
                if not st.session_state.user:
                    st.session_state.page = "login"; st.rerun()
                else:
                    st.session_state.quiz_q = []; st.session_state.page = "quiz"; st.rerun()

    if not st.session_state.user:
        st.markdown("---")
        col1, col2 = st.columns(2)
        if col1.button(f"🔐 {L['login']} — Existing User", use_container_width=True, type="primary"):
            st.session_state.page = "login"; st.rerun()
        if col2.button(f"📝 {L['signup']} — New User (Free)", use_container_width=True):
            st.session_state.page = "signup"; st.rerun()

# =============================================================
# QUICK QUIZ
# =============================================================
elif st.session_state.page == "quiz":
    st.markdown(f"## 📝 {L['quiz']}")
    lang = st.session_state.lang

    if not st.session_state.quiz_q:
        c1,c2 = st.columns(2)
        exam_choice = c1.selectbox("Select Exam", ["Custom"]+list(EXAM_SYLLABUS.keys()))
        n_q = c2.selectbox(L["questions"], [5,10,15,20], index=1)

        if exam_choice == "Custom":
            selected_subs = st.multiselect(L["subjects"], list(QUESTION_BANK.keys()), default=list(QUESTION_BANK.keys())[:2])
        else:
            selected_subs = EXAM_SYLLABUS[exam_choice]
            st.info(f"📚 {', '.join(selected_subs)}")

        if st.button(f"🚀 {L['start_quiz']}", type="primary", use_container_width=True):
            pool = []
            for s in (selected_subs if selected_subs else []):
                pool.extend([(s,q) for q in QUESTION_BANK.get(s,[])])
            random.shuffle(pool)
            st.session_state.quiz_q       = pool[:n_q]
            st.session_state.quiz_idx     = 0
            st.session_state.quiz_score   = 0
            st.session_state.quiz_answers = []
            st.session_state.quiz_done    = False
            st.session_state.quiz_start   = time.time()
            st.rerun()

    elif st.session_state.quiz_done:
        score = st.session_state.quiz_score
        total = len(st.session_state.quiz_q)
        pct   = int(score/total*100)
        tt    = int(time.time()-st.session_state.quiz_start)
        emoji = "🏆" if pct>=80 else ("👍" if pct>=60 else "📚")
        st.markdown(f"""<div class='result-card'>
        <div style='font-size:40px;'>{emoji}</div>
        <div style='font-family:Rajdhani;font-size:36px;font-weight:700;'>{score}/{total}</div>
        <div style='font-size:18px;opacity:0.85;'>{pct}% {L['score']}</div>
        <div style='font-size:13px;opacity:0.6;margin-top:6px;'>⏱️ {tt//60}m {tt%60}s</div>
        </div>""", unsafe_allow_html=True)

        st.markdown(f"### 📋 Review")
        for i,(subj,q) in enumerate(st.session_state.quiz_q):
            given   = st.session_state.quiz_answers[i] if i < len(st.session_state.quiz_answers) else -1
            correct = q["ans"]
            ok      = given == correct
            qtext   = q.get("qh",q["q"]) if lang=="hi" else q["q"]
            exp     = q.get("exph",q["exp"]) if lang=="hi" else q["exp"]
            with st.expander(f"{'✅' if ok else '❌'} Q{i+1}: {qtext[:55]}..."):
                for j,opt in enumerate(q["opts"]):
                    c = "#4caf50" if j==correct else ("#f44336" if j==given else "#555")
                    st.markdown(f"<span style='color:{c};font-weight:{'600' if j==correct else '400'};'>{'✅' if j==correct else ('❌' if j==given and j!=correct else '  ')} {opt}</span>", unsafe_allow_html=True)
                st.markdown(f"<div class='exp-box'>💡 {exp}</div>", unsafe_allow_html=True)

        c1,c2 = st.columns(2)
        if c1.button(f"🔄 {L['try_again']}", use_container_width=True):
            st.session_state.quiz_q = []; st.rerun()
        if c2.button(f"🏠 {L['home']}", use_container_width=True):
            st.session_state.page="home"; st.session_state.quiz_q=[]; st.rerun()

    else:
        idx   = st.session_state.quiz_idx
        total = len(st.session_state.quiz_q)
        subj, q = st.session_state.quiz_q[idx]
        qtext = q.get("qh",q["q"]) if lang=="hi" else q["q"]
        exp   = q.get("exph",q["exp"]) if lang=="hi" else q["exp"]

        st.progress(idx/total)
        st.caption(f"Q {idx+1}/{total} | {subj} | {L['score']}: {st.session_state.quiz_score}/{idx}")
        st.markdown(f"<div class='q-box'><div class='q-text'>{qtext}</div></div>", unsafe_allow_html=True)

        answered = len(st.session_state.quiz_answers) > idx
        for j,opt in enumerate(q["opts"]):
            if answered:
                if j==q["ans"]: st.success(f"✅ {opt}")
                elif j==st.session_state.quiz_answers[idx]: st.error(f"❌ {opt}")
                else: st.write(f"  {opt}")
            else:
                if st.button(f"  {opt}", key=f"q_{idx}_{j}", use_container_width=True):
                    st.session_state.quiz_answers.append(j)
                    if j==q["ans"]: st.session_state.quiz_score+=1
                    st.rerun()

        if answered:
            st.markdown(f"<div class='exp-box'>💡 <b>{'व्याख्या' if lang=='hi' else 'Explanation'}:</b> {exp}</div>", unsafe_allow_html=True)
            if idx+1 < total:
                if st.button(f"{L['next']} ➡️", type="primary"):
                    st.session_state.quiz_idx+=1; st.rerun()
            else:
                if st.button(f"🏁 {L['see_results']}", type="primary"):
                    st.session_state.total_solved += total
                    if st.session_state.user: save_progress_file(st.session_state.user)
                    st.session_state.quiz_done = True; st.rerun()

# =============================================================
# MOCK TEST
# =============================================================
elif st.session_state.page == "mock":
    st.markdown(f"## 🎯 {L['mock']}")
    lang = st.session_state.lang

    if not st.session_state.mock_q:
        c1,c2 = st.columns(2)
        exam = c1.selectbox("Exam", list(EXAM_SYLLABUS.keys()))
        n_m  = c2.selectbox(L["questions"], [20,30,50], index=1)
        st.info(f"📋 {', '.join(EXAM_SYLLABUS[exam])}")
        if st.button(f"🎯 Start Mock Test", type="primary", use_container_width=True):
            pool=[]
            for s in EXAM_SYLLABUS[exam]:
                pool.extend([(s,q) for q in QUESTION_BANK.get(s,[])])
            random.shuffle(pool)
            st.session_state.mock_q=pool[:n_m]; st.session_state.mock_idx=0
            st.session_state.mock_score=0; st.session_state.mock_answers=[]
            st.session_state.mock_done=False; st.session_state.mock_start=time.time(); st.rerun()

    elif st.session_state.mock_done:
        score=st.session_state.mock_score; total=len(st.session_state.mock_q)
        pct=int(score/total*100); tt=int(time.time()-st.session_state.mock_start)
        st.markdown(f"""<div class='result-card'>
        <div style='font-family:Rajdhani;font-size:48px;font-weight:700;'>{pct}%</div>
        <div style='font-size:18px;margin:6px 0;'>{'PASS ✅' if pct>=50 else 'FAIL ❌'}</div>
        <div style='display:flex;gap:20px;justify-content:center;font-size:14px;opacity:0.8;'>
        <span>✅ {score}</span><span>❌ {total-score}</span><span>⏱️ {tt//60}m {tt%60}s</span>
        </div></div>""", unsafe_allow_html=True)
        if st.button("🔄 New Test", use_container_width=True):
            st.session_state.mock_q=[]; st.rerun()

    else:
        idx=st.session_state.mock_idx; total=len(st.session_state.mock_q)
        subj,q=st.session_state.mock_q[idx]
        qtext=q.get("qh",q["q"]) if lang=="hi" else q["q"]
        elapsed=int(time.time()-st.session_state.mock_start)
        c1,c2,c3=st.columns([3,2,1])
        c1.progress(idx/total); c1.caption(f"Q {idx+1}/{total} | {subj}")
        c2.markdown(f"<div style='background:#fff3e0;border:2px solid #ff9800;border-radius:8px;padding:8px;text-align:center;font-family:Rajdhani;font-size:22px;font-weight:700;color:#e65100;'>⏱️ {elapsed//60:02d}:{elapsed%60:02d}</div>", unsafe_allow_html=True)
        if c3.button(L["submit_test"]): st.session_state.mock_done=True; st.rerun()
        st.markdown(f"<div class='q-box'><div class='q-text'>{qtext}</div></div>", unsafe_allow_html=True)
        answered=len(st.session_state.mock_answers)>idx
        for j,opt in enumerate(q["opts"]):
            if not answered:
                if st.button(f"  {opt}", key=f"m_{idx}_{j}", use_container_width=True):
                    st.session_state.mock_answers.append(j)
                    if j==q["ans"]: st.session_state.mock_score+=1; st.rerun()
            else:
                if j==q["ans"]: st.success(f"✅ {opt}")
                elif j==st.session_state.mock_answers[idx]: st.error(f"❌ {opt}")
                else: st.write(f"  {opt}")
        if answered:
            if idx+1<total:
                if st.button(f"{L['next']} ➡️", type="primary"): st.session_state.mock_idx+=1; st.rerun()
            else:
                if st.button(f"🏁 {L['view_results']}", type="primary"): st.session_state.mock_done=True; st.rerun()

# =============================================================
# AI CHATBOT
# =============================================================
elif st.session_state.page == "chat":
    st.markdown(f"## 🤖 {L['chat']}")
    st.caption(L["ask_anything"])
    lang = st.session_state.lang

    suggs_en = ["HP ka CM kaun hai?","HPAS exam pattern?","JE Civil syllabus?","HP history important topics","Patwari maths tips","Forest Guard preparation guide"]
    suggs_hi = ["HP के CM कौन हैं?","HPAS परीक्षा पैटर्न?","JE Civil सिलेबस?","HP इतिहास महत्वपूर्ण विषय","पटवारी गणित टिप्स","फॉरेस्ट गार्ड तैयारी"]
    suggs = suggs_hi if lang=="hi" else suggs_en

    st.markdown(f"**💡 {L['suggested']}:**")
    sc = st.columns(3)
    for i,s in enumerate(suggs):
        if sc[i%3].button(s, key=f"sg_{i}"):
            st.session_state.chat_history.append({"role":"user","content":s})
            with st.spinner("🤖 AI thinking..."):
                st.session_state.chat_history.append({"role":"ai","content":ask_ai(s)})
            st.rerun()

    st.markdown("---")
    for msg in st.session_state.chat_history:
        if msg["role"]=="user":
            st.markdown(f"<div class='chat-user'>👤 {msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-ai'>🤖 {msg['content']}</div>", unsafe_allow_html=True)

    user_inp = st.chat_input(L["ask_anything"])
    if user_inp:
        st.session_state.chat_history.append({"role":"user","content":user_inp})
        with st.spinner("🤖 Thinking..."):
            st.session_state.chat_history.append({"role":"ai","content":ask_ai(user_inp)})
        st.rerun()

    if st.session_state.chat_history:
        if st.button(f"🗑️ {L['clear_chat']}"): st.session_state.chat_history=[]; st.rerun()

# =============================================================
# PROGRESS
# =============================================================
elif st.session_state.page == "progress":
    st.markdown(f"## 📊 {L['progress']}")
    prog = st.session_state.progress
    if not prog:
        st.info(L["no_progress"])
        if st.button(L["start_quiz"], type="primary"):
            st.session_state.page="quiz"; st.rerun()
    else:
        tc=sum(v["correct"] for v in prog.values()); tq=sum(v["total"] for v in prog.values())
        op=int(tc/tq*100) if tq else 0
        c1,c2,c3=st.columns(3)
        c1.metric("Total Questions",tq); c2.metric("Correct",tc); c3.metric("Accuracy",f"{op}%")
        st.markdown("### Subject-wise Performance")
        for subj,stats in prog.items():
            p=int(stats["correct"]/stats["total"]*100) if stats["total"] else 0
            col="#4caf50" if p>=70 else ("#ff9800" if p>=50 else "#f44336")
            st.markdown(f"""<div style='background:white;border-radius:10px;padding:12px;margin-bottom:8px;box-shadow:0 2px 8px rgba(0,0,0,0.08);'>
            <div style='display:flex;justify-content:space-between;'><span style='font-weight:600;color:#1a237e;'>{subj}</span><span style='font-weight:700;color:{col};'>{p}%</span></div>
            <div class='prog-bar-bg'><div class='prog-bar' style='width:{p}%;background:{col};'></div></div>
            <div style='font-size:11px;color:#888;margin-top:3px;'>{stats["correct"]}/{stats["total"]} correct</div>
            </div>""", unsafe_allow_html=True)
        weak=[s for s,v in prog.items() if v["total"]>0 and v["correct"]/v["total"]<0.5]
        if weak:
            st.warning(f"⚠️ {L['weak_areas']}: {', '.join(weak)}")
            if st.button(L["practice_weak"],type="primary"):
                pool=[]
                for s in weak: pool.extend([(s,q) for q in QUESTION_BANK.get(s,[])])
                random.shuffle(pool)
                st.session_state.quiz_q=pool[:10]; st.session_state.quiz_idx=0
                st.session_state.quiz_score=0; st.session_state.quiz_answers=[]
                st.session_state.quiz_done=False; st.session_state.quiz_start=time.time()
                st.session_state.page="quiz"; st.rerun()

# =============================================================
# SYLLABUS
# =============================================================
elif st.session_state.page == "syllabus":
    st.markdown(f"## 📚 {L['syllabus']}")
    lang = st.session_state.lang
    exam = st.selectbox("Select Exam", list(EXAM_SYLLABUS.keys()))
    subjects = EXAM_SYLLABUS[exam]
    total_q = sum(len(QUESTION_BANK.get(s,[])) for s in subjects)
    st.success(f"✅ **{exam}** — {len(subjects)} subjects · {total_q} questions")

    patterns = {
        "HPAS / HPPSC":  "Prelims: 200 MCQ (2 hrs) | Mains: Descriptive | Interview",
        "HP Police":     "Written: 100 MCQ (2 hrs) + Physical Efficiency Test",
        "Patwari":       "100 MCQ — HP GK, Revenue Laws, Math, Hindi, Computer",
        "HP TET":        "150 MCQ — Child Development, Languages, Subject Knowledge",
        "Forest Guard":  "100 MCQ — GK, Science, Environment, Math, HP GK",
        "Clerk / JOA IT":"100 MCQ — GK, Computer, Math, Language",
        "JE Civil":      "120 MCQ — Civil Engg, GK, Math, Reasoning | 2 hrs",
        "JE Electrical": "120 MCQ — Electrical Engg, GK, Math, Reasoning | 2 hrs",
        "JE Mechanical": "120 MCQ — Mechanical Engg, GK, Math, Reasoning | 2 hrs",
        "JE IT":         "120 MCQ — Computer/IT, GK, Math, Reasoning | 2 hrs",
    }
    if exam in patterns:
        st.info(f"📋 **Pattern:** {patterns[exam]}")

    for subj in subjects:
        qs = QUESTION_BANK.get(subj,[])
        with st.expander(f"📖 {subj} — {len(qs)} questions"):
            for q in qs[:3]:
                qt = q.get("qh",q["q"]) if lang=="hi" else q["q"]
                st.markdown(f"• {qt}")
            if len(qs)>3: st.caption(f"...+{len(qs)-3} more questions")
            if st.button(f"Practice {subj}", key=f"prac_{subj}"):
                pairs=[(subj,q) for q in qs]; random.shuffle(pairs)
                st.session_state.quiz_q=pairs[:10]; st.session_state.quiz_idx=0
                st.session_state.quiz_score=0; st.session_state.quiz_answers=[]
                st.session_state.quiz_done=False; st.session_state.quiz_start=time.time()
                st.session_state.page="quiz"; st.rerun()

# =============================================================
# DAILY QUIZ
# =============================================================
elif st.session_state.page == "daily":
    st.markdown(f"## 📅 {L['daily']}")
    lang = st.session_state.lang
    today = str(datetime.date.today())

    if not st.session_state.daily_q:
        pool=[]
        for s,qs in QUESTION_BANK.items(): pool.extend([(s,q) for q in qs])
        random.seed(int(today.replace("-","")))
        st.session_state.daily_q = random.sample(pool, min(10,len(pool)))
        st.session_state.daily_answers=[]
        st.session_state.daily_done=False

    st.info(f"📅 {today} | 10 questions from all subjects")
    d_idx=len(st.session_state.daily_answers)

    if st.session_state.daily_done or d_idx >= 10:
        score=sum(1 for i,(_,q) in enumerate(st.session_state.daily_q)
                  if i<len(st.session_state.daily_answers) and st.session_state.daily_answers[i]==q["ans"])
        pct=int(score/10*100)
        st.session_state.streak+=1
        st.markdown(f"""<div class='result-card'>
        <div style='font-size:36px;'>{'🏆' if pct>=80 else '👍'}</div>
        <div style='font-family:Rajdhani;font-size:36px;font-weight:700;'>{score}/10</div>
        <div>{pct}% — Daily Complete!</div>
        <div style='margin-top:6px;font-size:14px;opacity:0.7;'>🔥 {L['streak']}: {st.session_state.streak} days</div>
        </div>""", unsafe_allow_html=True)
        if st.button("📝 More Practice"): st.session_state.page="quiz"; st.rerun()
    else:
        subj,q=st.session_state.daily_q[d_idx]
        qtext=q.get("qh",q["q"]) if lang=="hi" else q["q"]
        st.progress(d_idx/10)
        st.caption(f"Q {d_idx+1}/10 | {subj}")
        st.markdown(f"<div class='q-box'><div class='q-text'>{qtext}</div></div>", unsafe_allow_html=True)
        for j,opt in enumerate(q["opts"]):
            if st.button(opt, key=f"dq_{d_idx}_{j}", use_container_width=True):
                st.session_state.daily_answers.append(j)
                if len(st.session_state.daily_answers)>=10: st.session_state.daily_done=True
                st.rerun()

# =============================================================
# PAYMENT PAGE
# =============================================================
elif st.session_state.page == "payment":
    st.markdown(f"## 💰 {L['payment_title']}")
    st.caption("Upgrade your account for unlimited access to all features")

    c1,c2,c3 = st.columns(3)
    plan_cols = [c1, c2, c3]
    upi_id = "bhardwaj.rishu04@oksbi"

    for i, (plan, info) in enumerate(PLANS.items()):
        with plan_cols[i]:
            price_label = f"₹{info['price']}/mo" if info["price"]>0 else "FREE"
            border = "2px solid #1565c0" if plan=="Premium" else "1px solid #e0e0e0"
            st.markdown(f"""
            <div class='plan-card' style='border:{border};'>
            <span class='badge badge-{plan.lower()}'>{plan}</span>
            <div class='plan-price'>{price_label}</div>
            <div style='font-size:12px;color:#444;text-align:left;margin:12px 0;line-height:1.8;'>
            {"<br>".join("✅ "+f for f in info["features"])}</div>
            </div>""", unsafe_allow_html=True)

            if info["price"] > 0:
                msg = urllib.parse.quote(f"HP Exam Bot {plan} Plan ₹{info['price']}")
                wa_link = f"https://wa.me/919805184822?text={msg}"
                upi_link = f"upi://pay?pa={upi_id}&pn=HP+Exam+Bot&am={info['price']}&cu=INR&tn={plan}+Plan"
                st.markdown(f"""
                <div style='margin-top:10px;'>
                <a href='{upi_link}' style='display:block;background:#1565c0;color:white;padding:10px;
                border-radius:8px;text-align:center;font-weight:600;text-decoration:none;margin-bottom:6px;'>
                💳 Pay ₹{info['price']} via UPI</a>
                <a href='{wa_link}' target='_blank'
                style='display:block;background:#25d366;color:white;padding:10px;
                border-radius:8px;text-align:center;font-weight:600;text-decoration:none;'>
                📱 Order on WhatsApp</a>
                </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📲 Payment Instructions")
    st.markdown(f"""
    1. Click **Pay via UPI** or scan QR code
    2. UPI ID: **`{upi_id}`**
    3. After payment send screenshot on WhatsApp: **+91 98051 84822**
    4. Your account will be upgraded within **1 hour**

    **Plans:** Basic ₹99/mo (30 days) | Premium ₹299 (90 days)
    """)

    col1,col2 = st.columns(2)
    wa_general = urllib.parse.quote("Hi, I want to buy HP Exam Bot subscription. Please activate my account.")
    col1.markdown(f"<a href='https://wa.me/919805184822?text={wa_general}' target='_blank' style='display:block;background:#25d366;color:white;padding:12px;border-radius:8px;text-align:center;font-weight:600;text-decoration:none;'>📱 WhatsApp for Help</a>", unsafe_allow_html=True)
    col2.markdown(f"<a href='mailto:bhardwaj.rishu04@gmail.com?subject=HP Exam Bot Subscription' style='display:block;background:#1565c0;color:white;padding:12px;border-radius:8px;text-align:center;font-weight:600;text-decoration:none;'>📧 Email Us</a>", unsafe_allow_html=True)

# =============================================================
# ADMIN PORTAL
# =============================================================
elif st.session_state.page == "admin":
    if not st.session_state.user or users.get(st.session_state.user,{}).get("role") != "admin":
        st.error("❌ Admin access only"); st.stop()

    users = json.load(open(DB)) if os.path.exists(DB) else {}
    st.title(f"🛠️ {L['admin']} — HP Exam Bot")

    all_u  = [u for u in users if u!="admin"]
    active = [u for u in all_u if users[u].get("status")=="active"]
    pending= [u for u in all_u if users[u].get("status")=="pending"]

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("👥 Total Users",    len(all_u))
    c2.metric("✅ Active",         len(active))
    c3.metric("⏳ Pending",        len(pending))
    c4.metric("💰 Paid Users",     len([u for u in all_u if users[u].get("plan","Free")!="Free"]))
    st.markdown("---")

    tab1,tab2,tab3,tab4 = st.tabs(["➕ Add User","👥 All Users","📊 Dashboard","⚙️ Settings"])

    with tab1:
        st.subheader("Add / Upgrade User")
        with st.form("admin_add"):
            fc1,fc2 = st.columns(2)
            a_name  = fc1.text_input("Full Name *")
            a_user  = fc2.text_input("Username *")
            a_pass  = fc1.text_input("Password *", type="password")
            a_email = fc2.text_input("Email")
            a_phone = fc1.text_input("Phone")
            a_exam  = fc2.selectbox("Target Exam", list(EXAM_SYLLABUS.keys()))
            a_plan  = fc1.selectbox("Plan", ["Free","Basic","Premium"])
            a_days  = fc2.number_input("Days", 1, 365, 30)
            a_txn   = fc1.text_input("UPI Txn ID")
            submitted = st.form_submit_button("✅ Create / Upgrade Account", type="primary", use_container_width=True)

        if submitted:
            if not a_user or not a_pass or not a_name:
                st.error("Fill required fields")
            else:
                expiry = str(datetime.date.today() + datetime.timedelta(days=int(a_days)))
                users[a_user] = {
                    "password": a_pass, "name": a_name, "email": a_email,
                    "phone": a_phone, "exam": a_exam, "role": "user",
                    "status": "active", "plan": a_plan, "expiry": expiry,
                    "txn_id": a_txn, "joined": str(datetime.date.today()),
                }
                save_users()
                st.success(f"✅ User '{a_user}' created/updated! Plan: {a_plan}, Expiry: {expiry}")
                # WhatsApp link
                if a_phone:
                    clean = a_phone.strip().replace(" ","")
                    if not clean.startswith("+"): clean = "+91"+clean.lstrip("0")
                    wa_parts = [f"HP Exam Bot - Account Active!",
                               f"Username: {a_user}", f"Password: {a_pass}",
                               f"Plan: {a_plan}", f"Valid: {expiry}",
                               "App: https://hp-exam-bot.streamlit.app"]
                    wa_text = urllib.parse.quote("\n".join(wa_parts))
                    st.markdown(f"""<a href='https://wa.me/{clean.replace("+","")}?text={wa_text}' target='_blank'
                    style='display:inline-block;background:#25d366;color:#000;padding:8px 18px;border-radius:6px;font-weight:700;text-decoration:none;margin-top:8px;'>
                    📲 Send Credentials on WhatsApp</a>""", unsafe_allow_html=True)

    with tab2:
        st.subheader(f"All Users ({len(all_u)})")
        search = st.text_input("🔍 Search username/name/email")
        for u in all_u:
            ud = users[u]
            search_str = u + ud.get('name','') + ud.get('email','')
            if search and search.lower() not in search_str.lower():
                continue
            exp = ud.get("expiry","?")
            try:
                dl = (datetime.datetime.strptime(exp,"%Y-%m-%d").date()-datetime.date.today()).days
                exp_label = f"⚠️ {dl}d" if dl<=7 else f"{dl}d"
            except: exp_label = exp
            with st.expander(f"{'✅' if ud.get('status')=='active' else '⏳'} {u} | {ud.get('name','?')} | {ud.get('plan','Free')} | {exp_label}"):
                cc1,cc2,cc3 = st.columns(3)
                cc1.markdown(f"📧 {ud.get('email','—')}")
                cc2.markdown(f"📱 {ud.get('phone','—')}")
                cc3.markdown(f"🎯 {ud.get('exam','—')}")
                ec1,ec2,ec3,ec4 = st.columns(4)
                new_plan = ec1.selectbox("Plan", ["Free","Basic","Premium"],
                    index=["Free","Basic","Premium"].index(ud.get("plan","Free")), key=f"plan_{u}")
                ext_d = ec2.number_input("Extend days", 1,365,30, key=f"ext_{u}")
                if ec3.button("🔄 Update", key=f"upd_{u}"):
                    cur = datetime.datetime.strptime(ud.get("expiry","2099-12-31"),"%Y-%m-%d").date()
                    users[u]["plan"] = new_plan
                    users[u]["expiry"] = str(max(cur,datetime.date.today())+datetime.timedelta(days=int(ext_d)))
                    users[u]["status"] = "active"
                    save_users(); st.success(f"Updated {u}"); st.rerun()
                if ec4.button("🗑️ Delete", key=f"del_{u}"):
                    del users[u]; save_users(); st.rerun()

    with tab3:
        st.subheader("📊 Registration Dashboard")
        today_count = sum(1 for u in all_u if users[u].get("joined")==str(datetime.date.today()))
        week_ago = str(datetime.date.today()-datetime.timedelta(days=7))
        week_count = sum(1 for u in all_u if users[u].get("joined","")>=week_ago)
        paid_count = sum(1 for u in all_u if users[u].get("plan","Free")!="Free")
        free_count = sum(1 for u in all_u if users[u].get("plan","Free")=="Free")

        dc1,dc2,dc3,dc4 = st.columns(4)
        dc1.metric("Today Signups",   today_count)
        dc2.metric("This Week",       week_count)
        dc3.metric("Paid Users",      paid_count)
        dc4.metric("Free Users",      free_count)

        st.markdown("**Exam-wise distribution:**")
        exam_dist = {}
        for u in all_u:
            ex = users[u].get("exam","Unknown")
            exam_dist[ex] = exam_dist.get(ex,0)+1
        for ex,cnt in sorted(exam_dist.items(), key=lambda x:-x[1]):
            pct = int(cnt/len(all_u)*100) if all_u else 0
            st.markdown(f"**{ex}** — {cnt} users ({pct}%)")
            st.markdown(f"<div class='prog-bar-bg'><div class='prog-bar' style='width:{pct}%;'></div></div>", unsafe_allow_html=True)

        st.markdown("**Recent Registrations:**")
        recent = sorted(all_u, key=lambda u: users[u].get("joined",""), reverse=True)[:10]
        for u in recent:
            ud = users[u]
            st.markdown(f"• **{u}** ({ud.get('name','?')}) — {ud.get('plan','Free')} — Joined: {ud.get('joined','?')}")

    with tab4:
        st.subheader("⚙️ App Settings")
        st.markdown("**UPI Payment:** `bhardwaj.rishu04@oksbi`")
        st.markdown("**WhatsApp:** +91 98051 84822")
        st.markdown("**App URL:** https://hp-exam-bot.streamlit.app")
        st.markdown("---")
        st.info("To change admin password: Edit hp_users.json file in GitHub repo, update admin password field.")

# =============================================================
# FOOTER
# =============================================================
st.markdown("---")
st.markdown("""
<div style='text-align:center;font-size:11px;color:#888;padding:8px;'>
🏔️ HP Exam AI Bot v2.0 — Free preparation for all HP Govt exams<br>
HPAS · Police · Patwari · TET · JE Civil/Electrical/Mechanical/IT · Forest Guard · Clerk
</div>""", unsafe_allow_html=True)
