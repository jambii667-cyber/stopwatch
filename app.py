import streamlit as st
import time

st.set_page_config(page_title="Stopwatch", page_icon="⏱️")

st.title("⏱️ Aplikasi Stopwatch Sederhana")

# Inisialisasi session state
if "running" not in st.session_state:
    st.session_state.running = False

if "seconds" not in st.session_state:
    st.session_state.seconds = 0

# Tombol
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("▶️ Start"):
        st.session_state.running = True

with col2:
    if st.button("⏹️ Stop"):
        st.session_state.running = False

with col3:
    if st.button("🔄 Reset"):
        st.session_state.running = False
        st.session_state.seconds = 0

# Tempat menampilkan waktu
timer = st.empty()

# Stopwatch berjalan
while st.session_state.running:
    timer.markdown(
        f"<h1 style='text-align:center'>{st.session_state.seconds} Detik</h1>",
        unsafe_allow_html=True
    )
    time.sleep(1)
    st.session_state.seconds += 1

# Saat tidak berjalan
timer.markdown(
    f"<h1 style='text-align:center'>{st.session_state.seconds} Detik</h1>",
    unsafe_allow_html=True
)