import streamlit as st
from quran_search import get_ayah, get_surah_ayah_count
from tafsir_search import get_tafsir, get_oromo_tafsir
from knowledge.Quran.quran_oromo_search import get_oromo_ayah
from gemini_assistant import ask_gemini
st.set_page_config(
    page_title="مركز نور اليقين | NUURUL-YAQIIN ISLAMIC AI",
    page_icon="🕌",
    layout="wide"
)

# DESIGN
st.markdown("""
<style>
.stApp {
    background: #f7f8f0;
}
.block-container {
    padding-top: 1rem;
    max-width: 1250px;
}
.header {
    background: linear-gradient(120deg, #003b25, #087044);
    padding: 30px 15px;
    border-radius: 18px;
    text-align: center;
    color: white;
    border-bottom: 6px solid #d9b44a;
}
.header h1 {
    color: #f5d76e;
    font-size: 36px;
}
.header h2 {
    color: white;
    font-size: 30px;
}
.header p {
    font-size: 19px;
}
.hero {
    background: linear-gradient(120deg, #e4f3e5, #ffffff);
    padding: 30px 15px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #d9b44a;
    margin-top: 15px;
}
.hero h1 {
    color: #075c36;
}
.hero h3 {
    color: #96721c;
}
.section-title {
    background: #075c36;
    color: #f5d76e;
    padding: 13px;
    text-align: center;
    border-radius: 12px;
    margin-top: 20px;
}
.card {
    background: white;
    border: 1px solid #d9b44a;
    border-radius: 13px;
    padding: 18px 8px;
    text-align: center;
    min-height: 125px;
    margin-bottom: 12px;
}
.card h3 {
    color: #075c36;
    font-size: 17px;
}
.card p {
    color: #333333;
}
.footer {
    background: #003b25;
    color: white;
    padding: 22px;
    border-radius: 15px;
    text-align: center;
    margin-top: 25px;
}
.stButton > button {
    background: #087044;
    color: white;
    border-radius: 12px;
    border: 2px solid #d9b44a;
    width: 100%;
}

/* GLOBAL TEXT COLORS */
.stApp {
    color: #003b25;
}
.stTextArea textarea, .stTextInput input {
    color: #003b25 !important;
    background-color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="header">
    <h2>مركز نور اليقين</h2>
    <h1>NUURUL-YAQIIN ISLAMIC AI</h1>
    <p>الذكاء الاصطناعي للتعليم الإسلامي</p>
    <p>Dirree Qaroomina Islaamummaa</p>
</div>
""", unsafe_allow_html=True)

# LANGUAGE
language = st.selectbox(
    "🌐 Afaan filadhu / اختر اللغة",
    ["Afaan Oromoo", "العربية"]
)

# HERO
st.markdown("""
<div class="hero">
    <h1>Assalaamu Alaykum!</h1>
    <h3>Baga gara NUURUL-YAQIIN ISLAMIC AI dhuftan!</h3>
    <p>Beekumsa Islaamaa fi gorsa amanamaa argachuuf bakka keessan.</p>
    <p>مرحباً بكم في مركز نور اليقين للذكاء الاصطناعي الإسلامي</p>
</div>
""", unsafe_allow_html=True)

# QUESTION AREA
st.markdown(
    '<div class="section-title"><h3>🤖 Gaaffii kee gaafadhu / اسأل سؤالك</h3></div>',
    unsafe_allow_html=True
)

question = st.text_area(
    "Gaaffii kee barreessi:",
    placeholder="Fakkeenya: Tawhiidni maal jechuudha?",
    height=120
)

if st.button("📨 Gaaffii Ergi / أرسل السؤال"):
    if question.strip():
        with st.spinner("Deebii qopheessaa jira..."):
            try:
                answer = ask_gemini(question, language)
                st.markdown("### Deebii / الإجابة")
                st.markdown(answer)
            except Exception as e:
                st.error(f"Dogoggorri uumame: {e}")
    else:
        st.warning("Maaloo gaaffii kee barreessi.")

# QURAN SEARCH SECTION
st.markdown("""
<div class="section-title">
<h3>📖 Qur'aana Qulqulluu / القرآن الكريم</h3>
</div>
""", unsafe_allow_html=True)

st.write("Suuraa fi lakkoofsa aayataa filadhu.")

col1, col2 = st.columns(2)

with col1:
    surah_number = st.number_input(
        "Lakkoofsa Suuraa (1–114)",
        min_value=1,
        max_value=114,
        value=1
    )

with col2:
    max_ayah = get_surah_ayah_count(int(surah_number))

    ayah_number = st.number_input(
        f"Lakkoofsa Aayataa (1–{max_ayah})",
        min_value=1,
        max_value=max_ayah,
        value=1,
        step=1
    )

if st.button("📖 Aayata Qur'aanaa Barbaadi"):
    ayah_text = get_ayah(int(surah_number), int(ayah_number))

    # OROMO TRANSLATION
    oromo_data = get_oromo_ayah(
        int(surah_number),
        int(ayah_number)
    )

    if oromo_data:
        st.subheader("🌍 Hiikkaa Afaan Oromoo")
        st.write(oromo_data["translation"])

        if oromo_data["footnotes"].strip():
            st.subheader("📚 Ibsa dabalataa")
            st.write(oromo_data["footnotes"])

        st.caption(
            "Madda hiikkaa: Gaalii Abaaboor Abbaagunnaa – QuranEnc"
        )
    else:
        st.warning("Hiikkaan Afaan Oromoo hin argamne.")

    st.markdown(
        f"""
        <div style="
            background:white;
            border:2px solid #d9b44a;
            border-radius:15px;
            padding:25px;
            text-align:right;
            direction:rtl;
            font-size:27px;
            line-height:2.2;
            color:#003b25;
        ">
        {ayah_text}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.caption("Madda: Tanzil Project")

    st.markdown(
        f"""
        <div style="
            background:#fffdf5;
            border:2px solid #d9b44a;
            border-radius:15px;
            padding:20px;
            direction:rtl;
            text-align:right;
            font-size:20px;
            line-height:2;
            color:#003b25;
        ">
        {tafsir_text}
        </div>
        """,
        unsafe_allow_html=True
    )

    oromo_tafsir = get_oromo_tafsir(
        int(surah_number),
        int(ayah_number)
    )

    st.markdown("### 🌿 Hiikaa fi Ibsa Afaan Oromoo")

    if oromo_tafsir:
        st.markdown("**Hiika Aayataa:**")
        st.write(oromo_tafsir["translation"])

        if oromo_tafsir.get("explanation"):
            st.markdown("**Ibsa Aayataa:**")
            st.write(oromo_tafsir["explanation"])

        if oromo_tafsir.get("lesson"):
            st.markdown(
                f"""
                <div style="
                    background:#e8f5e9;
                    color:#003b25;
                    border:2px solid #d9b44a;
                    border-radius:12px;
                    padding:18px;
                    font-size:18px;
                    line-height:1.8;
                ">
                    <strong>🌿 Barumsa Aayataa:</strong><br>
                    {oromo_tafsir["lesson"]}
                </div>
                """,
                unsafe_allow_html=True
            )
    else:
        st.warning("Hiikni Afaan Oromoo aayata kanaa ammatti hin jiru.")

# LEARNING CATEGORIES
st.markdown(
    '<div class="section-title"><h3>📚 Dameewwan Barnootaa / المجالات التعليمية</h3></div>',
    unsafe_allow_html=True
)

categories = [
    ("📖", "القرآن الكريم", "Qur'aana"),
    ("📚", "التفسير", "Tafsiira"),
    ("📜", "الحديث", "Hadiisa"),
    ("🕌", "العقيدة والتوحيد", "Aqeedaa fi Tawhiida"),
    ("⚖️", "الفقه", "Fiqhii"),
    ("🌙", "السيرة النبوية", "Siiraa Nabiyyii ﷺ"),
    ("🏛️", "التاريخ الإسلامي", "Seenaa Islaamaa"),
    ("👳", "فتاوى العلماء", "Fatwaawwan Hayyootaa"),
    ("💡", "المواعظ والنصائح", "Gorsa fi Dhaamsa")
]

for start in range(0, len(categories), 3):
    cols = st.columns(3)
    for col, item in zip(cols, categories[start:start+3]):
        icon, arabic, oromo = item
        with col:
            st.markdown(f"""
            <div class="card">
                <h2>{icon}</h2>
                <h3>{arabic}</h3>
                <p>{oromo}</p>
            </div>
            """, unsafe_allow_html=True)

# FEATURES
st.markdown("""
<div class="section-title">
<h3>🌍 Beekumsa Addunyaa Hundaaf</h3>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

with c1:
    st.success("📱 Bilbilaa fi Laptop")

with c2:
    st.success("🌐 Afaanota hedduu")

with c3:
    st.success("📚 Madda beekumsa amanamaa")

# FOOTER
st.markdown("""
<div class="footer">
    <h3>مركز نور اليقين</h3>
    <h3>NUURUL-YAQIIN ISLAMIC AI</h3>
    <p>Dirree Qaroomina Islaamummaa</p>
    <p>MARKAZA-NUURUL-YAQIIN | 2026</p>
</div>
""", unsafe_allow_html=True)
