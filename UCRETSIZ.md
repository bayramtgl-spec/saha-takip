# Ücretsiz yayınlama seçenekleri

Railway ücretli olabiliyor. İşte iki **gerçekten ücretsiz** yol:

---

## Seçenek A — Cloudflare Tunnel (kendi bilgisayarın, $0)

Zaten kurduğun Docker'ı kullanır. Bilgisayarın internete açık olduğu sürece,
dünyanın her yerinden erişebileceğin bir https adresi verir. Yönlendirme,
sabit IP, sertifika derdi yok — Cloudflare hepsini hallediyor ve ücretsiz.

### A1. Hızlı tünel (en kolay, hesap bile gerekmez)

1. Docker Desktop açıkken, klasörde terminal aç.
2. Çalıştır:
   ```
   docker compose -f docker-compose.cloudflare.yml up -d --build
   ```
3. Adresi gör:
   ```
   docker compose -f docker-compose.cloudflare.yml logs tunnel
   ```
   Loglarda `https://xxxx.trycloudflare.com` gibi bir adres çıkar.
4. Bu adresi telefonda aç → "Ana ekrana ekle".

> Dezavantaj: Bu adres her yeniden başlatmada DEĞİŞİR; geçici/test içindir.
> Kalıcı adres için A2'ye bak.

### A2. Kalıcı tünel (sabit adres — bir alan adı gerekir)

- Cloudflare'de ücretsiz hesap aç, bir alan adını (örn. egemak'ın alan adı)
  Cloudflare'e bağla.
- Zero Trust → Networks → Tunnels → Create a tunnel (Cloudflared) → token al.
- compose'daki `command` satırını şununla değiştir:
  `tunnel --no-autoupdate run --token <TOKEN>`
- Cloudflare panelinde Public Hostname olarak `saha.alanadi.com` → servis
  `http://saha-takip:8080` ver. Adres artık sabit ve https.

**Önemli:** Her iki yöntemde de bilgisayarın açık ve internete bağlı olmalı.
Ofiste sürekli açık bir bilgisayar varsa bu yeterli.

---

## Seçenek B — Oracle Cloud "Always Free" sunucu ($0, bilgisayardan bağımsız)

Bilgisayarın kapalı olsa bile 7/24 çalışan, süresiz ücretsiz gerçek bir
sunucu. Verisi kalıcıdır, her yerden erişilir. Biraz daha kurulum ister.

Genel akış:
1. cloud.oracle.com/free → hesap aç (kimlik doğrulama için kredi kartı ister,
   ama yükseltmedikçe ücret ALMAZ).
2. "Always Free" etiketli bir VM oluştur (en kolayı AMD micro; ARM Ampere daha
   güçlü ama bazen "out of capacity" verir, başka bölge dene / tekrar dene).
3. SSH ile bağlan, Docker kur.
4. Bu klasörü sunucuya kopyala, `docker compose up -d --build` çalıştır.
5. Güvenlik listesinden 80/443 portunu aç; https için Caddy ekle (alan adı ile).

Detaylı adım adım isteğe bağlı — istersen ayrıca hazırlarım.

---

## Hangisini seçmeli?

- Ofiste sürekli açık bir bilgisayar varsa → **A (Cloudflare Tunnel)**, en hızlı.
- Bilgisayardan tamamen bağımsız, 7/24 erişim istiyorsan → **B (Oracle)**.
