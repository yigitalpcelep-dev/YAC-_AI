import streamlit as st
import random

# Sayfa ayarları ve Başlık
st.set_page_config(page_title="YAC AI", page_icon="🤖")
st.title("🤖 YAC AI'a Hoş Geldin!")
st.write("Lütfen yapmak istediğin işlemi seç kanka:")

# Seçenekler menüsü
secenekler = {
    "Seçim Yapın...": None,
    "1 - Hotwheels Paket Açılımı 🏎️": 1,
    "2 - Futbolcu Kutu Açılımı ⚽": 2,
    "3 - Resim Çizecek 🎨": 3,
    "4 - Espri Yapacak 😂": 4,
    "5 - Kahvaltı Tavsiyesi 🍳": 5,
    "6 - Öğle Yemeği Tavsiyesi 🍔": 6,
    "7 - Akşam Yemeği Tavsiyesi 🥩": 7,
    "8 - İzlenecek Filmler 🎬": 8,
    "9 - En Değerli 10 Futbolcu 💎": 9,
    "0 - Yeni Konuşma 🔄": 0
}

secim = st.selectbox("Bir numara seç veya tıkla:", list(secenekler.keys()))

# Mantık ve Cevaplar Bölümü
if secenekler[secim] is not None:
    islem = secenekler[secim]
    
    if islem == 1:
        arabalar = ["Nissan Skyline GT-R", "Toyota Supra", "Porsche 911 GT3", "Audi RS6 Avant", "Ferrari F40"]
        st.success(f"📦 Paketi açtın ve içinden muhteşem bir **{random.choice(arabalar)}** çıktı!")
        
    elif islem == 2:
        oyuncular = ["Erling Haaland(imazlı)", "Kylian Mbappé(imzalı+forma parçası)", "Vinicius Jr.(1/10)", "Jude Bellingham(İmazlı)", "Lamine Yamal(2 imza+kullanılmış forma parçası)", "Arda Güler (İmzalı)", "Dembélé(İmzalı)"]
        st.success(f"🏃‍♂️ Paketi yırttın! Karşınızda: **{random.choice(oyuncular)}**!! 🔥")
        
        
    elif islem == 3:
        st.info("🎨 YAC AI senin için bir şaheser çiziyor...")
        st.code("""
         /\_/\  
        ( o.o ) 
         > ^ <  Umarım bu kediyi beğenirsin!
        """)
        
    elif islem == 4:
        espriler = [
            "Geçen gün bir taksi çevirdim, hala dönüyor... 🚕",
            "Yedi bitirdi beni... Kim? İngilizce'deki 7 (Seven) 😂",
            "En çok kurbağa nerede yaşar? Kurbağaçistan'da değil, gölde! 🐸"
        ]
        st.warning(random.choice(espriler))
        
    elif islem == 5:
        st.write("🍳 **Kahvaltı Menün:** Pankek, çilek reçeli, taze sıkılmış portakal suyu ve kaşarlı omlet!")
        
    elif islem == 6:
        st.write("🍔 **Öğle Yemeği Menün:** Soslu tavuk dürüm, çıtır patates kızartması ve buz gibi bir ayran!")
        
    elif islem == 7:
        st.write("🥩 **Akşam Yemeği Menün:** Fırında soslu köfte patates, yanına tereyağlı pirinç pilavı ve cacık!")
        
    elif islem == 8:
        filmler = ["Inception", "Interstellar", "The Dark Knight", "Spider-Man: Into the Spider-Verse", "Whiplash"]
        st.write(f"🎬 Bu akşamki film önerim: **{random.choice(filmler)}**")
        
    elif islem == 9:
        st.write("### 💎 En Değerli 10 Futbolcu")
        futbolcular = ["1. Lamine Yamal", "1. Erling Haaland", "2. Kylian Mbappé", "3. Pedri", "3. Olise", "4. J. Neves", "4. Vitinho", "4. Khvaratskhelia", "4. Vini JR.", "5. Bellingham"]
        for f in futbolcular:
            st.write(f)
            
    elif islem == 0:
        st.rerun()