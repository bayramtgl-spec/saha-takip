# Saha Takip — Docker sürümü

Bu paket, Saha Takip uygulamasını Docker Desktop üzerinde kendi sunucun olarak
çalıştırır. Veriler container içindeki bir SQLite veritabanında (kalıcı volume)
tutulur; aynı ağdaki tüm telefon ve bilgisayarlar aynı veriye bağlanır.

## Kurulum (Docker Desktop açıkken)

1. Bu klasörü bilgisayarına çıkar.
2. Klasörde bir terminal aç.
3. Şu komutu çalıştır:

   ```
   docker compose up -d --build
   ```

4. Bilgisayardan tarayıcıda aç: http://localhost:8090

Bittiğinde durdurmak için: `docker compose down`
(Veriler silinmez; volume'da kalır. Tekrar `up` deyince geri gelir.)

## Telefondan kullanmak (aynı WiFi)

1. Bilgisayarının yerel IP adresini öğren:
   - **Windows:** terminalde `ipconfig` → "IPv4 Address" (örn. 192.168.1.20)
   - **Mac:** `ipconfig getifaddr en0`
2. Telefonun aynı WiFi'ye bağlı olsun.
3. Telefon tarayıcısında aç: `http://192.168.1.20:8090` (kendi IP'ni yaz)
4. Tarayıcı menüsünden **"Ana ekrana ekle"** dersen uygulama gibi simge oluşur.

> Bilgisayar açık ve container çalışır durumda olduğu sürece telefon bağlanır.
> Sahada bilgisayardan bağımsız çalışması gerekiyorsa, bunu bir sunucuya
> (VPS/NAS) kurmak gerekir — istersen onu da ayrıca anlatırım.

## Notlar

- **Giriş:** 10 hazır profil, varsayılan PIN **1234**. İlk girişte ad/PIN değiştir.
- **Fotoğraf:** kamera/galeri yüklemesi http üzerinden de çalışır.
- **GPS "Konumum" butonu:** çoğu telefon tarayıcısı konumu yalnızca güvenli
  bağlantıda (https) veya localhost'ta verir. Yerel IP + http ile çalışmayabilir;
  o durumda adresi elle yazarsın, "Yol tarifi" yine açılır.
- **Yedek:** tüm veri `saha-data` adlı Docker volume'unda `saha.db` dosyasında.

## Dosyalar

- `index.html` — uygulama
- `server.py` — küçük sunucu + anahtar/değer API (sadece Python stdlib)
- `Dockerfile`, `docker-compose.yml` — paketleme
