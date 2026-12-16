"""
Modul 2: Sistem Inferensi Fuzzy Mamdani (Evaluasi Daya Saing & Rekomendasi Karier)
Teknik Cerdas 2: Logika Fuzzy Mamdani (Fuzzifikasi -> 27 Aturan IF-THEN -> Agregasi -> Defuzzifikasi Centroid)
"""

import numpy as np
import matplotlib.pyplot as plt


def trapmf(x: np.ndarray, params: tuple) -> np.ndarray:
    """Fungsi keanggotaan trapesium (a, b, c, d)."""
    a, b, c, d = params
    y = np.zeros_like(x, dtype=float)
    if b > a:
        idx = (x > a) & (x < b)
        y[idx] = (x[idx] - a) / (b - a)
    y[(x >= b) & (x <= c)] = 1.0
    if d > c:
        idx = (x > c) & (x < d)
        y[idx] = (d - x[idx]) / (d - c)
    return np.clip(y, 0.0, 1.0)


def trimf(x: np.ndarray, params: tuple) -> np.ndarray:
    """Fungsi keanggotaan segitiga (a, b, c)."""
    a, b, c = params
    y = np.zeros_like(x, dtype=float)
    if b > a:
        idx = (x > a) & (x <= b)
        y[idx] = (x[idx] - a) / (b - a)
    if c > b:
        idx = (x > b) & (x < c)
        y[idx] = (c - x[idx]) / (c - b)
    if a == b:
        y[x == a] = 1.0
    if b == c:
        y[x == c] = 1.0
    return np.clip(y, 0.0, 1.0)


class MamdaniFuzzyAdvisor:
    """Mesin Inferensi Fuzzy Mamdani untuk mengevaluasi daya saing profil mahasiswa."""

    def __init__(self):
        # Universe of discourse
        self.x_rasio = np.linspace(50, 180, 500)      # Persentase gaji prediksi vs acuan pasar (%)
        self.x_exp = np.linspace(0, 20, 400)          # Pengalaman kerja (tahun)
        self.x_komp = np.linspace(0, 100, 400)        # Skor kompetensi gabungan (0-100)
        self.x_out = np.linspace(0, 100, 500)         # Output skor daya saing (0-100)

        # Definisi parameter himpunan fuzzy (dikalibrasi untuk mahasiswa & lulusan baru)
        self.mf_rasio = {
            "rendah": ("trap", (50, 50, 80, 94)),
            "sesuai": ("tri", (86, 102, 118)),
            "tinggi": ("trap", (110, 126, 180, 180)),
        }
        self.mf_exp = {
            "pemula": ("trap", (0, 0, 1.5, 3.5)),
            "menengah": ("tri", (2.0, 5.0, 8.5)),
            "senior": ("trap", (7.0, 10.0, 20.0, 20.0)),
        }
        self.mf_komp = {
            "dasar": ("trap", (0, 0, 24, 42)),
            "cukup": ("tri", (32, 50, 68)),
            "kuat": ("trap", (58, 74, 100, 100)),
        }
        self.mf_out = {
            "standar": ("trap", (0, 0, 32, 48)),
            "kompetitif": ("tri", (40, 60, 76)),
            "sangat_kompetitif": ("trap", (70, 84, 100, 100)),
        }

        # Basis 27 Aturan IF-THEN Lengkap: (rasio_pasar, pengalaman, kompetensi) -> output
        self.rules = [
            # Rasio gaji di bawah pasar ('rendah')
            ("rendah", "pemula", "dasar", "standar"),
            ("rendah", "pemula", "cukup", "standar"),
            ("rendah", "pemula", "kuat", "kompetitif"),
            ("rendah", "menengah", "dasar", "standar"),
            ("rendah", "menengah", "cukup", "kompetitif"),
            ("rendah", "menengah", "kuat", "kompetitif"),
            ("rendah", "senior", "dasar", "kompetitif"),
            ("rendah", "senior", "cukup", "kompetitif"),
            ("rendah", "senior", "kuat", "sangat_kompetitif"),
            # Rasio gaji sesuai pasar ('sesuai')
            ("sesuai", "pemula", "dasar", "standar"),
            ("sesuai", "pemula", "cukup", "kompetitif"),
            ("sesuai", "pemula", "kuat", "kompetitif"),
            ("sesuai", "menengah", "dasar", "kompetitif"),
            ("sesuai", "menengah", "cukup", "kompetitif"),
            ("sesuai", "menengah", "kuat", "sangat_kompetitif"),
            ("sesuai", "senior", "dasar", "kompetitif"),
            ("sesuai", "senior", "cukup", "sangat_kompetitif"),
            ("sesuai", "senior", "kuat", "sangat_kompetitif"),
            # Rasio gaji di atas pasar ('tinggi')
            ("tinggi", "pemula", "dasar", "kompetitif"),
            ("tinggi", "pemula", "cukup", "kompetitif"),
            ("tinggi", "pemula", "kuat", "sangat_kompetitif"),
            ("tinggi", "menengah", "dasar", "kompetitif"),
            ("tinggi", "menengah", "cukup", "sangat_kompetitif"),
            ("tinggi", "menengah", "kuat", "sangat_kompetitif"),
            ("tinggi", "senior", "dasar", "sangat_kompetitif"),
            ("tinggi", "senior", "cukup", "sangat_kompetitif"),
            ("tinggi", "senior", "kuat", "sangat_kompetitif"),
        ]

    @staticmethod
    def _eval_mf(val: float, mf_def: tuple) -> float:
        kind, params = mf_def
        arr = np.array([val], dtype=float)
        return float(trapmf(arr, params)[0] if kind == "trap" else trimf(arr, params)[0])

    @staticmethod
    def compute_competency_score(skills_count: int, certifications: int) -> float:
        """
        Menggabungkan jumlah skill (1-19) dan sertifikasi (0-5) menjadi skor 0-100
        dengan acuan standar kesiapan mahasiswa/junior (12+ skill & 4+ sertifikat = penuh).
        """
        skill_norm = np.clip((skills_count - 1) / 13.0, 0.0, 1.0) * 100.0
        cert_norm = np.clip(certifications / 4.0, 0.0, 1.0) * 100.0
        return round(float(0.60 * skill_norm + 0.40 * cert_norm), 2)

    def evaluate(
        self,
        predicted_salary: float,
        market_reference_salary: float,
        experience_years: int,
        skills_count: int,
        certifications: int,
    ) -> dict:
        """Menjalankan inferensi Mamdani lengkap dan menghasilkan skor + rekomendasi."""
        # 1. Hitung input crisp
        rasio_val = float(np.clip((predicted_salary / max(market_reference_salary, 1.0)) * 100.0, 50.0, 180.0))
        exp_val = float(np.clip(experience_years, 0, 20))
        komp_val = self.compute_competency_score(skills_count, certifications)

        # 2. Fuzzifikasi
        deg_rasio = {k: self._eval_mf(rasio_val, v) for k, v in self.mf_rasio.items()}
        deg_exp = {k: self._eval_mf(exp_val, v) for k, v in self.mf_exp.items()}
        deg_komp = {k: self._eval_mf(komp_val, v) for k, v in self.mf_komp.items()}

        # 3. Evaluasi Aturan & Agregasi (MIN untuk AND, MAX untuk agregasi)
        aggregated = np.zeros_like(self.x_out)
        active_rules = []
        for r_rasio, r_exp, r_komp, r_out in self.rules:
            alpha = min(deg_rasio[r_rasio], deg_exp[r_exp], deg_komp[r_komp])
            if alpha > 0:
                kind, params = self.mf_out[r_out]
                out_curve = trapmf(self.x_out, params) if kind == "trap" else trimf(self.x_out, params)
                aggregated = np.fmax(aggregated, np.fmin(alpha, out_curve))
                active_rules.append(
                    f"IF Rasio={r_rasio} AND Pengalaman={r_exp} AND Kompetensi={r_komp} THEN {r_out} (α={alpha:.2f})"
                )

        # 4. Defuzzifikasi (Centroid)
        if np.sum(aggregated) == 0:
            crisp_score = 50.0
        else:
            crisp_score = float(np.sum(self.x_out * aggregated) / np.sum(aggregated))

        crisp_score = round(crisp_score, 1)

        # Klasifikasi label status & saran aksi konkret bagi mahasiswa
        if crisp_score < 48.0:
            status = "Entry-Level Standar"
            saran = (
                "Profil Anda berada pada kategori awal untuk posisi ini. "
                "Disarankan menambah minimal 2–3 skill teknis utama serta 1–2 sertifikasi relevan "
                "untuk meningkatkan daya tawar gaji sebelum melamar."
            )
        elif crisp_score < 74.0:
            status = "Kompetitif"
            saran = (
                "Profil Anda sudah kompetitif dan sesuai dengan standar pasar kerja saat ini. "
                "Mengincar perusahaan skala Large/Enterprise atau skema kerja Remote/Hybrid dapat membuka peluang kompensasi lebih tinggi."
            )
        else:
            status = "Sangat Kompetitif"
            saran = (
                "Profil Anda memiliki daya tawar tinggi di atas rata-rata kandidat selevel. "
                "Anda berada pada posisi kuat untuk menegosiasikan penawaran di batas atas rentang gaji pasar."
            )

        return {
            "skor_daya_saing": crisp_score,
            "status_profil": status,
            "saran_karier": saran,
            "detail_fuzzy": {
                "rasio_terhadap_pasar_persen": round(rasio_val, 1),
                "skor_kompetensi": komp_val,
                "derajat_keanggotaan": {
                    "rasio_pasar": {k: round(v, 3) for k, v in deg_rasio.items()},
                    "pengalaman": {k: round(v, 3) for k, v in deg_exp.items()},
                    "kompetensi": {k: round(v, 3) for k, v in deg_komp.items()},
                },
                "jumlah_aturan_aktif": len(active_rules),
                "aturan_aktif": active_rules,
            },
        }

    def plot_membership_functions(self, output_path: str = "fungsi_keanggotaan_fuzzy.png"):
        """Menghasilkan grafik 4 fungsi keanggotaan fuzzy untuk Bab 3.5 laporan."""
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))

        panels = [
            (axes[0, 0], self.x_rasio, self.mf_rasio, "Input 1: Rasio Gaji terhadap Pasar (%)", "Persentase (%)"),
            (axes[0, 1], self.x_exp, self.mf_exp, "Input 2: Pengalaman Kerja (Tahun)", "Tahun"),
            (axes[1, 0], self.x_komp, self.mf_komp, "Input 3: Skor Kesiapan Kompetensi", "Skor (0–100)"),
            (axes[1, 1], self.x_out, self.mf_out, "Output: Skor Daya Saing Profil", "Skor (0–100)"),
        ]
        palette = ["#d97706", "#0284c7", "#0f766e"]

        for ax, x_arr, mf_dict, title, xlabel in panels:
            for (label, (kind, params)), color in zip(mf_dict.items(), palette):
                y_arr = trapmf(x_arr, params) if kind == "trap" else trimf(x_arr, params)
                ax.plot(x_arr, y_arr, label=label.replace("_", " ").title(), linewidth=2.2, color=color)
                ax.fill_between(x_arr, 0, y_arr, alpha=0.12, color=color)
            ax.set_title(title, fontsize=10.5, fontweight="bold")
            ax.set_xlabel(xlabel)
            ax.set_ylabel("Derajat Keanggotaan (μ)")
            ax.set_ylim(-0.05, 1.12)
            ax.grid(True, linestyle="--", alpha=0.35)
            ax.legend(loc="best", fontsize=8.5)

        plt.tight_layout()
        plt.savefig(output_path, dpi=200)
        plt.close()
        print(f"[Saved] Grafik fungsi keanggotaan Fuzzy tersimpan di: {output_path}")


if __name__ == "__main__":
    advisor = MamdaniFuzzyAdvisor()
    advisor.plot_membership_functions()
