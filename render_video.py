import os
import requests
import random

# 1. İnternetten Rastgele Estetik Arka Plan Resmi Bul ve İndir
print("Estetik arka plan resmi aranıyor...")
img_response = requests.get("https://images.unsplash.com/photo-1518173946687-a4c8a3b1f98e?w=1920&h=1080&fit=crop") # Örnek doğa/yağmur görseli
with open("background.jpg", "wb") as f:
    f.write(img_response.content)

# 2. Pixabay API'den Rastgele Telifsiz Uyku/Lo-Fi Müziği Bul ve İndir
print("Telifsiz huzurlu müzik aranıyor...")
pixabay_url = "https://pixabay.com/api/videos/search/?key=FAKTE_KEY_YA_DA_DIREKT_LINK" 
# (Burayı Make.com'dan gelecek dinamik müzik linki ile besleyeceğiz)

# Şimdilik test amaçlı ücretsiz bir ses dosyası indiriyoruz
audio_url = os.environ.get("AUDIO_URL", "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
audio_response = requests.get(audio_url)
with open("audio.mp3", "wb") as f:
    f.write(audio_response.content)

# 3. FFmpeg ile Resim ve Sesi Sıfır Maliyetle Birleştir (Render)
print("Video fabrikası çalışıyor... MP4 üretiliyor...")
os.system("ffmpeg -loop 1 -i background.jpg -i audio.mp3 -c:v libx264 -tune stillimage -c:a aac -b:a 192k -pix_fmt yuv420p -shortest output.mp4")
print("Video başarıyla üretildi: output.mp4")
