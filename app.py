import streamlit as st

from inference_engine import run_inference
from knowledge_base import CF_OPTIONS, SYMPTOMS

st.set_page_config(
    page_title="Sistem Pakar Diagnosis Jaringan Wi-Fi & Internet",
    page_icon="📶",
    layout="wide",
)


def reset_consultation() -> None:
    """Mereset seluruh pilihan gejala dan hasil konsultasi."""
    for sid in SYMPTOMS:
        st.session_state[f"symptom_{sid}"] = "Tidak Mengalami / Tidak Tahu"
    st.session_state["has_submitted"] = False
    st.session_state["last_output"] = None


if "has_submitted" not in st.session_state:
    st.session_state["has_submitted"] = False
if "last_output" not in st.session_state:
    st.session_state["last_output"] = None

st.title("📶 Sistem Pakar Diagnosis Masalah Jaringan Wi-Fi & Koneksi Internet")
st.caption(
    "Metode Penalaran: **Forward Chaining + Certainty Factor (CF)** | "
    "Prototipe akademik mata kuliah Kecerdasan Buatan"
)

with st.expander("Petunjuk Penggunaan & Batasan Sistem", expanded=not st.session_state["has_submitted"]):
    st.markdown(
        """
        1. Pilih **tingkat keyakinan** pada gejala jaringan Wi-Fi atau internet yang sedang dialami (`G01`–`G12`).
        2. Klik **Jalankan Diagnosis** untuk memproses aturan (*Forward Chaining*) dan menghitung tingkat kepastian (*Certainty Factor*).
        3. Periksa **Diagnosis Utama**, **Daftar Aturan Aktif**, serta **Langkah Inferensi** yang ditampilkan.
        4. Klik **Ulangi Konsultasi** untuk menguji skenario lain secara mandiri.

        **Batasan:** aplikasi ini merupakan prototipe akademik berbasis aturan, bukan alat pemantau jaringan *real-time*.
        Hasilnya adalah indikasi awal dan tetap perlu diperiksa oleh teknisi jaringan bila gangguan berlanjut.
        """
    )

st.subheader("1. Form Konsultasi Gejala")
user_facts = {}
option_labels = list(CF_OPTIONS.keys())
col_left, col_right = st.columns(2)
symptom_items = list(SYMPTOMS.items())
mid = (len(symptom_items) + 1) // 2

with col_left:
    for code, desc in symptom_items[:mid]:
        key = f"symptom_{code}"
        if key not in st.session_state:
            st.session_state[key] = "Tidak Mengalami / Tidak Tahu"
        chosen = st.selectbox(f"**{code}** — {desc}", options=option_labels, key=key)
        user_facts[code] = CF_OPTIONS[chosen]

with col_right:
    for code, desc in symptom_items[mid:]:
        key = f"symptom_{code}"
        if key not in st.session_state:
            st.session_state[key] = "Tidak Mengalami / Tidak Tahu"
        chosen = st.selectbox(f"**{code}** — {desc}", options=option_labels, key=key)
        user_facts[code] = CF_OPTIONS[chosen]

btn_col1, btn_col2, _ = st.columns([1.4, 1.3, 4.3])
with btn_col1:
    submit_clicked = st.button("🔍 Jalankan Diagnosis", type="primary", use_container_width=True)
with btn_col2:
    st.button("🔄 Ulangi Konsultasi", on_click=reset_consultation, use_container_width=True)

if submit_clicked:
    if not any(value > 0.0 for value in user_facts.values()):
        st.warning(
            "Validasi Input: Silakan pilih minimal satu gejala dengan tingkat keyakinan selain "
            "'Tidak Mengalami / Tidak Tahu' sebelum menjalankan diagnosis."
        )
        st.session_state["has_submitted"] = False
        st.session_state["last_output"] = None
    else:
        st.session_state["last_output"] = run_inference(user_facts)
        st.session_state["has_submitted"] = True

if st.session_state["has_submitted"] and st.session_state["last_output"] is not None:
    st.divider()
    st.subheader("2. Hasil Diagnosis & Penjelasan Penalaran")
    output = st.session_state["last_output"]
    ranked = output["ranked_results"]
    active_rules = output["active_rules"]
    steps = output["steps"]

    if not ranked:
        st.info(
            "Gejala yang dipilih belum memicu aturan lengkap (`IF ... THEN ...`) pada basis pengetahuan saat ini. "
            "Coba tambahkan gejala pendukung lain atau klik **Ulangi Konsultasi**."
        )
    else:
        top = ranked[0]
        st.success(
            f"**Diagnosis Utama: {top['code']} — {top['name']}** "
            f"(Tingkat Keyakinan CF: **{top['cf']:.4f}** / **{top['percent']:.2f}%**)"
        )
        st.markdown(f"**Rekomendasi Penanganan:** {top['solution']}")

        if len(ranked) > 1:
            st.markdown("**Kemungkinan Diagnosis Lainnya:**")
            st.table([{
                "Kode": item["code"], "Diagnosis": item["name"],
                "Nilai CF": f"{item['cf']:.4f}", "Persentase": f"{item['percent']:.2f}%"
            } for item in ranked[1:]])

        st.markdown("### Aturan Aktif (*Active Rules*)")
        st.table([{
            "Aturan": r["rule_id"], "Kondisi": r["condition_text"],
            "Kesimpulan": f"{r['target']} ({r['target_name']})",
            "CF Pakar": f"{r['cf_expert']:.2f}",
            "CF User": f"{r['agg_user_cf']:.2f}",
            "CF Rule": f"{r['cf_rule']:.4f}",
            "CF Gabungan": f"{r['total_cf']:.4f}",
        } for r in active_rules])

        st.markdown("### Langkah Inferensi (*Forward Chaining + CF*)")
        for idx, step_text in enumerate(steps, start=1):
            st.markdown(f"{idx}. {step_text}")
