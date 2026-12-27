from pathlib import Path
import html
import json

import streamlit as st
import streamlit.components.v1 as components

from predictor_service import CareerSalaryAdvisor


# Konfigurasi halaman
st.set_page_config(
    page_title="Career Salary Advisor",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# Fungsi bantuan
def show_html(content):
    st.html(content)


def safe_text(value):
    return html.escape(str(value))


def count_unique_skills(skill_text):
    if not skill_text.strip():
        return []

    skills = skill_text.replace(";", ",").split(",")

    unique_skills = []
    seen = set()

    for skill in skills:
        skill = skill.strip()
        normalized = skill.casefold()

        if skill and normalized not in seen:
            unique_skills.append(skill)
            seen.add(normalized)

    return unique_skills


def update_skills():
    skills = count_unique_skills(st.session_state.skill_text)
    st.session_state.unique_skills = skills
    st.session_state.skills_count = len(skills)


# Memuat model Machine Learning
@st.cache_resource
def load_advisor():
    model_path = Path(__file__).parent / "salary_model.joblib"

    return CareerSalaryAdvisor(
        model_path=str(model_path)
    )


try:
    advisor = load_advisor()
    dropdown_options = advisor.get_dropdown_options()

except Exception as error:
    st.error(f"Model belum dapat dimuat: {error}")
    st.stop()


# Menyiapkan session state
defaults = {
    "prediction_result": None,
    "submitted_skills": [],
    "skill_text": "",
    "unique_skills": [],
    "skills_count": 0,
    "just_predicted": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Memuat CSS
base_path = Path(__file__).parent
assets_path = base_path / "assets"

style_path = assets_path / "style.css"

st.markdown(
    f"<style>{style_path.read_text(encoding='utf-8')}</style>",
    unsafe_allow_html=True
)

# Memuat animasi
animations_path = assets_path / "animations.js"

components.html(
    f"<script>{animations_path.read_text(encoding='utf-8')}</script>",
    height=0,
)


# Menampilkan halaman utama
show_html("""
<section class="hero" id="home-section">
    <div class="hero-content">
        <div class="eyebrow">
            Career Intelligence System
        </div>

        <h1 class="word-reveal">
            Know your worth. Shape your future.
        </h1>

        <p>
            Understand your career value through Machine Learning-based
            salary estimation and competency competitiveness evaluation
            using Fuzzy Logic.
        </p>
    </div>

    <div class="orbit-art" aria-hidden="true">
        <div class="orbit-core"></div>
        <div class="orbit-dot"></div>
        <div class="orbit-star">✦</div>
    </div>
</section>
""")


# Menampilkan informasi fitur
show_html("""
<div id="insight" class="section-anchor"></div>

<div class="section-kicker">Jelajahi informasi</div>

<div class="section-title word-reveal">
    Lebih dari sekadar estimasi gaji.
</div>

<p class="section-copy">
    Kenali estimasi kompensasi dan posisi kompetensimu
    melalui satu proses analisis yang terintegrasi.
</p>

<div class="feature-grid">

    <div class="feature-card feature-lime">
        <div>
            <div class="feature-title">Prediksi Gaji</div>
            <div class="feature-subtitle">
                Estimasi gaji berdasarkan profil
            </div>
        </div>
        <div class="feature-symbol">↗</div>
    </div>

    <div class="feature-card feature-dark">
        <div>
            <div class="feature-title">Perbandingan Pasar</div>
            <div class="feature-subtitle">
                Pembanding terhadap acuan pasar
            </div>
        </div>
        <div class="feature-symbol">⌁</div>
    </div>

    <div class="feature-card feature-white">
        <div>
            <div class="feature-title">Skor Daya Saing</div>
            <div class="feature-subtitle">
                Evaluasi daya saing kompetensi
            </div>
        </div>
        <div class="feature-symbol">◎</div>
    </div>

    <div class="feature-card feature-lime">
        <div>
            <div class="feature-title">Rekomendasi Karier</div>
            <div class="feature-subtitle">
                Saran berdasarkan hasil evaluasi
            </div>
        </div>
        <div class="feature-symbol">✳</div>
    </div>

</div>
""")


# Mengumpulkan input profil pengguna
show_html("""
<div id="profile-input" class="section-anchor"></div>

<div class="section-kicker">01 / Input profil</div>

<div class="section-title word-reveal">
    Bangun profil kariermu.
</div>

<p class="section-copy">
    Isi informasi pekerjaan, pengalaman, dan kompetensi
    untuk memulai analisis.
</p>
""")


with st.container(border=True):

    st.markdown("**Informasi pekerjaan**")

    col1, col2 = st.columns(2)

    with col1:
        job_title = st.selectbox(
            "Posisi pekerjaan",
            options=dropdown_options["job_title"],
        )

        industry = st.selectbox(
            "Industri",
            options=dropdown_options["industry"],
        )

        company_size = st.selectbox(
            "Ukuran perusahaan",
            options=dropdown_options["company_size"],
        )

    with col2:
        education_level = st.selectbox(
            "Pendidikan terakhir",
            options=dropdown_options["education_level"],
        )

        experience_years = st.number_input(
            "Pengalaman kerja (tahun)",
            min_value=0,
            max_value=20,
            value=1,
            step=1,
        )

        certifications = st.number_input(
            "Jumlah sertifikasi",
            min_value=0,
            max_value=5,
            value=0,
            step=1,
        )

    st.markdown("---")
    st.markdown("**Preferensi pekerjaan**")

    col3, col4 = st.columns(2)

    with col3:
        location = st.selectbox(
            "Lokasi pekerjaan",
            options=dropdown_options["location"],
        )

    with col4:
        remote_labels = {
            "Hybrid": "Hybrid",
            "Yes": "Jarak jauh (WFH)",
            "No": "Di kantor (WFO)",
        }

        remote_work = st.selectbox(
            "Sistem kerja",
            options=dropdown_options["remote_work"],
            format_func=lambda value: remote_labels.get(value, value),
        )

    st.markdown("---")

    show_html("""
    <div class="skill-header">
        <div class="skill-title">
            Kompetensi dan keterampilan
        </div>
        <div class="skill-limit">
            Maksimal 19 keterampilan
        </div>
    </div>
    """)

    st.text_input(
        "Keterampilan yang dikuasai",
        key="skill_text",
        placeholder="Contoh: Python, SQL, Microsoft Excel, Power BI",
        label_visibility="collapsed",
        on_change=update_skills,
    )

    show_html("""
    <div class="skill-hint">
        Masukkan keterampilan yang kamu kuasai dan pisahkan
        setiap nama dengan koma (,). Kamu juga bisa menggunakan
        titik koma (;).
    </div>
    """)

    skill_count = st.session_state.skills_count
    skill_class = "warning" if skill_count > 19 else ""

    show_html(f"""
    <div class="skill-counter {skill_class}">
        <strong>{skill_count} / 19</strong>
        &nbsp; keterampilan terdeteksi
    </div>
    """)

    st.markdown("")

    _, submit_col, _ = st.columns([1, 2, 1])

    with submit_col:
        submit = st.button(
            "ANALISIS PROFIL  →",
            use_container_width=True,
        )


# Memproses input dan menjalankan prediksi
if submit:

    unique_skills = count_unique_skills(
        st.session_state.skill_text
    )

    st.session_state.unique_skills = unique_skills
    st.session_state.skills_count = len(unique_skills)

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
            "certifications": certifications,
        }

        try:
            with st.spinner(
                "Sedang menganalisis profil karier..."
            ):
                result = advisor.predict_and_advise(
                    **input_data
                )

            st.session_state.prediction_result = result
            st.session_state.submitted_skills = unique_skills
            st.session_state.just_predicted = True

        except Exception as error:
            st.session_state.prediction_result = None
            st.session_state.just_predicted = False

            st.error(
                f"Terjadi kesalahan saat melakukan prediksi: {error}"
            )


# Menampilkan navigasi
nav_items = [
    ("Beranda", "#home-section"),
    ("Informasi", "#insight"),
    ("Profil", "#profile-input"),
]

if st.session_state.prediction_result is not None:
    nav_items.extend([
        ("Hasil", "#analysis-result"),
        ("Detail", "#analysis-details"),
    ])

desktop_links = "".join(
    f'<a href="{target}" class="desktop-nav-link">{label}</a>'
    for label, target in nav_items
)

mobile_links = "".join(
    f'<a href="{target}" class="mobile-nav-link">'
    f'{label}<span>↗</span></a>'
    for label, target in nav_items
)

navbar_placeholder = st.empty()

with navbar_placeholder:
    show_html(f"""
    <nav class="nav-shell">
        <div class="nav-inner">

            <a class="nav-brand" href="#home-section">
                ◆ CAREER <span>SALARY</span> ADVISOR
            </a>

            <div class="nav-links">
                {desktop_links}

                <a class="nav-cta" href="#profile-input">
                    Mulai Analisis ↗
                </a>
            </div>

            <button
                class="nav-toggle"
                id="navToggle"
                type="button"
                aria-label="Buka navigasi"
                aria-expanded="false"
            >
                <span></span>
                <span></span>
                <span></span>
            </button>

            <div class="mobile-menu" id="mobileMenu">
                {mobile_links}

                <a href="#profile-input" class="mobile-cta">
                    Mulai Analisis ↗
                </a>
            </div>

        </div>
    </nav>

    <div class="nav-spacer"></div>
    """)


# Memuat interaksi navbar
navbar_script_path = assets_path / "navbar.js"

components.html(
    f"<script>{navbar_script_path.read_text(encoding='utf-8')}</script>",
    height=0,
)


# Menampilkan hasil analisis
if st.session_state.prediction_result is not None:

    result = st.session_state.prediction_result
    salary = result["prediksi_gaji"]
    fuzzy = result["evaluasi_fuzzy"]

    show_html("""
    <div id="analysis-result" class="section-anchor"></div>
    """)

    if st.session_state.just_predicted:
        components.html(
            """
            <script>
                window.parent.document
                    .getElementById("analysis-result")
                    ?.scrollIntoView({
                        behavior: "smooth",
                        block: "start"
                    });
            </script>
            """,
            height=0,
        )

        st.session_state.just_predicted = False

    st.markdown("---")

    # Hasil prediksi gaji
    show_html("""
    <div class="section-kicker">02 / Hasil analisis</div>

    <div class="section-title word-reveal">
        Nilai kompensasi kariermu.
    </div>

    <p class="section-copy">
        Berikut estimasi kompensasi dan evaluasi daya saing
        berdasarkan profil yang kamu masukkan.
    </p>
    """)

    st.success("Analisis berhasil dilakukan.")

    st.markdown("**Estimasi kompensasi**")

    col1, col2 = st.columns(2)

    with col1:
        show_html(f"""
        <div class="metric-card metric-primary">
            <div class="metric-label">
                Prediksi gaji bulanan
            </div>

            <div class="metric-value">
                {safe_text(salary["bulanan_formatted"])}
            </div>

            <div class="metric-note">
                Estimasi pendapatan per bulan
            </div>
        </div>
        """)

    with col2:
        show_html(f"""
        <div class="metric-card metric-dark">
            <div class="metric-label">
                Prediksi gaji tahunan
            </div>

            <div class="metric-value">
                {safe_text(salary["tahunan_formatted"])}
            </div>

            <div class="metric-note">
                Estimasi pendapatan selama 12 bulan
            </div>
        </div>
        """)

    col3, col4 = st.columns(2)

    with col3:
        show_html(f"""
        <div class="metric-card">
            <div class="metric-label">
                Rentang gaji wajar
            </div>

            <div class="metric-value" style="font-size:20px;">
                {safe_text(salary["rentang_wajar_formatted"])}
            </div>

            <div class="metric-note">
                Rentang berdasarkan margin kesalahan model
            </div>
        </div>
        """)

    with col4:
        show_html(f"""
        <div class="metric-card metric-primary">
            <div class="metric-label">
                Acuan gaji pasar
            </div>

            <div class="metric-value">
                {safe_text(salary["acuan_pasar_formatted"])}
            </div>

            <div class="metric-note">
                Referensi pembanding gaji
            </div>
        </div>
        """)

    st.caption(salary["keterangan_acuan"])

    st.markdown("---")

    # Evaluasi kompetensi menggunakan Fuzzy Logic
    show_html("""
    <div class="section-kicker">03 / Evaluasi kompetensi</div>

    <div class="section-title word-reveal">
        Seberapa kompetitif profilmu?
    </div>

    <p class="section-copy">
        Evaluasi kompetensi dan posisi profil berdasarkan
        sistem Fuzzy Logic.
    </p>
    """)

    fuzzy_col, recommendation_col = st.columns([1, 1.5])

    with fuzzy_col:
        show_html(f"""
        <div class="fuzzy-panel">
            <div class="metric-label">
                Skor daya saing
            </div>

            <div class="fuzzy-score">
                {float(fuzzy["skor_daya_saing"]):.1f}
                <span style="font-size:16px;color:#B8B8B2;">
                    / 100
                </span>
            </div>

            <div class="fuzzy-status">
                {safe_text(fuzzy["status_profil"])}
            </div>

            <div class="fuzzy-caption">
                Skor evaluasi profil karier
            </div>
        </div>
        """)

        score = max(
            0.0,
            min(float(fuzzy["skor_daya_saing"]) / 100, 1.0),
        )

        st.progress(score)

    with recommendation_col:
        show_html(f"""
        <div class="recommendation">
            <div class="recommendation-label">
                Rekomendasi karier
            </div>

            <p>
                {safe_text(fuzzy["saran_karier"])}
            </p>
        </div>
        """)

    st.markdown("---")

    # Menampilkan detail analisis
    show_html("""
    <div id="analysis-details" class="section-anchor"></div>

    <div class="section-kicker">04 / Detail analisis</div>

    <div class="section-title word-reveal">
        Mengenal proses penilaian.
    </div>

    <p class="section-copy">
        Informasi tambahan mengenai proses perhitungan
        dan data yang dianalisis.
    </p>
    """)

    show_html(f"""
    <div class="analysis-detail">
        <details>
            <summary>Detail Perhitungan Fuzzy Logic</summary>
            <pre class="json-light">{safe_text(json.dumps(
                fuzzy["detail_fuzzy"],
                indent=2,
                ensure_ascii=False,
                default=str
            ))}</pre>
        </details>
    </div>

    <div class="analysis-detail">
        <details>
            <summary>Detail Profil yang Dianalisis</summary>
            <pre class="json-light">{safe_text(json.dumps(
                result["input_terproses"],
                indent=2,
                ensure_ascii=False,
                default=str
            ))}</pre>
            <p class="detail-subtitle">Keterampilan yang dimasukkan</p>
            <p>{safe_text(", ".join(st.session_state.submitted_skills))}</p>
        </details>
    </div>
    """)


# Menampilkan footer
show_html("""
<div style="
    margin-top:48px;
    padding:20px 0 4px;
    border-top:1px solid #E6E6E1;
    display:flex;
    justify-content:space-between;
    gap:12px;
    flex-wrap:wrap;
    color:#777873;
    font-size:10px;
    letter-spacing:.7px;
">
    <span>◆ CAREER SALARY ADVISOR</span>
    <span>
        MACHINE LEARNING · FUZZY LOGIC · CAREER INSIGHTS
    </span>
</div>
""")