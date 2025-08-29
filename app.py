import streamlit as st

st.title("Aplikasi Multi-Fitur dengan Streamlit")
st.sidebar.title("Navigasi")
menu = st.sidebar.radio("Pilih Fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# ---------------- Fitur Kalkulator ----------------
if menu == "Kalkulator":
    st.header("🧮 Kalkulator Sederhana")
    a = st.number_input("Masukkan angka pertama:", value=0.0, format="%.2f")
    b = st.number_input("Masukkan angka kedua:", value=0.0, format="%.2f")
    operator = st.selectbox("Pilih operator:", ["+", "-", "*", "/"])
    
    if st.button("Hitung"):
        if operator == "+":
            result = a + b
        elif operator == "-":
            result = a - b
        elif operator == "*":
            result = a * b
        elif operator == "/":
            if b != 0:
                result = a / b
            else:
                result = "Error: Pembagian dengan nol!"
        st.success(f"Hasil: {result}")

# ---------------- Fitur Konversi Suhu ----------------
elif menu == "Konversi Suhu":
    st.header("🌡 Konversi Suhu")
    suhu = st.number_input("Masukkan nilai suhu:", value=0.0, format="%.2f")
    asal = st.selectbox("Satuan asal:", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Konversi ke:", ["Celcius", "Reamur", "Fahrenheit"])
    
    def konversi_suhu(suhu, asal, tujuan):
        # Konversi ke Celcius dulu
        if asal == "Celcius":
            c = suhu
        elif asal == "Reamur":
            c = suhu * 5/4
        elif asal == "Fahrenheit":
            c = (suhu - 32) * 5/9
        
        # Dari Celcius ke tujuan
        if tujuan == "Celcius":
            return c
        elif tujuan == "Reamur":
            return c * 4/5
        elif tujuan == "Fahrenheit":
            return (c * 9/5) + 32
    
    if st.button("Konversi"):
        hasil = konversi_suhu(suhu, asal, tujuan)
        st.success(f"Hasil konversi: {hasil:.2f} {tujuan}")

# ---------------- Fitur Deret Fibonacci ----------------
elif menu == "Deret Fibonacci":
    st.header("🔢 Deret Fibonacci")
    n = st.number_input("Masukkan jumlah n:", min_value=1, step=1)
    
    def fibonacci(n):
        seq = [0, 1]
        for i in range(2, n):
            seq.append(seq[i-1] + seq[i-2])
        return seq[:n]
    
    if st.button("Generate"):
        hasil = fibonacci(int(n))
        st.success(f"Deret Fibonacci ({n} bilangan): {hasil}")