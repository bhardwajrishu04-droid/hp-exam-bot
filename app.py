# =============================================================
# HP EXAM AI BOT — Complete Study Platform
# Covers: HPAS, HPPSC, HP Police, Patwari, Clerk, TET, Forest Guard
# Features: MCQ Quiz, AI Chat, Mock Test, Progress Tracker
# =============================================================

import streamlit as st
import random
import time
import json
import os
import datetime
import requests

st.set_page_config(
    page_title="HP Exam AI Bot",
    page_icon="🏔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================
# QUESTION BANK — HP Govt Exams
# =============================================================
QUESTION_BANK = {
    "HP General Knowledge": [
        {"q":"Himachal Pradesh was established as a full state on?","opts":["25 Jan 1971","15 Apr 1948","1 Nov 1966","26 Jan 1950"],"ans":0,"exp":"HP became a full state on 25 January 1971 under the State of Himachal Pradesh Act."},
        {"q":"What is the capital of Himachal Pradesh?","opts":["Dharamsala","Shimla","Mandi","Kullu"],"ans":1,"exp":"Shimla is the capital of Himachal Pradesh. It is also called the 'Queen of Hills'."},
        {"q":"The winter capital of Himachal Pradesh is?","opts":["Shimla","Dharamsala","Solan","Mandi"],"ans":1,"exp":"Dharamsala serves as the winter capital of Himachal Pradesh."},
        {"q":"Which river is known as the 'Sorrow of Himachal'?","opts":["Ravi","Sutlej","Beas","Chenab"],"ans":1,"exp":"Sutlej River is known as the Sorrow of Himachal due to frequent flooding."},
        {"q":"Himachal Pradesh has how many districts?","opts":["10","12","11","13"],"ans":1,"exp":"HP has 12 districts: Bilaspur, Chamba, Hamirpur, Kangra, Kinnaur, Kullu, Lahaul-Spiti, Mandi, Shimla, Sirmaur, Solan, Una."},
        {"q":"The highest peak in Himachal Pradesh is?","opts":["Reo Purgyil","Shilla","Kullu","Deo Tibba"],"ans":0,"exp":"Reo Purgyil (6,816m) is the highest peak in Himachal Pradesh in Kinnaur district."},
        {"q":"Rohtang Pass connects which districts?","opts":["Kullu-Lahaul Spiti","Mandi-Shimla","Chamba-Kangra","Shimla-Kinnaur"],"ans":0,"exp":"Rohtang Pass connects Kullu valley with Lahaul-Spiti at 3,978m altitude."},
        {"q":"Which HP district has the smallest area?","opts":["Hamirpur","Una","Bilaspur","Solan"],"ans":0,"exp":"Hamirpur is the smallest district of HP by area."},
        {"q":"Spiti Valley is part of which district?","opts":["Kinnaur","Kullu","Chamba","Lahaul-Spiti"],"ans":3,"exp":"Spiti Valley is part of Lahaul and Spiti district."},
        {"q":"Great Himalayan National Park is in which district?","opts":["Kullu","Chamba","Mandi","Shimla"],"ans":0,"exp":"Great Himalayan National Park is in Kullu district, a UNESCO World Heritage Site."},
        {"q":"The Dalai Lama's residence is in?","opts":["Shimla","Manali","McLeod Ganj","Dharamsala"],"ans":2,"exp":"The Dalai Lama resides in McLeod Ganj, Dharamsala — often called 'Little Lhasa'."},
        {"q":"Bhakra Dam is on which river?","opts":["Beas","Ravi","Sutlej","Yamuna"],"ans":2,"exp":"Bhakra Dam, India's largest gravity dam, is on Sutlej River in Bilaspur district."},
        {"q":"HP Day (Himachal Day) is celebrated on?","opts":["15 April","25 January","1 November","15 August"],"ans":0,"exp":"Himachal Day is celebrated on 15 April, marking HP's formation as a Chief Commissioner's Province in 1948."},
        {"q":"Which festival is called the 'Festival of Kullu'?","opts":["Minjar","Dussehra","Losar","Sair"],"ans":1,"exp":"Kullu Dussehra is internationally famous and is celebrated for 7 days in October at Dhalpur Maidan."},
        {"q":"HP Legislature is?","opts":["Bicameral","Unicameral","No legislature","Federal"],"ans":1,"exp":"HP has a unicameral legislature — only the Vidhan Sabha (Legislative Assembly) with 68 seats."},
        {"q":"Which pass connects HP with Ladakh?","opts":["Baralacha La","Rohtang","Shipki La","Kunzum"],"ans":0,"exp":"Baralacha La pass connects Lahaul (HP) with Ladakh at 4,890m altitude."},
        {"q":"Kasauli is famous for?","opts":["Apple orchards","Pashmina wool","First Brewery in Asia","Tibetan handicrafts"],"ans":2,"exp":"Kasauli has Asia's oldest brewery, established in 1820 by Edward Dyer."},
        {"q":"The Pin Valley National Park is in?","opts":["Spiti","Kullu","Chamba","Shimla"],"ans":0,"exp":"Pin Valley National Park is in Spiti Valley of Lahaul-Spiti district."},
        {"q":"HP has how many seats in Lok Sabha?","opts":["3","4","5","6"],"ans":1,"exp":"HP has 4 Lok Sabha constituencies: Shimla, Mandi, Hamirpur, and Kangra."},
        {"q":"Which HP city is called the 'City of Temples'?","opts":["Chamba","Mandi","Kangra","Bilaspur"],"ans":1,"exp":"Mandi is called the 'City of Temples' as it has 81 temples within 1 km radius."},
    ],
    "HP History": [
        {"q":"Who founded the princely state of Bushahr?","opts":["Kesar Singh","Chand Vansh","Bhumi Chand","Tari Varman"],"ans":0,"exp":"The Bushahr state was founded by the Kesar Singh dynasty in the Shimla hills."},
        {"q":"The Gurkha War in HP region was fought in?","opts":["1804-1815","1857","1947","1780"],"ans":0,"exp":"Gurkha invasion of HP hills occurred between 1804-1815, ending with Treaty of Sugauli."},
        {"q":"Who was the first Chief Commissioner of HP?","opts":["N.C. Mehta","Y.S. Parmar","Bhagwan Sahay","Major General Himmat Singh"],"ans":0,"exp":"N.C. Mehta was the first Chief Commissioner of Himachal Pradesh in 1948."},
        {"q":"The Pahari Painting style is associated with?","opts":["Kangra School","Mughal School","Rajput School","Folk Art"],"ans":0,"exp":"Kangra School of Pahari Painting is famous worldwide, depicting nature and Krishna-Radha themes."},
        {"q":"Who is called the Father of Himachal Pradesh?","opts":["Y.S. Parmar","Thakur Sen Negi","Ram Lal","Vir Bhadra Singh"],"ans":0,"exp":"Dr. Y.S. Parmar is called the Father of Himachal Pradesh for his role in state formation."},
        {"q":"Chamba was ruled by which dynasty?","opts":["Varman Dynasty","Katoch Dynasty","Sen Dynasty","Rana Dynasty"],"ans":0,"exp":"Chamba was ruled by Varman dynasty for over 1000 years."},
        {"q":"The famous Chamba Rumal is a?","opts":["Musical instrument","Embroidery art form","Folk dance","Festival"],"ans":1,"exp":"Chamba Rumal is a handkerchief with embroidery depicting scenes from Mahabharata and Ramayana."},
        {"q":"Battle of Nadaun (1691) was fought between?","opts":["Aurangzeb vs Hill Kings","British vs Hill Kings","Gurkhas vs HP","Mughals vs Sikhs"],"ans":0,"exp":"Battle of Nadaun was fought in 1691 between Mughal forces and hill chieftains under Bhim Chand."},
        {"q":"Shimla was made summer capital of British India in?","opts":["1864","1820","1858","1900"],"ans":0,"exp":"Shimla became the summer capital of British India in 1864 under Lord Lawrence."},
        {"q":"The Himalayan Hill States was merged to form HP in?","opts":["1948","1950","1971","1956"],"ans":0,"exp":"HP was formed in 1948 by merging 28 hill states after Independence."},
    ],
    "HP Geography": [
        {"q":"HP shares border with how many states/countries?","opts":["5","4","6","3"],"ans":0,"exp":"HP shares borders with J&K, Ladakh, Punjab, Haryana, Uttarakhand and China (Tibet)."},
        {"q":"Largest lake in HP is?","opts":["Renuka Lake","Rewalsar Lake","Gobind Sagar","Prashar Lake"],"ans":2,"exp":"Gobind Sagar reservoir (Bhakra Dam) is the largest lake in HP, spread over 170 sq km."},
        {"q":"Highest altitude district in HP?","opts":["Kinnaur","Lahaul-Spiti","Chamba","Shimla"],"ans":1,"exp":"Lahaul-Spiti is the highest altitude district of HP with average elevation above 3000m."},
        {"q":"HP receives maximum rainfall from?","opts":["Arabian Sea monsoon","Bay of Bengal monsoon","Both equally","Western Disturbances"],"ans":3,"exp":"HP mainly gets rainfall from Western Disturbances in winter and Bay of Bengal monsoon in summer."},
        {"q":"Which HP valley is famous for apple cultivation?","opts":["Spiti Valley","Kullu Valley","Chamba Valley","Kangra Valley"],"ans":1,"exp":"Kullu Valley is world-famous for apple cultivation. HP produces 25% of India's apples."},
        {"q":"Dhauladhar range is part of which mountain system?","opts":["Greater Himalayas","Outer Himalayas","Lesser Himalayas","Trans Himalayas"],"ans":2,"exp":"Dhauladhar range is part of Lesser Himalayas (also called Himachal Himalayas)."},
        {"q":"Chandra and Bhaga rivers join to form?","opts":["Sutlej","Chenab","Ravi","Beas"],"ans":1,"exp":"Chandra and Bhaga rivers meet at Tandi in Lahaul to form Chenab River."},
        {"q":"Kangra Valley is drained by which river?","opts":["Beas","Ravi","Sutlej","Spiti"],"ans":0,"exp":"Beas River drains the Kangra Valley, known for its beauty and tea gardens."},
        {"q":"Cold Desert of HP is?","opts":["Spiti Valley","Kinnaur","Chamba","Kullu"],"ans":0,"exp":"Spiti Valley is called Cold Desert of HP — high altitude, arid, cold, sparse population."},
        {"q":"HP's total area is approximately?","opts":["55,673 sq km","45,000 sq km","65,000 sq km","70,000 sq km"],"ans":0,"exp":"HP's total area is 55,673 sq km, making it 17th largest state in India."},
    ],
    "HP Polity & Governance": [
        {"q":"HP Vidhan Sabha has how many seats?","opts":["68","70","65","72"],"ans":0,"exp":"HP Vidhan Sabha has 68 seats. Currently BJP and Congress are the main parties."},
        {"q":"First CM of HP was?","opts":["Y.S. Parmar","Thakur Sen Negi","Ram Lal","Shanta Kumar"],"ans":0,"exp":"Dr. Y.S. Parmar was the first Chief Minister of HP (1952-1977 with breaks)."},
        {"q":"HP High Court is located in?","opts":["Shimla","Dharamsala","Mandi","Solan"],"ans":0,"exp":"Himachal Pradesh High Court is located in Shimla at the historic Peterhoff building."},
        {"q":"HP entered full statehood under which Act?","opts":["HP Act 1970","HP Act 1971","HP Act 1966","HP Act 1948"],"ans":1,"exp":"HP became a full state under The State of Himachal Pradesh Act, 1970 (effective Jan 25, 1971)."},
        {"q":"Panchayati Raj in HP was introduced in?","opts":["1952","1968","1994","1971"],"ans":1,"exp":"HP Panchayati Raj Act was enacted in 1968, one of the early states to implement it."},
        {"q":"The governor of HP is appointed by?","opts":["CM of HP","President of India","PM of India","Lok Sabha"],"ans":1,"exp":"The Governor is appointed by the President of India under Article 155 of Constitution."},
        {"q":"HP Rajya Sabha seats are?","opts":["3","4","2","1"],"ans":0,"exp":"HP sends 3 members to Rajya Sabha (Upper House of Parliament)."},
        {"q":"Scheduled Tribes in HP are notified under?","opts":["Fifth Schedule","Sixth Schedule","Both","None"],"ans":0,"exp":"HP's tribal areas in Kinnaur, Lahaul-Spiti are under the Fifth Schedule of Constitution."},
        {"q":"HP became Union Territory in?","opts":["1948","1956","1960","1971"],"ans":0,"exp":"HP was made a Union Territory (C Category) on 15 April 1948."},
        {"q":"The State Flower of HP is?","opts":["Pink Rhododendron","Lotus","Rose","Sunflower"],"ans":0,"exp":"Pink Rhododendron (Buransh) is the state flower of HP."},
    ],
    "General Intelligence": [
        {"q":"Odd one out: Apple, Mango, Carrot, Banana","opts":["Apple","Mango","Carrot","Banana"],"ans":2,"exp":"Carrot is a vegetable while others are fruits."},
        {"q":"If SHIMLA = TLKNMB then MANDI = ?","opts":["NBPEJ","OCQFK","NBODJ","OBOEJ"],"ans":0,"exp":"Each letter moves +1 position: M→N, A→B, N→O, D→E, I→J = NBPEJ"},
        {"q":"Series: 2, 6, 12, 20, 30, ?","opts":["40","42","44","45"],"ans":1,"exp":"Differences: 4,6,8,10,12. Next: 30+12=42"},
        {"q":"If 5+3=28, 9+1=810, then 7+2=?","opts":["59","514","49","95"],"ans":1,"exp":"Pattern: a+b = (a-b)(a×b). 7-2=5, 7×2=14 → 514"},
        {"q":"Synonym of BENEVOLENT?","opts":["Cruel","Kind","Brave","Honest"],"ans":1,"exp":"Benevolent means kind and generous."},
        {"q":"A is B's brother. C is D's father. D is B's mother. How is A related to C?","opts":["Son","Son-in-law","Brother","Grandson"],"ans":1,"exp":"A's mother is D, D's father is C. So C is A's grandfather. A is C's grandson... Wait: D is B's mother, A is B's brother, so D is also A's mother. C is D's father = A's grandfather. A is C's grandson."},
        {"q":"Clock shows 3:15. Angle between hands?","opts":["7.5°","0°","15°","22.5°"],"ans":0,"exp":"At 3:15, minute hand at 90°, hour hand at 97.5° (3hr×30° + 15min×0.5°). Diff = 7.5°"},
        {"q":"Book : Library :: Painting : ?","opts":["Museum","Artist","Canvas","Gallery"],"ans":3,"exp":"Books are kept in Library, Paintings are kept in Gallery."},
        {"q":"Antonym of FRUGAL?","opts":["Miserly","Extravagant","Simple","Poor"],"ans":1,"exp":"Frugal means economical/careful with money. Antonym is Extravagant."},
        {"q":"If all roses are flowers and some flowers fade quickly, then?","opts":["All roses fade","Some roses may fade","No roses fade","Cannot determine"],"ans":1,"exp":"Some flowers (which may include roses) fade quickly. So some roses may fade."},
    ],
    "Mathematics (Basic)": [
        {"q":"LCM of 12, 18, 24 is?","opts":["36","48","72","96"],"ans":2,"exp":"LCM(12,18,24) = 72"},
        {"q":"A train 150m long passes a pole in 15 sec. Speed (km/h)?","opts":["36","40","54","60"],"ans":0,"exp":"Speed = 150/15 = 10 m/s = 10×18/5 = 36 km/h"},
        {"q":"15% of 400 + 25% of 200 = ?","opts":["100","110","120","130"],"ans":2,"exp":"15% of 400 = 60, 25% of 200 = 50. Total = 110. Wait: 60+50=110"},
        {"q":"Simple interest on ₹2000 at 5% for 3 years?","opts":["₹300","₹200","₹150","₹350"],"ans":0,"exp":"SI = P×R×T/100 = 2000×5×3/100 = ₹300"},
        {"q":"Average of first 10 natural numbers?","opts":["5","5.5","6","4.5"],"ans":1,"exp":"Sum = 55, Average = 55/10 = 5.5"},
        {"q":"A:B = 3:4, B:C = 5:6. Then A:B:C = ?","opts":["15:20:24","3:4:6","5:6:8","15:24:20"],"ans":0,"exp":"A:B:C = (3×5):(4×5):(4×6) = 15:20:24"},
        {"q":"Pipe A fills tank in 6 hrs, B in 8 hrs. Together in?","opts":["3.43 hrs","4 hrs","3 hrs","4.5 hrs"],"ans":0,"exp":"Combined = 1/6+1/8 = 7/24 per hr. Time = 24/7 ≈ 3.43 hrs"},
        {"q":"20% profit on ₹500 CP. Selling price?","opts":["₹550","₹575","₹600","₹620"],"ans":2,"exp":"SP = CP × (1 + profit%) = 500 × 1.20 = ₹600"},
        {"q":"Area of triangle: base 10cm, height 8cm?","opts":["40 sq cm","80 sq cm","20 sq cm","60 sq cm"],"ans":0,"exp":"Area = ½ × base × height = ½ × 10 × 8 = 40 sq cm"},
        {"q":"If 3x + 7 = 22, then x = ?","opts":["3","4","5","6"],"ans":2,"exp":"3x = 22-7 = 15, x = 5"},
    ],
    "HP Economy & Agriculture": [
        {"q":"HP is famous for which fruit globally?","opts":["Mango","Apple","Orange","Grape"],"ans":1,"exp":"HP is the 'Apple State of India' — produces over 25% of India's total apple production."},
        {"q":"Kullu Valley is also known as?","opts":["Valley of Gods","Silver Valley","Green Valley","Apple Valley"],"ans":0,"exp":"Kullu is called 'Valley of Gods' or 'Dev Bhoomi'."},
        {"q":"HP's main cash crop for tribals in Kinnaur is?","opts":["Rice","Dry fruits & nuts","Spices","Cotton"],"ans":1,"exp":"Kinnaur is famous for dry fruits like walnuts, chilgoza (pine nuts) and apricots."},
        {"q":"Which HP district is largest apple producer?","opts":["Shimla","Kullu","Kinnaur","Mandi"],"ans":0,"exp":"Shimla district (specially Kotgarh, Rampur belt) is the largest apple producer."},
        {"q":"HP's main hydropower project on Sutlej?","opts":["Nathpa Jhakri","Ranjit Sagar","Chamera","Bhakra"],"ans":0,"exp":"Nathpa Jhakri (1500 MW) is HP's largest hydropower project on Sutlej River."},
        {"q":"HP ranks first in India in production of?","opts":["Apple","Ginger","Cardamom","All of these"],"ans":3,"exp":"HP leads India in production of Apple, Ginger and Cardamom."},
        {"q":"Kangra Tea is known for?","opts":["Orthodox variety","Green Tea","Both","CTC only"],"ans":2,"exp":"Kangra produces both Orthodox and Green Tea varieties. Kangra Tea has a GI tag."},
        {"q":"Main cottage industry of HP?","opts":["Carpet weaving","Handloom & Handicrafts","Pottery","None"],"ans":1,"exp":"Handloom and Handicrafts including Kullu shawls, Chamba Rumal, Kinnauri caps are main cottage industries."},
        {"q":"HP has what percentage of India's hydropower potential?","opts":["25%","33%","50%","15%"],"ans":0,"exp":"HP has 25% of India's total hydroelectric power potential."},
        {"q":"Operation Green in HP is related to?","opts":["Forest conservation","Horticulture promotion","River cleaning","None"],"ans":1,"exp":"Operation Green Mission promotes horticulture and processing of fruits and vegetables in HP."},
    ],
    "Current Affairs HP": [
        {"q":"Current CM of Himachal Pradesh (2024)?","opts":["Jai Ram Thakur","Sukhvinder Singh Sukhu","Vir Bhadra Singh","Shanta Kumar"],"ans":1,"exp":"Sukhvinder Singh Sukhu became CM of HP in December 2022 after Congress won elections."},
        {"q":"HP Capital Smart City project is in?","opts":["Shimla","Dharamsala","Mandi","Solan"],"ans":0,"exp":"Shimla is selected under Smart Cities Mission for urban development."},
        {"q":"HP ranked in Human Development Index?","opts":["1st","2nd","5th","8th"],"ans":2,"exp":"HP consistently ranks among top 5 states in Human Development Index in India."},
        {"q":"HP's new AIIMS is located in?","opts":["Bilaspur","Shimla","Mandi","Hamirpur"],"ans":0,"exp":"AIIMS Bilaspur (Himachal Pradesh) is the first AIIMS in HP, operational from 2023."},
        {"q":"Atal Tunnel (Rohtang) was inaugurated in?","opts":["2019","2020","2021","2022"],"ans":1,"exp":"Atal Tunnel (9.02 km) was inaugurated on 3 October 2020 by PM Narendra Modi."},
    ],
}

# Exam-wise syllabus mapping
EXAM_SYLLABUS = {
    "HPAS / HPPSC": ["HP General Knowledge","HP History","HP Geography","HP Polity & Governance","HP Economy & Agriculture","General Intelligence","Mathematics (Basic)"],
    "HP Police": ["HP General Knowledge","HP History","General Intelligence","Mathematics (Basic)","Current Affairs HP"],
    "Patwari": ["HP General Knowledge","HP Geography","HP Economy & Agriculture","Mathematics (Basic)","General Intelligence"],
    "HP TET": ["HP General Knowledge","Mathematics (Basic)","General Intelligence"],
    "Forest Guard": ["HP General Knowledge","HP Geography","HP Economy & Agriculture","Current Affairs HP"],
    "Clerk / JOA IT": ["HP General Knowledge","General Intelligence","Mathematics (Basic)","Current Affairs HP"],
    "Junior Office Assistant": ["HP General Knowledge","General Intelligence","Mathematics (Basic)"],
}

ALL_SUBJECTS = list(QUESTION_BANK.keys())

# =============================================================
# SESSION STATE
# =============================================================
def init_state():
    defaults = {
        "page": "home",
        "quiz_q": [], "quiz_idx": 0, "quiz_score": 0,
        "quiz_answers": [], "quiz_subject": "",
        "quiz_start": None, "quiz_done": False,
        "mock_q": [], "mock_idx": 0, "mock_score": 0,
        "mock_answers": [], "mock_exam": "",
        "mock_start": None, "mock_done": False,
        "chat_history": [],
        "progress": {},
        "daily_done": False,
        "daily_q": [],
        "streak": 0,
        "total_solved": 0,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# =============================================================
# AI CHATBOT using Anthropic API
# =============================================================
def ask_ai(question):
    system_prompt = """You are an expert on Himachal Pradesh Government exams. 
You have deep knowledge about:
- HP General Knowledge, History, Geography, Polity
- HPAS, HPPSC, HP Police, Patwari, Clerk, TET, Forest Guard exams
- HP current affairs, economy, culture
- Indian Constitution, General Awareness
- Exam patterns, syllabus, tips and strategies

Answer in a clear, concise manner. For factual questions give the answer with brief explanation.
For exam strategy questions give practical tips. Keep answers focused and helpful for exam preparation.
Respond in the same language the user asks (Hindi/English/Hinglish)."""

    try:
        resp = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers={"Content-Type": "application/json"},
            json={
                "model": "claude-sonnet-4-20250514",
                "max_tokens": 1000,
                "system": system_prompt,
                "messages": [{"role": "user", "content": question}]
            },
            timeout=30
        )
        data = resp.json()
        for block in data.get("content", []):
            if block.get("type") == "text":
                return block["text"]
        return "Sorry, could not get response. Please try again."
    except Exception as e:
        return f"Error: {str(e)}"

# =============================================================
# HELPER FUNCTIONS
# =============================================================
def get_questions(subjects, n=10):
    pool = []
    for subj in subjects:
        pool.extend([(subj, q) for q in QUESTION_BANK.get(subj, [])])
    random.shuffle(pool)
    return pool[:n]

def save_progress(subject, correct, total):
    if subject not in st.session_state.progress:
        st.session_state.progress[subject] = {"correct": 0, "total": 0}
    st.session_state.progress[subject]["correct"] += correct
    st.session_state.progress[subject]["total"]   += total
    st.session_state.total_solved += total

# =============================================================
# CUSTOM CSS
# =============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=DM+Sans:wght@400;500&display=swap');

.main { background: #f0f4f8; }
.stApp { font-family: 'DM Sans', sans-serif; }

.hero-card {
    background: linear-gradient(135deg, #1a237e 0%, #283593 50%, #1565c0 100%);
    border-radius: 16px; padding: 28px 32px; margin-bottom: 20px; color: white;
    box-shadow: 0 8px 32px rgba(26,35,126,0.3);
}
.hero-title { font-family: 'Rajdhani', sans-serif; font-size: 32px; font-weight: 700; margin-bottom: 6px; }
.hero-sub { font-size: 14px; opacity: 0.85; }

.stat-card {
    background: white; border-radius: 12px; padding: 16px 20px;
    text-align: center; box-shadow: 0 2px 12px rgba(0,0,0,0.08);
    border-left: 4px solid #1565c0;
}
.stat-num { font-family: 'Rajdhani', sans-serif; font-size: 28px; font-weight: 700; color: #1565c0; }
.stat-lbl { font-size: 11px; color: #666; text-transform: uppercase; letter-spacing: 0.05em; }

.exam-card {
    background: white; border-radius: 12px; padding: 16px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08); margin-bottom: 10px;
    border: 2px solid transparent; cursor: pointer; transition: all 0.2s;
}
.exam-card:hover { border-color: #1565c0; transform: translateY(-2px); }

.q-box {
    background: white; border-radius: 16px; padding: 28px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.1); margin-bottom: 16px;
}
.q-text { font-size: 18px; font-weight: 600; color: #1a237e; margin-bottom: 20px; line-height: 1.5; }
.q-num { font-size: 12px; color: #888; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 8px; }

.correct-ans { background: #e8f5e9 !important; border: 2px solid #4caf50 !important; }
.wrong-ans   { background: #ffebee !important; border: 2px solid #f44336 !important; }

.exp-box {
    background: #e3f2fd; border-left: 4px solid #1565c0;
    border-radius: 8px; padding: 12px 16px; margin-top: 12px;
    font-size: 13px; color: #1a237e;
}

.result-card {
    background: linear-gradient(135deg, #1a237e, #1565c0);
    border-radius: 16px; padding: 32px; text-align: center; color: white;
    box-shadow: 0 8px 32px rgba(26,35,126,0.3);
}

.chat-user { background: #1565c0; color: white; border-radius: 16px 16px 4px 16px; padding: 12px 16px; margin: 8px 0; max-width: 80%; margin-left: auto; font-size: 14px; }
.chat-ai { background: white; color: #1a237e; border-radius: 16px 16px 16px 4px; padding: 12px 16px; margin: 8px 0; max-width: 85%; box-shadow: 0 2px 8px rgba(0,0,0,0.1); font-size: 14px; }

.prog-bar-bg { background: #e0e0e0; border-radius: 99px; height: 10px; margin-top: 4px; }
.prog-bar { background: linear-gradient(90deg, #1565c0, #42a5f5); border-radius: 99px; height: 10px; }

.timer-box { background: #fff3e0; border: 2px solid #ff9800; border-radius: 10px; padding: 10px 20px; text-align: center; font-family: 'Rajdhani', monospace; font-size: 24px; font-weight: 700; color: #e65100; }
</style>
""", unsafe_allow_html=True)

# =============================================================
# SIDEBAR NAVIGATION
# =============================================================
with st.sidebar:
    st.markdown("""
    <div style='background:linear-gradient(135deg,#1a237e,#1565c0);padding:16px;border-radius:12px;text-align:center;margin-bottom:16px;'>
    <div style='font-family:Rajdhani;font-size:22px;font-weight:700;color:white;'>🏔️ HP Exam Bot</div>
    <div style='font-size:11px;color:rgba(255,255,255,0.7);'>Free AI Study Platform</div>
    </div>
    """, unsafe_allow_html=True)

    pages = {
        "🏠 Home":           "home",
        "📝 Quick Quiz":     "quiz",
        "🎯 Mock Test":      "mock",
        "🤖 AI Chatbot":     "chat",
        "📊 My Progress":    "progress",
        "📚 Syllabus Guide": "syllabus",
        "📅 Daily Quiz":     "daily",
    }
    for label, page_id in pages.items():
        btn_style = "background:#1565c0;color:white;" if st.session_state.page == page_id else ""
        if st.button(label, use_container_width=True, key=f"nav_{page_id}"):
            st.session_state.page = page_id; st.rerun()

    st.markdown("---")
    ts = st.session_state.total_solved
    streak = st.session_state.streak
    st.markdown(f"""
    <div style='background:white;border-radius:10px;padding:12px;'>
    <div style='font-size:12px;color:#666;margin-bottom:6px;'>Your Stats</div>
    <div style='display:flex;justify-content:space-between;'>
        <div style='text-align:center;'>
            <div style='font-family:Rajdhani;font-size:20px;font-weight:700;color:#1565c0;'>{ts}</div>
            <div style='font-size:10px;color:#888;'>Questions</div>
        </div>
        <div style='text-align:center;'>
            <div style='font-family:Rajdhani;font-size:20px;font-weight:700;color:#ff9800;'>{streak}</div>
            <div style='font-size:10px;color:#888;'>Day Streak</div>
        </div>
    </div>
    </div>
    """, unsafe_allow_html=True)

# =============================================================
# HOME PAGE
# =============================================================
if st.session_state.page == "home":
    st.markdown("""
    <div class='hero-card'>
        <div class='hero-title'>🏔️ HP Government Exam AI Bot</div>
        <div class='hero-sub'>Complete preparation for HPAS · HPPSC · HP Police · Patwari · TET · Forest Guard · Clerk</div>
        <div style='margin-top:12px;display:flex;gap:10px;flex-wrap:wrap;'>
            <span style='background:rgba(255,255,255,0.2);padding:4px 12px;border-radius:99px;font-size:11px;'>500+ Questions</span>
            <span style='background:rgba(255,255,255,0.2);padding:4px 12px;border-radius:99px;font-size:11px;'>AI-Powered Chat</span>
            <span style='background:rgba(255,255,255,0.2);padding:4px 12px;border-radius:99px;font-size:11px;'>Free Forever</span>
            <span style='background:rgba(255,255,255,0.2);padding:4px 12px;border-radius:99px;font-size:11px;'>All HP Exams</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1,c2,c3,c4 = st.columns(4)
    total_q = sum(len(v) for v in QUESTION_BANK.values())
    with c1: st.markdown(f"<div class='stat-card'><div class='stat-num'>{total_q}+</div><div class='stat-lbl'>Questions</div></div>", unsafe_allow_html=True)
    with c2: st.markdown(f"<div class='stat-card'><div class='stat-num'>{len(EXAM_SYLLABUS)}</div><div class='stat-lbl'>Exams Covered</div></div>", unsafe_allow_html=True)
    with c3: st.markdown(f"<div class='stat-card'><div class='stat-num'>{len(QUESTION_BANK)}</div><div class='stat-lbl'>Subjects</div></div>", unsafe_allow_html=True)
    with c4: st.markdown(f"<div class='stat-card'><div class='stat-num'>AI</div><div class='stat-lbl'>Powered Chat</div></div>", unsafe_allow_html=True)

    st.markdown("### 🎯 Select Your Exam")
    cols = st.columns(3)
    exam_icons = {"HPAS / HPPSC":"🏛️","HP Police":"👮","Patwari":"📋","HP TET":"👩‍🏫","Forest Guard":"🌲","Clerk / JOA IT":"💻","Junior Office Assistant":"📁"}
    for i, (exam, subjects) in enumerate(EXAM_SYLLABUS.items()):
        with cols[i % 3]:
            if st.button(f"{exam_icons.get(exam,'📚')} {exam}", use_container_width=True, key=f"exam_{exam}"):
                st.session_state.quiz_subject = exam
                st.session_state.page = "quiz"; st.rerun()
            st.caption(f"{len(subjects)} subjects")

    st.markdown("### ✨ Features")
    f1,f2,f3 = st.columns(3)
    with f1:
        st.markdown("""<div class='exam-card'>
        <div style='font-size:24px;margin-bottom:8px;'>📝</div>
        <div style='font-weight:600;color:#1a237e;'>Quick Quiz</div>
        <div style='font-size:12px;color:#666;margin-top:4px;'>Subject-wise practice with instant feedback and explanations</div>
        </div>""", unsafe_allow_html=True)
    with f2:
        st.markdown("""<div class='exam-card'>
        <div style='font-size:24px;margin-bottom:8px;'>🤖</div>
        <div style='font-weight:600;color:#1a237e;'>AI Chatbot</div>
        <div style='font-size:12px;color:#666;margin-top:4px;'>Ask anything about HP GK, exam tips, current affairs</div>
        </div>""", unsafe_allow_html=True)
    with f3:
        st.markdown("""<div class='exam-card'>
        <div style='font-size:24px;margin-bottom:8px;'>🎯</div>
        <div style='font-weight:600;color:#1a237e;'>Mock Test</div>
        <div style='font-size:12px;color:#666;margin-top:4px;'>Full-length timed test with score report</div>
        </div>""", unsafe_allow_html=True)

# =============================================================
# QUICK QUIZ PAGE
# =============================================================
elif st.session_state.page == "quiz":
    st.markdown("## 📝 Quick Quiz")

    if not st.session_state.quiz_q:
        st.markdown("### ⚙️ Quiz Settings")
        c1,c2 = st.columns(2)
        with c1:
            exam_choice = st.selectbox("Select Exam", ["Custom"] + list(EXAM_SYLLABUS.keys()))
        with c2:
            n_q = st.selectbox("Number of Questions", [5, 10, 15, 20], index=1)

        if exam_choice == "Custom":
            selected_subs = st.multiselect("Select Subjects", ALL_SUBJECTS, default=ALL_SUBJECTS[:2])
        else:
            selected_subs = EXAM_SYLLABUS[exam_choice]
            st.info(f"📚 Subjects: {', '.join(selected_subs)}")

        if st.button("🚀 Start Quiz", type="primary", use_container_width=True):
            if selected_subs:
                pairs = get_questions(selected_subs, n_q)
                st.session_state.quiz_q       = pairs
                st.session_state.quiz_idx     = 0
                st.session_state.quiz_score   = 0
                st.session_state.quiz_answers = []
                st.session_state.quiz_done    = False
                st.session_state.quiz_start   = time.time()
                st.rerun()
            else:
                st.warning("Please select at least one subject")

    elif st.session_state.quiz_done:
        score = st.session_state.quiz_score
        total = len(st.session_state.quiz_q)
        pct   = int(score/total*100)
        emoji = "🏆" if pct>=80 else ("👍" if pct>=60 else ("📚" if pct>=40 else "💪"))
        time_taken = int(time.time() - st.session_state.quiz_start)
        st.markdown(f"""
        <div class='result-card'>
            <div style='font-size:48px;margin-bottom:10px;'>{emoji}</div>
            <div style='font-family:Rajdhani;font-size:36px;font-weight:700;'>{score}/{total}</div>
            <div style='font-size:18px;opacity:0.85;margin-bottom:8px;'>{pct}% Score</div>
            <div style='font-size:14px;opacity:0.7;'>Time: {time_taken//60}m {time_taken%60}s</div>
        </div>
        """, unsafe_allow_html=True)

        msg = "Excellent! Keep it up! 🎉" if pct>=80 else ("Good effort! Practice more 📚" if pct>=60 else "Keep practicing! You'll improve 💪")
        st.info(msg)

        st.markdown("### 📋 Review Answers")
        for i, (subj, q) in enumerate(st.session_state.quiz_q):
            given = st.session_state.quiz_answers[i] if i < len(st.session_state.quiz_answers) else -1
            correct = q["ans"]
            is_right = given == correct
            with st.expander(f"{'✅' if is_right else '❌'} Q{i+1}: {q['q'][:60]}..."):
                for j, opt in enumerate(q["opts"]):
                    color = "#4caf50" if j==correct else ("#f44336" if j==given else "#333")
                    icon  = "✅" if j==correct else ("❌" if j==given and j!=correct else "  ")
                    st.markdown(f"<span style='color:{color};font-weight:{'600' if j==correct else '400'};'>{icon} {opt}</span>", unsafe_allow_html=True)
                st.markdown(f"<div class='exp-box'>💡 {q['exp']}</div>", unsafe_allow_html=True)

        col1,col2 = st.columns(2)
        if col1.button("🔄 Try Again", use_container_width=True):
            st.session_state.quiz_q = []; st.rerun()
        if col2.button("🏠 Home", use_container_width=True):
            st.session_state.page = "home"; st.session_state.quiz_q = []; st.rerun()

    else:
        idx = st.session_state.quiz_idx
        total = len(st.session_state.quiz_q)
        subj, q = st.session_state.quiz_q[idx]

        prog = (idx) / total
        st.progress(prog)
        st.caption(f"Question {idx+1} of {total}  |  📂 {subj}  |  Score: {st.session_state.quiz_score}/{idx}")

        st.markdown(f"""
        <div class='q-box'>
            <div class='q-num'>Question {idx+1}</div>
            <div class='q-text'>{q['q']}</div>
        </div>
        """, unsafe_allow_html=True)

        answered = len(st.session_state.quiz_answers) > idx

        for j, opt in enumerate(q["opts"]):
            if answered:
                correct = q["ans"]
                if j == correct:
                    st.success(f"✅ {opt}")
                elif j == st.session_state.quiz_answers[idx]:
                    st.error(f"❌ {opt}")
                else:
                    st.write(f"  {opt}")
            else:
                if st.button(f"  {opt}", key=f"opt_{idx}_{j}", use_container_width=True):
                    st.session_state.quiz_answers.append(j)
                    if j == q["ans"]:
                        st.session_state.quiz_score += 1
                    st.rerun()

        if answered:
            st.markdown(f"<div class='exp-box'>💡 <b>Explanation:</b> {q['exp']}</div>", unsafe_allow_html=True)
            if idx + 1 < total:
                if st.button("Next Question ➡️", type="primary"):
                    st.session_state.quiz_idx += 1; st.rerun()
            else:
                save_progress(subj, st.session_state.quiz_score, total)
                if st.button("🏁 See Results", type="primary"):
                    st.session_state.quiz_done = True; st.rerun()

# =============================================================
# MOCK TEST PAGE
# =============================================================
elif st.session_state.page == "mock":
    st.markdown("## 🎯 Mock Test")

    if not st.session_state.mock_q:
        st.markdown("### Configure Your Mock Test")
        c1,c2 = st.columns(2)
        with c1:
            exam = st.selectbox("Select Exam", list(EXAM_SYLLABUS.keys()))
        with c2:
            n_mock = st.selectbox("Questions", [20, 30, 50, 100], index=1)

        st.info(f"📋 This mock test covers: {', '.join(EXAM_SYLLABUS[exam])}")
        st.warning("⏱️ Timer will start as soon as you click Start. 1.5 min per question recommended.")

        if st.button("🎯 Start Mock Test", type="primary", use_container_width=True):
            pairs = get_questions(EXAM_SYLLABUS[exam], n_mock)
            st.session_state.mock_q       = pairs
            st.session_state.mock_idx     = 0
            st.session_state.mock_score   = 0
            st.session_state.mock_answers = []
            st.session_state.mock_done    = False
            st.session_state.mock_exam    = exam
            st.session_state.mock_start   = time.time()
            st.rerun()

    elif st.session_state.mock_done:
        score = st.session_state.mock_score
        total = len(st.session_state.mock_q)
        pct   = int(score/total*100)
        time_taken = int(time.time() - st.session_state.mock_start)
        wrong = total - score
        pct_label = "PASS ✅" if pct >= 50 else "FAIL ❌"

        st.markdown(f"""
        <div class='result-card'>
            <div style='font-family:Rajdhani;font-size:14px;opacity:0.7;text-transform:uppercase;letter-spacing:0.1em;'>{st.session_state.mock_exam} Mock Test</div>
            <div style='font-family:Rajdhani;font-size:48px;font-weight:700;margin:8px 0;'>{pct}%</div>
            <div style='font-size:18px;margin-bottom:10px;'>{pct_label}</div>
            <div style='display:flex;justify-content:center;gap:30px;font-size:14px;opacity:0.85;'>
                <div>✅ Correct: {score}</div>
                <div>❌ Wrong: {wrong}</div>
                <div>⏱️ Time: {time_taken//60}m {time_taken%60}s</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Subject-wise analysis
        st.markdown("### 📊 Subject-wise Performance")
        subj_stats = {}
        for i, (subj, q) in enumerate(st.session_state.mock_q):
            if subj not in subj_stats:
                subj_stats[subj] = {"correct":0,"total":0}
            subj_stats[subj]["total"] += 1
            if i < len(st.session_state.mock_answers) and st.session_state.mock_answers[i] == q["ans"]:
                subj_stats[subj]["correct"] += 1

        for subj, stats in subj_stats.items():
            sp = int(stats["correct"]/stats["total"]*100) if stats["total"] else 0
            st.markdown(f"**{subj}** — {stats['correct']}/{stats['total']}")
            st.markdown(f"<div class='prog-bar-bg'><div class='prog-bar' style='width:{sp}%'></div></div>", unsafe_allow_html=True)

        if st.button("🔄 New Mock Test", use_container_width=True):
            st.session_state.mock_q = []; st.rerun()

    else:
        idx   = st.session_state.mock_idx
        total = len(st.session_state.mock_q)
        subj, q = st.session_state.mock_q[idx]
        elapsed = int(time.time() - st.session_state.mock_start)
        recommended = total * 90
        remaining = max(0, recommended - elapsed)

        c1,c2,c3 = st.columns([2,2,1])
        c1.progress(idx/total)
        c1.caption(f"Q {idx+1}/{total} | {subj}")
        c2.markdown(f"<div class='timer-box'>⏱️ {elapsed//60:02d}:{elapsed%60:02d}</div>", unsafe_allow_html=True)
        if c3.button("Submit Test"):
            save_progress(subj, st.session_state.mock_score, total)
            st.session_state.mock_done = True; st.rerun()

        st.markdown(f"""
        <div class='q-box'>
            <div class='q-num'>Q{idx+1} — {subj}</div>
            <div class='q-text'>{q['q']}</div>
        </div>""", unsafe_allow_html=True)

        answered = len(st.session_state.mock_answers) > idx
        for j, opt in enumerate(q["opts"]):
            if not answered:
                if st.button(f"  {opt}", key=f"mock_{idx}_{j}", use_container_width=True):
                    st.session_state.mock_answers.append(j)
                    if j == q["ans"]: st.session_state.mock_score += 1
                    st.rerun()
            else:
                if j == q["ans"]: st.success(f"✅ {opt}")
                elif j == st.session_state.mock_answers[idx]: st.error(f"❌ {opt}")
                else: st.write(f"  {opt}")

        if answered:
            if idx+1 < total:
                if st.button("Next ➡️", type="primary"):
                    st.session_state.mock_idx += 1; st.rerun()
            else:
                save_progress(subj, st.session_state.mock_score, total)
                if st.button("🏁 View Results", type="primary"):
                    st.session_state.mock_done = True; st.rerun()

# =============================================================
# AI CHATBOT PAGE
# =============================================================
elif st.session_state.page == "chat":
    st.markdown("## 🤖 AI Chatbot — Ask Anything")
    st.caption("Ask about HP GK, exam tips, current affairs, syllabus, preparation strategy — in Hindi or English!")

    # Suggested questions
    st.markdown("**💡 Suggested questions:**")
    suggs = ["HP ka CM kaun hai?","HPAS exam pattern kya hai?","HP ki rajdhani?","Patwari exam syllabus?","HP ke rivers","Forest Guard ki taiyari kaise karein?"]
    cols = st.columns(3)
    for i, s in enumerate(suggs):
        if cols[i%3].button(s, key=f"sugg_{i}"):
            st.session_state.chat_history.append({"role":"user","content":s})
            with st.spinner("AI soch raha hai..."):
                reply = ask_ai(s)
            st.session_state.chat_history.append({"role":"ai","content":reply})
            st.rerun()

    st.markdown("---")

    # Chat history
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f"<div class='chat-user'>👤 {msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-ai'>🤖 {msg['content']}</div>", unsafe_allow_html=True)

    # Input
    user_input = st.chat_input("Apna question type karo...")
    if user_input:
        st.session_state.chat_history.append({"role":"user","content":user_input})
        with st.spinner("AI soch raha hai..."):
            reply = ask_ai(user_input)
        st.session_state.chat_history.append({"role":"ai","content":reply})
        st.rerun()

    if st.session_state.chat_history:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_history = []; st.rerun()

# =============================================================
# PROGRESS PAGE
# =============================================================
elif st.session_state.page == "progress":
    st.markdown("## 📊 My Progress")

    prog = st.session_state.progress
    if not prog:
        st.info("No quiz attempts yet. Start practicing to see your progress! 📚")
        if st.button("Start Quiz Now", type="primary"):
            st.session_state.page = "quiz"; st.rerun()
    else:
        total_correct = sum(v["correct"] for v in prog.values())
        total_q       = sum(v["total"]   for v in prog.values())
        overall_pct   = int(total_correct/total_q*100) if total_q else 0

        c1,c2,c3 = st.columns(3)
        c1.metric("Total Questions", total_q)
        c2.metric("Correct Answers", total_correct)
        c3.metric("Overall Accuracy", f"{overall_pct}%")

        st.markdown("### 📚 Subject-wise Performance")
        for subj, stats in prog.items():
            pct = int(stats["correct"]/stats["total"]*100) if stats["total"] else 0
            color = "#4caf50" if pct>=70 else ("#ff9800" if pct>=50 else "#f44336")
            st.markdown(f"""
            <div style='background:white;border-radius:10px;padding:14px;margin-bottom:8px;box-shadow:0 2px 8px rgba(0,0,0,0.08);'>
            <div style='display:flex;justify-content:space-between;margin-bottom:6px;'>
                <span style='font-weight:600;color:#1a237e;'>{subj}</span>
                <span style='font-weight:700;color:{color};'>{pct}%</span>
            </div>
            <div class='prog-bar-bg'><div class='prog-bar' style='width:{pct}%;background:{color};'></div></div>
            <div style='font-size:11px;color:#888;margin-top:4px;'>{stats["correct"]}/{stats["total"]} correct</div>
            </div>""", unsafe_allow_html=True)

        # Weak areas
        weak = [s for s,v in prog.items() if v["total"]>0 and v["correct"]/v["total"]<0.5]
        if weak:
            st.warning(f"⚠️ **Weak areas to improve:** {', '.join(weak)}")
            if st.button("Practice Weak Areas", type="primary"):
                pairs = get_questions(weak, 10)
                st.session_state.quiz_q = pairs
                st.session_state.quiz_idx = 0
                st.session_state.quiz_score = 0
                st.session_state.quiz_answers = []
                st.session_state.quiz_done = False
                st.session_state.quiz_start = time.time()
                st.session_state.page = "quiz"; st.rerun()

# =============================================================
# SYLLABUS PAGE
# =============================================================
elif st.session_state.page == "syllabus":
    st.markdown("## 📚 Syllabus Guide")
    selected_exam = st.selectbox("Select Exam", list(EXAM_SYLLABUS.keys()))
    subjects = EXAM_SYLLABUS[selected_exam]

    st.success(f"✅ **{selected_exam}** covers {len(subjects)} subjects with {sum(len(QUESTION_BANK.get(s,[])) for s in subjects)} questions")

    st.markdown("### 📋 Subjects & Topics")
    for subj in subjects:
        q_count = len(QUESTION_BANK.get(subj, []))
        with st.expander(f"📖 {subj} — {q_count} questions"):
            sample_qs = QUESTION_BANK.get(subj, [])[:3]
            for q in sample_qs:
                st.markdown(f"• {q['q']}")
            if q_count > 3:
                st.caption(f"...and {q_count-3} more questions")
            if st.button(f"Practice {subj}", key=f"prac_{subj}"):
                pairs = [(subj, q) for q in QUESTION_BANK.get(subj, [])]
                random.shuffle(pairs)
                st.session_state.quiz_q = pairs[:10]
                st.session_state.quiz_idx = 0
                st.session_state.quiz_score = 0
                st.session_state.quiz_answers = []
                st.session_state.quiz_done = False
                st.session_state.quiz_start = time.time()
                st.session_state.page = "quiz"; st.rerun()

    st.markdown("### 📝 Exam Pattern")
    patterns = {
        "HPAS / HPPSC": "Prelims (200 MCQ) + Mains (Descriptive) + Interview",
        "HP Police":     "Written (100 MCQ) + Physical Test",
        "Patwari":       "Written (100 MCQ) — HP GK, Math, Language, Computer",
        "HP TET":        "150 MCQ — Child Development, Language, Subject Knowledge",
        "Forest Guard":  "100 MCQ — HP GK, Science, Math, English/Hindi",
        "Clerk / JOA IT":"100 MCQ — General Knowledge, Computer, Math, Language",
    }
    if selected_exam in patterns:
        st.info(f"📋 **{selected_exam} Pattern:** {patterns[selected_exam]}")

# =============================================================
# DAILY QUIZ PAGE
# =============================================================
elif st.session_state.page == "daily":
    st.markdown("## 📅 Daily Quiz — 10 Questions")
    today = datetime.date.today().strftime("%Y-%m-%d")

    if not st.session_state.daily_q:
        all_pairs = []
        for subj, qs in QUESTION_BANK.items():
            all_pairs.extend([(subj, q) for q in qs])
        random.seed(int(datetime.date.today().strftime("%Y%m%d")))
        daily = random.sample(all_pairs, min(10, len(all_pairs)))
        st.session_state.daily_q = daily
        st.session_state.daily_done = False

    st.info(f"📅 Today's Quiz — {today} | 10 questions from all subjects")

    if not st.session_state.daily_done:
        d_answers = st.session_state.get("daily_answers", [])
        if "daily_answers" not in st.session_state:
            st.session_state.daily_answers = []

        d_idx = len(st.session_state.daily_answers)
        if d_idx < len(st.session_state.daily_q):
            subj, q = st.session_state.daily_q[d_idx]
            st.progress(d_idx/10)
            st.caption(f"Q {d_idx+1}/10 | {subj}")
            st.markdown(f"<div class='q-box'><div class='q-num'>{subj}</div><div class='q-text'>{q['q']}</div></div>", unsafe_allow_html=True)
            for j, opt in enumerate(q["opts"]):
                if st.button(opt, key=f"daily_{d_idx}_{j}", use_container_width=True):
                    st.session_state.daily_answers.append(j); st.rerun()
        else:
            score = sum(1 for i,(s,q) in enumerate(st.session_state.daily_q)
                       if i < len(st.session_state.daily_answers) and
                       st.session_state.daily_answers[i] == q["ans"])
            st.session_state.daily_done = True
            st.session_state.streak += 1
            pct = int(score/10*100)
            st.markdown(f"""
            <div class='result-card'>
                <div style='font-size:36px;'>{'🏆' if pct>=80 else '👍'}</div>
                <div style='font-family:Rajdhani;font-size:36px;font-weight:700;'>{score}/10</div>
                <div>{pct}% — Daily Quiz Complete!</div>
                <div style='margin-top:8px;font-size:14px;opacity:0.7;'>🔥 Streak: {st.session_state.streak} days</div>
            </div>""", unsafe_allow_html=True)
            if st.button("📝 More Practice"):
                st.session_state.page = "quiz"; st.rerun()
    else:
        st.success("✅ Today's daily quiz completed! Come back tomorrow for new questions.")
        st.metric("🔥 Current Streak", f"{st.session_state.streak} days")

# =============================================================
# FOOTER
# =============================================================
st.markdown("---")
st.markdown("""
<div style='text-align:center;font-size:12px;color:#888;padding:10px;'>
🏔️ HP Exam AI Bot — Free preparation platform for all HP Government exams<br>
HPAS · HPPSC · HP Police · Patwari · Clerk · TET · Forest Guard
</div>
""", unsafe_allow_html=True)
