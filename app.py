
import streamlit as st
from datetime import date, datetime, timedelta, timezone
from dateutil.relativedelta import relativedelta

# Konfigurasi halaman
st.set_page_config(
    page_title="Penghitung Usia",
    page_icon="🎂",
    layout="centered"
)

# Desain
st.markdown("""
<style>

.stApp {
    background-color: #FFFFFF;
    color: #1E293B;
}

/* Judul */
h1, h2, h3 {
    color: #0F172A !important;
}

/* Teks biasa */
p, label {
    color: #1E293B;
}

/* Tombol */
.stButton > button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
}

/* Teks di dalam tombol */
.stButton > button p {
    color: #FFFFFF !important;
}

/* Kotak notifikasi */
.stAlert {
    color: #FFFFFF !important;
}

.stAlert p,
.stAlert span,
.stAlert div {
    color: #FFFFFF !important;
}

/* Angka hasil */
[data-testid="stMetricValue"] {
    color: #1D4ED8 !important;
}

[data-testid="stMetricLabel"] {
    color: #475569 !important;
}


</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🎂 AGE CALCULATOR</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Aplikasi Penghitung Usia Detail</div>',
    unsafe_allow_html=True
)

st.write("")
st.write("Masukkan tanggal lahir untuk mengetahui usia kamu.")

# Tanggal sekarang WIB
today = datetime.now(
    timezone(timedelta(hours=7))
).date()

# Input tanggal lahir
tanggal_lahir = st.date_input(
    "Pilih tanggal lahir:",
    value=date(2005, 1, 1),
    min_value=date(1900, 1, 1),
    max_value=today,
    format="DD/MM/YYYY"
)

# Daftar zodiak
def get_zodiac(day, month):
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries ♈"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus ♉"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini ♊"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer ♋"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo ♌"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo ♍"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra ♎"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio ♏"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius ♐"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn ♑"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius ♒"
    else:
        return "Pisces ♓"

# Tombol hitung
if st.button("🔍 HITUNG USIA", use_container_width=True):

    selisih = relativedelta(today, tanggal_lahir)

    total_hari = (today - tanggal_lahir).days

    hari_lahir = tanggal_lahir.strftime("%A")

    nama_hari = {
        "Monday": "Senin",
        "Tuesday": "Selasa",
        "Wednesday": "Rabu",
        "Thursday": "Kamis",
        "Friday": "Jumat",
        "Saturday": "Sabtu",
        "Sunday": "Minggu"
    }

    zodiak = get_zodiac(
        tanggal_lahir.day,
        tanggal_lahir.month
    )

    st.success("Berhasil menghitung usia!")

    st.subheader("📊 Hasil Perhitungan")

    col1, col2, col3 = st.columns(3)

    col1.metric("Tahun", selisih.years)
    col2.metric("Bulan", selisih.months)
    col3.metric("Hari", selisih.days)

    st.info(
        f"🎂 **Usia lengkap:** {selisih.years} tahun, "
        f"{selisih.months} bulan, {selisih.days} hari"
    )

    st.metric("Total usia dalam hari", f"{total_hari:,} hari")

    st.write(f"📅 **Hari kelahiran:** {nama_hari[hari_lahir]}")
    st.write(f"♈ **Zodiak:** {zodiak}")
    st.write(
        f"🎉 **Tanggal lahir:** "
        f"{tanggal_lahir.strftime('%d-%m-%Y')}"
    )

st.divider()

st.caption("Dibuat menggunakan Python dan Streamlit | PTI 12")
