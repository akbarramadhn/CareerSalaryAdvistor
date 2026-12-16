from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from predictor_service import CareerSalaryAdvisor


# Pengaturan halaman
st.set_page_config(
    page_title="Career Salary Advisor",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Menghitung keterampilan unik
def count_unique_skills(skill_text):
    if not skill_text.strip():
        return []

    skill_text = skill_text.replace(";", ",")
    skill_list = skill_text.split(",")

    unique_skills = []
    seen_skills = set()

    for skill in skill_list:
        skill = skill.strip()

        if skill and skill.casefold() not in seen_skills:
            unique_skills.append(skill)
            seen_skills.add(skill.casefold())

    return unique_skills


# Memperbarui jumlah keterampilan
def update_skills():
    skills = count_unique_skills(st.session_state.skill_text)
    st.session_state.unique_skills = skills
    st.session_state.skills_count = len(skills)


# Memuat model
@st.cache_resource
def load_advisor():
    model_path = Path(__file__).parent / "salary_model.joblib"
    return CareerSalaryAdvisor(model_path=str(model_path))


try:
    advisor = load_advisor()
    dropdown_options = advisor.get_dropdown_options()
except Exception as error:
    st.error(f"Model belum dapat dimuat: {error}")
    st.stop()


# Menyimpan hasil prediksi dan input
if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if "submitted_skills" not in st.session_state:
    st.session_state.submitted_skills = []

if "skill_text" not in st.session_state:
    st.session_state.skill_text = ""

if "unique_skills" not in st.session_state:
    st.session_state.unique_skills = []

if "skills_count" not in st.session_state:
    st.session_state.skills_count = 0


# CSS tampilan
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --background: #0E0E10;
    --surface: #1A1A1D;
    --surface-light: #222225;
    --gold: #C9A24B;
    --gold-light: #E0BD69;
    --ivory: #F4EFE6;
    --muted: #A49D90;
    --border: #353438;
}

.stApp {
    background: var(--background);
    color: var(--ivory);
    font-family: 'DM Sans', sans-serif;
}

.main .block-container {
    max-width: 1180px;
    padding: 2rem 2rem 1rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    visibility: hidden;
}

/* Header */
.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 5px 0 24px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 35px;
}

.brand {
    color: var(--ivory);
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand span {
    color: var(--gold);
}

/* Hero */
.hero {
    background: linear-gradient(120deg, #1A1A1D 0%, #171719 100%);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 38px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "";
    position: absolute;
    width: 240px;
    height: 240px;
    border-radius: 50%;
    border: 1px solid rgba(201,162,75,0.15);
    right: -70px;
    top: -100px;
    box-shadow: 0 0 0 30px rgba(201,162,75,0.025),
                0 0 0 60px rgba(201,162,75,0.02);
}

.hero-kicker {
    color: var(--gold);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 15px;
}

.hero h1 {
    color: var(--ivory) !important;
    font-family: 'Playfair Display', serif;
    font-size: clamp(30px, 4vw, 45px);
    line-height: 1.15;
    margin: 0 0 14px;
}

.hero p {
    color: var(--muted) !important;
    font-size: 14px;
    line-height: 1.8;
    max-width: 600px;
    margin: 0;
}

/* Section */
.section-heading {
    color: var(--ivory) !important;
    font-size: 21px;
    font-weight: 700;
    margin: 5px 0 6px;
}

.section-description {
    color: var(--muted) !important;
    font-size: 13px;
    line-height: 1.6;
    margin-bottom: 22px;
}

.section-number {
    color: var(--gold);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 8px;
}

/* Panel */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    border: 1px solid var(--border) !important;
    border-radius: 15px;
    padding: 8px;
}

/* Form labels */
.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: var(--ivory) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Input */
.stApp input,
.stApp textarea,
.stApp [data-baseweb="select"] > div {
    background-color: #242427 !important;
    color: var(--ivory) !important;
    border-color: #454449 !important;
    border-radius: 8px !important;
    -webkit-text-fill-color: var(--ivory) !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #8A8478 !important;
    -webkit-text-fill-color: #8A8478 !important;
    opacity: 1 !important;
}

.stApp [data-baseweb="select"] span {
    color: var(--ivory) !important;
}

.stApp [data-baseweb="select"] svg {
    fill: var(--gold) !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #242427 !important;
}

[data-baseweb="menu"] li {
    color: var(--ivory) !important;
}

.stApp input:focus,
.stApp textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px var(--gold) !important;
}

/* Bagian keterampilan */
.skill-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 4px 0 12px;
}

.skill-title {
    color: var(--ivory);
    font-size: 14px;
    font-weight: 700;
}

.skill-limit {
    color: var(--muted);
    font-size: 11px;
}

.skill-hint {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
    margin-top: 4px;
}

.skill-counter {
    color: var(--muted);
    font-size: 12px;
    margin-top: 7px;
}

.skill-counter strong {
    color: var(--gold);
    font-size: 13px;
}

.skill-counter.warning strong {
    color: #D98D70;
}

/* Caption */
.stApp [data-testid="stCaptionContainer"] p {
    color: var(--muted) !important;
    font-size: 12px !important;
    line-height: 1.6 !important;
}

/* Buttons */
.stButton > button {
    background: var(--gold) !important;
    color: #0E0E10 !important;
    border: 1px solid var(--gold) !important;
    border-radius: 9px;
    min-height: 46px;
    font-size: 14px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: var(--gold-light) !important;
    border-color: var(--gold-light) !important;
    color: #0E0E10 !important;
}

/* Result cards */
.metric-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 21px;
    min-height: 125px;
    height: 100%;
}

.metric-card.primary {
    background: linear-gradient(145deg, #29251C, #1A1A1D);
    border-color: #806633;
}

.metric-label {
    color: var(--muted);
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 13px;
}

.metric-value {
    color: var(--gold);
    font-size: clamp(19px, 2.2vw, 26px);
    font-weight: 800;
    line-height: 1.35;
    overflow-wrap: anywhere;
}

.metric-note {
    color: var(--muted);
    font-size: 11px;
    margin-top: 9px;
}

/* Fuzzy panel */
.fuzzy-panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 24px;
    height: 100%;
}

.fuzzy-score {
    color: var(--gold);
    font-size: 42px;
    font-weight: 800;
    line-height: 1.2;
    margin: 12px 0 5px;
}

.fuzzy-status {
    color: var(--ivory);
    font-size: 15px;
    font-weight: 700;
}

.fuzzy-caption {
    color: var(--muted);
    font-size: 12px;
}

/* Recommendation */
.recommendation {
    background: #211E17;
    border: 1px solid #725D32;
    border-radius: 15px;
    padding: 24px;
    height: 100%;
}

.recommendation-label {
    color: var(--gold);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.4px;
    margin-bottom: 12px;
}

.recommendation p {
    color: var(--ivory) !important;
    font-size: 14px;
    line-height: 1.8;
    margin: 0;
}

/* Progress */
.stProgress > div > div > div {
    background: var(--gold) !important;
}

/* Expander */
div[data-testid="stExpander"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
}

div[data-testid="stExpander"] summary p {
    color: var(--ivory) !important;
    font-weight: 600;
}

/* Footer */
.footer {
    border-top: 1px solid var(--border);
    margin-top: 18px;
    padding: 8px 0 2px;
    text-align: center;
    color: var(--muted);
    font-size: 9px;
    line-height: 1.3;
    letter-spacing: 0.3px;
}

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: var(--border);
}

@media (max-width: 700px) {
    .main .block-container {
        padding: 1rem 1rem 0.5rem;
    }

    .hero {
        padding: 25px;
    }

    .hero h1 {
        font-size: 31px;
    }

    .skill-header {
        gap: 8px;
    }
}
</style>
""", unsafe_allow_html=True)


# Memuat hasil dan data awal
if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if "submitted_skills" not in st.session_state:
    st.session_state.submitted_skills = []

if "skill_text" not in st.session_state:
    st.session_state.skill_text = ""

if "unique_skills" not in st.session_state:
    st.session_state.unique_skills = []

if "skills_count" not in st.session_state:
    st.session_state.skills_count = 0


# Header aplikasi
st.markdown("""
<div class="topbar">
    <div class="brand">CAREER<span> </span>ADVISOR</div>
</div>

<div class="hero">
    <div class="hero-kicker">Career Intelligence System</div>
    <h1>Know Your Worth.<br>Shape Your Future.</h1>
    <p>
        Temukan estimasi gaji berdasarkan profil karier dan pahami
        tingkat daya saing kompetensimu melalui Machine Learning
        dan Fuzzy Logic.
    </p>
</div>
""", unsafe_allow_html=True)


# Form profil karier
st.markdown(
    '<div class="section-number">01 PROFILE INPUT</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="section-heading">Ceritakan Profil Kariermu</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="section-description">Isi informasi pekerjaan, pengalaman, dan kompetensi untuk memulai analisis.</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    st.markdown("**Informasi pekerjaan**")
    col1, col2 = st.columns(2)

    with col1:
        job_title = st.selectbox(
            "Posisi pekerjaan",
            options=dropdown_options["job_title"]
        )

        industry = st.selectbox(
            "Industri",
            options=dropdown_options["industry"]
        )

        company_size = st.selectbox(
            "Ukuran perusahaan",
            options=dropdown_options["company_size"]
        )

    with col2:
        education_level = st.selectbox(
            "Pendidikan terakhir",
            options=dropdown_options["education_level"]
        )

        experience_years = st.number_input(
            "Pengalaman kerja (tahun)",
            min_value=0,
            max_value=20,
            value=1,
            step=1
        )

        certifications = st.number_input(
            "Jumlah sertifikasi",
            min_value=0,
            max_value=5,
            value=0,
            step=1
        )

    st.markdown("---")
    st.markdown("**Preferensi pekerjaan**")

    col3, col4 = st.columns(2)

    with col3:
        location = st.selectbox(
            "Lokasi pekerjaan",
            options=dropdown_options["location"]
        )

    with col4:
        remote_labels = {
            "Hybrid": "Hybrid",
            "Yes": "Full Remote (WFH)",
            "No": "Full On-site (WFO)"
        }

        remote_work = st.selectbox(
            "Sistem kerja",
            options=dropdown_options["remote_work"],
            format_func=lambda value: remote_labels.get(value, value)
        )

    st.markdown("---")

    # Input keterampilan
    st.markdown("""
    <div class="skill-header">
        <div class="skill-title">Kompetensi dan keterampilan</div>
        <div class="skill-limit">Maksimal 19 skill</div>
    </div>
    """, unsafe_allow_html=True)

    st.text_input(
        "Keterampilan yang dikuasai",
        key="skill_text",
        placeholder="Contoh: Python, SQL, Microsoft Excel, Power BI",
        label_visibility="collapsed",
        on_change=update_skills
    )

    st.markdown(
        '<div class="skill-hint">Masukkan keterampilan yang kamu kuasai dan pisahkan setiap nama dengan koma (,).</div>',
        unsafe_allow_html=True
    )

    skill_count = st.session_state.skills_count
    skill_class = "warning" if skill_count > 19 else ""

    st.markdown(
        f"""
        <div class="skill-counter {skill_class}">
            <strong>{skill_count} / 19</strong>
            &nbsp; keterampilan terdeteksi
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("")

    # Tombol analisis
    _, submit_col, _ = st.columns([1, 2, 1])

    with submit_col:
        submit = st.button(
            "ANALISIS PROFIL  →",
            use_container_width=True
        )


# Menjalankan prediksi
if submit:
    unique_skills = st.session_state.unique_skills
    skills_count = len(unique_skills)

    if skills_count == 0:
        st.warning("Masukkan minimal satu keterampilan.")

    elif skills_count > 19:
        st.warning("Jumlah keterampilan maksimal adalah 19.")

    else:
        input_data = {
            "job_title": job_title,
            "experience_years": experience_years,
            "education_level": education_level,
            "skills_count": skills_count,
            "industry": industry,
            "company_size": company_size,
            "location": location,
            "remote_work": remote_work,
            "certifications": certifications
        }

        try:
            with st.spinner("Sedang menganalisis profil karier..."):
                result = advisor.predict_and_advise(**input_data)

            st.session_state.prediction_result = result
            st.session_state.submitted_skills = unique_skills

        except Exception as error:
            st.session_state.prediction_result = None
            st.error(f"Terjadi kesalahan saat melakukan prediksi: {error}")


# Menampilkan hasil
if st.session_state.prediction_result is not None:

    result = st.session_state.prediction_result
    salary = result["prediksi_gaji"]
    fuzzy = result["evaluasi_fuzzy"]

    st.markdown('<div id="hasil-prediksi"></div>', unsafe_allow_html=True)

    components.html("""
        <script>
            window.parent.document.getElementById("hasil-prediksi")
                ?.scrollIntoView({ behavior: "smooth", block: "start" });
        </script>
    """, height=0)

    st.markdown("---")

    st.markdown(
        '<div class="section-number">02 ANALYSIS RESULT</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-heading">Hasil Analisis Karier</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Berikut estimasi kompensasi dan evaluasi daya saing berdasarkan profil yang kamu masukkan.</div>',
        unsafe_allow_html=True
    )

    st.success("Analisis berhasil dilakukan.")

    # Ringkasan gaji
    st.markdown("**Estimasi kompensasi**")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="metric-card primary">
            <div class="metric-label">PREDIKSI GAJI BULANAN</div>
            <div class="metric-value">{salary["bulanan_formatted"]}</div>
            <div class="metric-note">Estimasi pendapatan per bulan</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">PREDIKSI GAJI TAHUNAN</div>
            <div class="metric-value">{salary["tahunan_formatted"]}</div>
            <div class="metric-note">Estimasi pendapatan selama 12 bulan</div>
        </div>
        """, unsafe_allow_html=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">RENTANG GAJI WAJAR</div>
            <div class="metric-value" style="font-size:20px;">
                {salary["rentang_wajar_formatted"]}
            </div>
            <div class="metric-note">Rentang berdasarkan margin kesalahan model</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">ACUAN GAJI PASAR</div>
            <div class="metric-value">{salary["acuan_pasar_formatted"]}</div>
            <div class="metric-note">Referensi pembanding gaji</div>
        </div>
        """, unsafe_allow_html=True)

    st.caption(salary["keterangan_acuan"])

    st.markdown("---")

    # Evaluasi fuzzy
    st.markdown(
        '<div class="section-number">03 FUZZY EVALUATION</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-heading">Daya Saing Profil</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Evaluasi kompetensi dan posisi profil berdasarkan sistem Fuzzy Logic.</div>',
        unsafe_allow_html=True
    )

    fuzzy_col, recommendation_col = st.columns([1, 1.5])

    with fuzzy_col:
        st.markdown(f"""
        <div class="fuzzy-panel">
            <div class="metric-label">SKOR DAYA SAING</div>
            <div class="fuzzy-score">
                {float(fuzzy["skor_daya_saing"]):.1f}
                <span style="font-size:16px;color:#8A8478;"> / 100</span>
            </div>
            <div class="fuzzy-status">{fuzzy["status_profil"]}</div>
            <div class="fuzzy-caption" style="margin-top:12px;">
                Skor evaluasi profil karier
            </div>
        </div>
        """, unsafe_allow_html=True)

        score = max(
            0.0,
            min(float(fuzzy["skor_daya_saing"]) / 100, 1.0)
        )
        st.progress(score)

    with recommendation_col:
        st.markdown(f"""
        <div class="recommendation">
            <div class="recommendation-label">CAREER RECOMMENDATION</div>
            <p>{fuzzy["saran_karier"]}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Detail analisis
    st.markdown(
        '<div class="section-number">04 ANALYSIS DETAILS</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-heading">Detail Analisis</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">Informasi tambahan mengenai proses perhitungan dan data yang dianalisis.</div>',
        unsafe_allow_html=True
    )

    with st.expander("Detail Perhitungan Fuzzy Logic"):
        st.write(fuzzy["detail_fuzzy"])

    with st.expander("Detail Profil yang Dianalisis"):
        st.json(result["input_terproses"])

        st.markdown("**Keterampilan yang dimasukkan**")
        st.write(", ".join(st.session_state.submitted_skills))


# Footer
st.markdown("""
<div class="footer">
    CAREER ADVISOR · MACHINE LEARNING & FUZZY LOGIC
</div>
""", unsafe_allow_html=True)