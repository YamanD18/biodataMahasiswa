import streamlit as st
import datetime

st.title("Profil Biodata Mahasiswa")
st.write("Silakan lengkapi biodata berikut")

# Form input
with st.form("form_biodata"):
    yaman_nama = st.text_input("Nama Lengkap")
    yaman_nim = st.text_input("NIM")
    yaman_jenis_kelamin = st.radio("Jenis Kelamin", ["Laki-laki", "Perempuan"])
    yaman_tempat_lahir = st.text_input("Tempat Lahir")
    
    # Atur range tahun lahir agar bisa pilih 2006
    yaman_tanggal_lahir = st.date_input(
        "Tanggal Lahir",
        value=datetime.date(2000, 1, 1),
        min_value=datetime.date(1950, 1, 1),
        max_value=datetime.date.today()
    )
    
    yaman_alamat = st.text_area("Alamat")
    yaman_program_studi = st.selectbox(
        "Program Studi",
        ["Teknik Komputer", "Sistem Informasi", "Teknik Informatika"]
    )
    yaman_semester = st.number_input("Semester", min_value=1, max_value=14, step=1)
    yaman_email = st.text_input("Email")
    yaman_no_hp = st.text_input("No HP")
    yaman_hobi = st.multiselect(
        "Hobi",
        ["Membaca", "Olahraga", "Gaming", "Musik", "Traveling"]
    )
    yaman_foto = st.file_uploader("Upload Foto", type=["jpg", "png"])

    yaman_submit = st.form_submit_button("Tampilkan Biodata")

# Output biodata
if yaman_submit:
    st.subheader("Data Mahasiswa")
    st.write(f"**Nama Lengkap:** {yaman_nama}")
    st.write(f"**NIM:** {yaman_nim}")
    st.write(f"**Jenis Kelamin:** {yaman_jenis_kelamin}")
    st.write(f"**Tempat Lahir:** {yaman_tempat_lahir}")
    st.write(f"**Tanggal Lahir:** {yaman_tanggal_lahir}")
    st.write(f"**Alamat:** {yaman_alamat}")
    st.write(f"**Program Studi:** {yaman_program_studi}")
    st.write(f"**Semester:** {yaman_semester}")
    st.write(f"**Email:** {yaman_email}")
    st.write(f"**No HP:** {yaman_no_hp}")
    st.write(f"**Hobi:** {', '.join(yaman_hobi)}")
    
    if yaman_foto is not None:
        st.image(yaman_foto, caption="Foto Mahasiswa", use_column_width=True)