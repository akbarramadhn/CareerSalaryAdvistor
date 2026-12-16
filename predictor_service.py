"""
Modul 3: Layanan Integrasi Hibrida (Bridge antara Model ML, Logika Fuzzy, dan Frontend Web)
File inilah yang langsung di-import oleh bagian Web/UI.
"""

import joblib
import numpy as np
import pandas as pd
from fuzzy_engine import MamdaniFuzzyAdvisor


def format_rupiah(nominal: float) -> str:
    """Memformat angka menjadi string mata uang Rupiah (contoh: Rp 8.500.000)."""
    return f"Rp {int(round(nominal)):,}".replace(",", ".")


class CareerSalaryAdvisor:
    """Kelas utama yang menggabungkan Regresi Log-Linear dan Logika Fuzzy Mamdani."""

    def __init__(self, model_path: str = "salary_model.joblib"):
        artifact = joblib.load(model_path)
        self.model = artifact["model"]
        self.feature_columns = artifact["feature_columns"]
        self.raw_features = artifact["raw_features"]
        self.categorical_options = artifact["categorical_options"]
        self.job_benchmarks = artifact["job_benchmarks"]
        self.fg_benchmarks = artifact["fg_benchmarks"]
        self.mae_margin = float(artifact["mae_margin"])
        self.metrics = artifact["metrics"]
        self.fuzzy_engine = MamdaniFuzzyAdvisor()

    def get_dropdown_options(self) -> dict:
        """Mengembalikan daftar pilihan valid untuk dropdown pada antarmuka web."""
        return self.categorical_options

    def predict_and_advise(
        self,
        job_title: str,
        experience_years: int,
        education_level: str,
        skills_count: int,
        industry: str,
        company_size: str,
        location: str,
        remote_work: str,
        certifications: int,
    ) -> dict:
        """
        Menjalankan alur hibrida end-to-end:
        1. Validasi & praproses input pengguna
        2. Teknik 1 (Log-Linear Ridge): Prediksi estimasi gaji bulanan & tahunan (IDR)
        3. Teknik 2 (Logika Fuzzy Mamdani): Evaluasi daya saing profil & saran karier
        """
        # Validasi nilai numerik
        exp_clean = int(np.clip(experience_years, 0, 20))
        skills_clean = int(np.clip(skills_count, 1, 19))
        certs_clean = int(np.clip(certifications, 0, 5))

        # Penyesuaian konsistensi logika jika lokasi == 'Remote'
        remote_clean = "Yes" if location == "Remote" and remote_work == "No" else remote_work

        input_df = pd.DataFrame(
            [
                {
                    "job_title": job_title,
                    "experience_years": exp_clean,
                    "education_level": education_level,
                    "skills_count": skills_clean,
                    "industry": industry,
                    "company_size": company_size,
                    "location": location,
                    "remote_work": remote_clean,
                    "certifications": certs_clean,
                }
            ]
        )

        # Teknik 1: Prediksi gaji menggunakan Regresi Log-Linear
        X_encoded = pd.get_dummies(input_df[self.raw_features]).reindex(
            columns=self.feature_columns, fill_value=0
        )
        pred_log = float(self.model.predict(X_encoded)[0])
        predicted_monthly = float(np.round(np.exp(pred_log) / 50_000) * 50_000)
        predicted_annual = predicted_monthly * 12

        # Rentang wajar berdasarkan margin galat model (MAE)
        lower_bound = max(2_500_000.0, np.round((predicted_monthly - self.mae_margin) / 50_000) * 50_000)
        upper_bound = np.round((predicted_monthly + self.mae_margin) / 50_000) * 50_000

        # Acuan pasar: gunakan median entry-level jika pengalaman <= 2 tahun, selain itu median posisi
        if exp_clean <= 2 and job_title in self.fg_benchmarks:
            market_ref = float(self.fg_benchmarks[job_title]["median"])
            benchmark_label = f"Median Fresh Graduate / Entry-Level ({job_title})"
        else:
            market_ref = float(self.job_benchmarks[job_title]["median"])
            benchmark_label = f"Median Nasional Semua Level ({job_title})"

        # Teknik 2: Teruskan hasil prediksi ML ke Mesin Inferensi Fuzzy Mamdani
        fuzzy_result = self.fuzzy_engine.evaluate(
            predicted_salary=predicted_monthly,
            market_reference_salary=market_ref,
            experience_years=exp_clean,
            skills_count=skills_clean,
            certifications=certs_clean,
        )

        return {
            "input_terproses": {
                "job_title": job_title,
                "experience_years": exp_clean,
                "education_level": education_level,
                "skills_count": skills_clean,
                "industry": industry,
                "company_size": company_size,
                "location": location,
                "remote_work": remote_clean,
                "certifications": certs_clean,
            },
            "prediksi_gaji": {
                "bulanan_idr": int(predicted_monthly),
                "bulanan_formatted": format_rupiah(predicted_monthly),
                "tahunan_idr": int(predicted_annual),
                "tahunan_formatted": format_rupiah(predicted_annual),
                "rentang_wajar_formatted": f"{format_rupiah(lower_bound)} – {format_rupiah(upper_bound)}",
                "acuan_pasar_idr": int(market_ref),
                "acuan_pasar_formatted": format_rupiah(market_ref),
                "keterangan_acuan": benchmark_label,
            },
            "evaluasi_fuzzy": fuzzy_result,
        }


if __name__ == "__main__":
    import json
    advisor = CareerSalaryAdvisor()
    contoh = advisor.predict_and_advise(
        job_title="Data Analyst",
        experience_years=1,
        education_level="Bachelor",
        skills_count=7,
        industry="Technology",
        company_size="Medium",
        location="Jakarta",
        remote_work="Hybrid",
        certifications=2,
    )
    print(json.dumps(contoh, indent=2, ensure_ascii=False))
