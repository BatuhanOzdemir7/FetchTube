import yt_dlp
import os
from datetime import datetime

# Uygulama Durumu (State)
kuyruk = []
secili_format = 'mp3'
varsayilan_indirilenler = os.path.join(os.path.expanduser('~'), 'Downloads')
kayit_klasoru = varsayilan_indirilenler

def ekrani_temizle():
    os.system('cls' if os.name == 'nt' else 'clear')

def baslik_getir(sorgu):
    ydl_opts = {
        'quiet': True, 
        'no_warnings': True,
        'extract_flat': False
    }
    arama_sorgusu = sorgu if sorgu.startswith("http") else f"ytsearch1:{sorgu}"
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            bilgi = ydl.extract_info(arama_sorgusu, download=False)
            if 'entries' in bilgi:
                bilgi = bilgi['entries'][0]
            return bilgi.get('title', 'Bilinmeyen Başlık'), bilgi.get('webpage_url', arama_sorgusu)
        except Exception as e:
            return None, str(e)

def klasor_ayarlari():
    global kayit_klasoru
    while True:
        ekrani_temizle()
        print("=== KLASÖR AYARLARI ===")
        print(f"Mevcut Kayıt Yolu: {kayit_klasoru}\n")
        print("[1] Yeni Klasör Yolu Belirle")
        print("[2] Varsayılan İndirilenler Klasörüne Sıfırla")
        print("[0] Ana Menüye Dön\n")
        
        secim = input("Seçiminiz: ")
        if secim == '1':
            yeni_yol = input("\nLütfen yeni klasörün tam yolunu girin (Örn: D:\\Muzikler): ")
            if os.path.exists(yeni_yol) or not yeni_yol.strip() == "":
                kayit_klasoru = yeni_yol
                print("Kayıt yolu güncellendi!")
                input("Devam etmek için Enter'a basın...")
            else:
                print("Geçersiz yol!")
                input("Devam etmek için Enter'a basın...")
        elif secim == '2':
            kayit_klasoru = varsayilan_indirilenler
            print("Kayıt yolu varsayılana sıfırlandı!")
            input("Devam etmek için Enter'a basın...")
        elif secim == '0':
            break

def format_secimi():
    global secili_format
    while True:
        ekrani_temizle()
        print("=== FORMAT SEÇİMİ ===")
        print(f"Şu anki format: {secili_format.upper()}\n")
        print("1. MP3 (Yalnızca Ses - 192kbps)")
        print("2. MP4 (Video ve Ses - En İyi Kalite)\n")
        
        secim = input("Seçiminiz (1 veya 2): ")
        if secim == '1':
            secili_format = 'mp3'
            break
        elif secim == '2':
            secili_format = 'mp4'
            break

def ogeleri_ekle():
    gecici_girdiler = []
    
    while True:
        ekrani_temizle()
        print("=== TOPLU LİSTE EKLEME ===")
        print("Eklenenler (Arama bekliyor):")
        if gecici_girdiler:
            for i, g in enumerate(gecici_girdiler):
                print(f"- {g}")
        else:
            print("(Henüz bir şey eklenmedi)")
            
        print("\nİndirmek istediğin linki veya ismi yaz.")
        print("(Listeyi bitirip aramayı başlatmak için HİÇBİR ŞEY YAZMADAN Enter'a bas)\n")
        
        girdi = input("Ekle: ")
        if not girdi.strip():
            break
        gecici_girdiler.append(girdi.strip())
        
    if gecici_girdiler:
        ekrani_temizle()
        print("Lütfen bekle, listedeki öğeler YouTube'da aranıyor...\n")
        
        bulunanlar = []
        for oge in gecici_girdiler:
            print(f"Aranıyor: {oge} ... ", end="", flush=True)
            baslik, url = baslik_getir(oge)
            if baslik:
                bulunanlar.append({'baslik': baslik, 'url': url})
                print("BULUNDU!")
            else:
                print("HATA/BULUNAMADI!")
                
        print("\n" + "="*40)
        print("BULUNAN VİDEOLAR:")
        for i, b in enumerate(bulunanlar):
            print(f"[{i+1}] {b['baslik']}")
        print("="*40)
        
        if bulunanlar:
            onay = input("\nBu liste indirme kuyruğuna eklensin mi? (E = Evet / H = Hayır): ").lower()
            if onay == 'e':
                kuyruk.extend(bulunanlar)
                print("\nTüm öğeler ana kuyruğa başarıyla eklendi!")
            else:
                print("\nİşlem iptal edildi.")
        else:
            print("\nEklenecek geçerli bir sonuç bulunamadı.")
            
        input("\nDevam etmek için Enter'a basın...")

def kuyrugu_duzenle():
    while True:
        ekrani_temizle()
        print("=== KUYRUK DÜZENLEYİCİ ===")
        if not kuyruk:
            print("Kuyruk şu an boş.")
            input("\nAna menüye dönmek için Enter'a basın...")
            break
            
        for i, oge in enumerate(kuyruk):
            print(f"[{i + 1}] {oge['baslik']}")
            
        print("\n[0] Ana Menüye Dön")
        secim = input("\nListeden çıkarmak istediğiniz öğenin numarasını girin (Sadece silme yapılabilir): ")
        
        if secim == '0':
            break
            
        if secim.isdigit() and 1 <= int(secim) <= len(kuyruk):
            indeks = int(secim) - 1
            silinen = kuyruk.pop(indeks)
            print(f"\n'{silinen['baslik']}' listeden silindi.")
            input("Devam etmek için Enter'a basın...")
        else:
            print("Geçersiz numara!")
            input("Devam etmek için Enter'a basın...")

def indirmeyi_baslat():
    if not kuyruk:
        print("İndirilecek hiçbir şey yok! Lütfen önce listeye bir şeyler ekleyin.")
        input("Devam etmek için Enter'a basın...")
        return

    ekrani_temizle()
    
    zaman_etiketi = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    tam_hedef_klasor = os.path.join(kayit_klasoru, f"İndirilenler_{zaman_etiketi}")
    os.makedirs(tam_hedef_klasor, exist_ok=True)
    
    print(f"İndirme işlemi {secili_format.upper()} formatında başlatılıyor...")
    print(f"Dosyalar buraya kaydedilecek: {tam_hedef_klasor}\n")

    if secili_format == 'mp3':
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(tam_hedef_klasor, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': True
        }
    else:
        # İŞTE KESİN ÇÖZÜM BURADA: Doğrudan ext=mp4 zorlaması yapıyoruz. WebM'i tamamen reddediyoruz.
        ydl_opts = {
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
            'outtmpl': os.path.join(tam_hedef_klasor, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': False
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for oge in kuyruk:
            try:
                print(f"\nİndiriliyor: {oge['baslik']}")
                ydl.download([oge['url']])
            except Exception as e:
                print(f"Hata oluştu ({oge['baslik']}): {e}")

    print("\n" + "="*40)
    print("TÜM İNDİRMELER TAMAMLANDI!")
    print(f"Dosyalarınızı klasörde bulabilirsiniz: {tam_hedef_klasor}")
    print("="*40)
    
    kuyruk.clear()
    input("\nAna menüye dönmek için Enter'a basın...")

# Ana Program Döngüsü
while True:
    ekrani_temizle()
    print("="*40)
    print("   YOUTUBE İNDİRİCİ v5.0 (KESİN MP4)")
    print("="*40)
    print(f"Seçili Format: [{secili_format.upper()}]")
    print(f"Kuyruktaki Öğe Sayısı: {len(kuyruk)}")
    print(f"Hedef: {kayit_klasoru}\n")
    
    print("[1] Link veya Şarkı İsmi Ara / Ekle")
    print("[2] Kuyruğu Görüntüle / Çıkar")
    print("[3] İndirme Formatını Seç (MP3/MP4)")
    print("[4] Kayıt Klasörünü Değiştir")
    print("[5] İNDİRMEYİ BAŞLAT")
    print("[0] Çıkış\n")
    
    ana_secim = input("Lütfen bir işlem seçin (0-5): ")
    
    if ana_secim == '1':
        ogeleri_ekle()
    elif ana_secim == '2':
        kuyrugu_duzenle()
    elif ana_secim == '3':
        format_secimi()
    elif ana_secim == '4':
        klasor_ayarlari()
    elif ana_secim == '5':
        indirmeyi_baslat()
    elif ana_secim == '0':
        ekrani_temizle()
        print("Programdan çıkılıyor. İyi günler!")
        break