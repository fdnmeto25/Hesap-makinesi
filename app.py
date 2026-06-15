# Hesap-makinesi
#Basit hesap makinesi 
import streamlit as st

st.title("Metehan'ın Hesap Makinesi")

# Sayı girişleri
sayi1 = st.number_input("Birinci sayıyı gir:", value=0.0)
sayi2 = st.number_input("İkinci sayıyı gir:", value=0.0)

# İşlem seçimi
islem = st.selectbox("İşlem seç:", ["Topla", "Çıkar", "Çarp", "Böl"])

# Hesaplama mantığı
if st.button("Hesapla"):
    if islem == "Topla":
        sonuc = sayi1 + sayi2
    elif islem == "Çıkar":
        sonuc = sayi1 - sayi2
    elif islem == "Çarp":
        sonuc = sayi1 * sayi2
    elif islem == "Böl":
        if sayi2 != 0:
            sonuc = sayi1 / sayi2
        else:
            sonuc = "Hata! Sıfıra bölünemez."
    
    st.success(f"Sonuç: {sonuc}")
  
