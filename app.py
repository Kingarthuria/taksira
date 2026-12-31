"""Aplikasi taksiran harga mobil bekas Inggris.

Cara menjalankan, dari folder ini:
    python -m streamlit run app.py --server.address 127.0.0.1
"""
import streamlit as st

from tampilan import FOLDER, NAMA_APP, gambar

MENU = {"taksir": st.Page("halaman/taksir.py", title="Taksir harga", icon=":material/sell:", default=True),
        "tentang": st.Page("halaman/tentang.py", title=f"Tentang {NAMA_APP}", icon=":material/description:"),
        "pembuat": st.Page("halaman/pembuat.py", title="Tentang pembuat", icon=":material/group:")}
halaman = st.navigation(list(MENU.values()), position="hidden")

# Judul tab mengikuti halaman, misalnya "Tentang pembuat, Taksira"
judul_tab = halaman.title if NAMA_APP in halaman.title else f"{halaman.title}, {NAMA_APP}"
st.set_page_config(page_title=judul_tab, page_icon=str(FOLDER / "logo_simbol.svg"), layout="wide",
                   initial_sidebar_state="collapsed")
st.html(FOLDER / "style.css")          # berlaku untuk semua halaman

# Pembuka: logo di layar hitam, sekali tiap website dibuka. Isinya harus selalu sama dan tetap di urutan ini:
# begitu Streamlit membuatnya ulang, animasinya ikut terputar lagi
st.html('<div class="pembuka" aria-hidden="true"><div>' + "".join(
    f'<img class="logo-{lapis}" src="{gambar(f"gambar/pembuka/{lapis}.svg")}" alt="">' for lapis in ("mobil", "tulisan", "garis")) + "</div></div>")

# Menu buatan sendiri: di atas pada layar lebar, melayang di bawah pada HP (diatur di style.css)
with st.container(key="bilah", horizontal=True, vertical_alignment="center"):
    st.html(f'<div class="merek"><img src="{gambar("logo.svg")}" alt="{NAMA_APP}"></div>')
    with st.container(key="menu", horizontal=True):
        for nama, tujuan in MENU.items():
            with st.container(key=f"menu_{nama}" + ("_kini" if tujuan.url_path == halaman.url_path else "")):
                st.page_link(tujuan)

halaman.run()
