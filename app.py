import streamlit as st
import random

import streamlit as st
import time

# Sayfa ayarlarını yapalım
st.set_page_config(page_title="YAC Tycoon", page_icon="💰", layout="centered")

# Oyun verilerini hafızada (session_state) tutalım ki sayfa yenilenince sıfırlanmasın
if "para" not in st.session_state:
    st.session_state.para = 0
if "tiklama_gucu" not in st.session_state:
    st.session_state.tiklama_gucu = 1
if "evler" not in st.session_state:
    st.session_state.evler = []
if "is_seviyesi" not in st.session_state:
    st.session_state.is_seviyesi = "İşsiz"

# Üst Başlık ve Durum Çubuğu
st.title("💰 YAC Tycoon: Hayat Okulu")
st.subheader("Sıfırdan Milyonerliğe Uzanan Hikayen!")
st.write("---")

# Oyuncunun anlık durumunu gösteren paneller
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Hesaptaki Para", value=f"{st.session_state.para} ₺")
with col2:
    st.metric(label="Mevcut İşin", value=st.session_state.is_seviyesi)
with col3:
    st.metric(label="Tık Başı Kazanç", value=f"{st.session_state.tiklama_gucu} ₺")

st.write("---")

# OYUN ALANI (Sekmelere bölelim ki düzenli olsun)
sekme_calis, sekme_emlak, sekme_gelistir = st.tabs(["💼 Çalış & Para Kazan", "🏠 Emlak Pazarı (Ev Yap)", "⚡ Kendini Geliştir"])

# 1. SEKME: ÇALIŞMA ALANI
with sekme_calis:
    st.write("### Para Kazanmak İçin Butona Çök!")
    
    # Büyük para kazanma butonu
    if st.button("🔴 TIKLA VE PARA KAZAN", use_container_width=True):
        st.session_state.para += st.session_state.tiklama_gucu
        st.rerun() # Sayfayı yenileyip parayı günceller

    st.write("")
    st.write("### Pasif Gelir (Mesaiye Kal)")
    if st.session_state.is_seviyesi == "İşsiz":
        st.info("Henüz bir işin yok. Geliştirme sekmesinden işe girerek pasif gelir kazanabilirsin!")
    else:
        if st.button("⏳ 3 Saniye Mesaiye Kal (Büyük Para)"):
            with st.spinner("Çalışıyorsun..."):
                time.sleep(3)
            if st.session_state.is_seviyesi == "Çırak":
                st.session_state.para += 50
            elif st.session_state.is_seviyesi == "Usta":
                st.session_state.para += 250
            elif st.session_state.is_seviyesi == "CEO":
                st.session_state.para += 1000
            st.success("Maaşını aldın!")
            st.rerun()

# 2. SEKME: EMLAK PAZARI (EV YAPMA)
with sekme_emlak:
    st.write("### Kazandığın Paralarla İmparatorluğunu Kur!")
    
    # Ev türleri, fiyatları ve emojileri
    emlaklar = {
        "Konteyner Ev": {"fiyat": 100, "emoji": "📦"},
        "Köy Evi": {"fiyat": 500, "emoji": "🏡"},
        "Modern Villa": {"fiyat": 2500, "emoji": "🏰"},
        "YAC Gökdeleni": {"fiyat": 10000, "emoji": "🏙️"}
    }
    
    for ev_adi, bilgi in emlaklar.items():
        col_ev, col_buton = st.columns([2, 1])
        with col_ev:
            st.write(f"{bilgi['emoji']} **{ev_adi}** - Fiyat: {bilgi['fiyat']} ₺")
        with col_buton:
            if st.button(f"İnşa Et", key=ev_adi):
                if st.session_state.para >= bilgi['fiyat']:
                    st.session_state.para -= bilgi['fiyat']
                    st.session_state.evler.append(f"{bilgi['emoji']} {ev_adi}")
                    st.success(f"{ev_adi} başarıyla yapıldı!")
                    st.rerun()
                else:
                    st.error("Yetersiz bakiye kanka!")

    # Yapılan Evleri Listeleme
    st.write("---")
    st.write("### 🏗️ Senin Mülklerin")
    if not st.session_state.evler:
        st.write("Henüz dikili bir ağacın bile yok... Hadi çalışıp ev yap!")
    else:
        st.write(", ".join(st.session_state.evler))

# 3. SEKME: KENDİNİ GELİŞTİR (UPGRADE)
with sekme_gelistir:
    st.write("### Tıklama Gücünü Artır")
    fiyat_upgrade = st.session_state.tiklama_gucu * 20
    if st.button(f"⚡ Fareyi Geliştir (+1 Tık Gücü) - {fiyat_upgrade} ₺"):
        if st.session_state.para >= fiyat_upgrade:
            st.session_state.para -= fiyat_upgrade
            st.session_state.tiklama_gucu += 1
            st.success("Tıklama gücün arttı!")
            st.rerun()
        else:
            st.error("Para yetersiz!")

    st.write("---")
    st.write("### Kariyer Basamaklarını Tırman")
    
    if st.session_state.is_seviyesi == "İşsiz":
        if st.button("💼 Çırak Olarak İşe Gir (Maliyeti: 50 ₺)"):
            if st.session_state.para >= 50:
                st.session_state.para -= 50
                st.session_state.is_seviyesi = "Çırak"
                st.rerun()
                
    elif st.session_state.is_seviyesi == "Çırak":
        if st.button("🛠️ Usta Seviyesine Yüksel (Maliyeti: 300 ₺)"):
            if st.session_state.para >= 300:
                st.session_state.para -= 300
                st.session_state.is_seviyesi = "Usta"
                st.rerun()
                
    elif st.session_state.is_seviyesi == "Usta":
        if st.button("👑 Şirket CEO'su Ol (Maliyeti: 1500 ₺)"):
            if st.session_state.para >= 1500:
                st.session_state.para -= 1500
                st.session_state.is_seviyesi = "CEO"
                st.rerun()
