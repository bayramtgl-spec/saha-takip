# Buluta kurulum — her yerden erişim (telefon dahil)

Amaç: Uygulamayı internette bir adrese (https) kurmak; böylece bilgisayar
kapalıyken bile, internet olan her telefondan erişebilirsin. Veri tek
sunucuda toplanır, 10 kullanıcının verisi senkron kalır.

Burada **Railway** anlatılıyor (kolay, Dockerfile'ı otomatik tanır, https verir,
kalıcı disk için "Volume" eklenir). Sonunda alternatifler de var.

## Bölüm 1 — Kodu GitHub'a koy (bir defalık)

1. github.com'da ücretsiz hesap aç (varsa atla).
2. Sağ üstten **New repository** → ad: `saha-takip` → **Private** seç → Create.
3. Açılan sayfada **"uploading an existing file"** bağlantısına tıkla.
4. Bu klasördeki şu dosyaları sürükle-bırak ile yükle:
   - `index.html`, `server.py`, `Dockerfile`, `manifest.json`
   - `icon-192.png`, `icon-512.png`, `icon-180.png`
   - (docker-compose.yml ve README'yi de ekleyebilirsin, zararı yok)
5. **Commit changes** de.

## Bölüm 2 — Railway'de yayına al

1. railway.app → **Login with GitHub** ile giriş yap.
2. **New Project** → **Deploy from GitHub repo** → `saha-takip` reposunu seç.
3. Railway `Dockerfile`'ı görür ve otomatik kurar (1-2 dk).
4. **Kalıcı veri için Volume ekle (ÇOK ÖNEMLİ):**
   - Servise tıkla → **Variables / Settings** yanındaki **Volumes** (veya
     "+ Volume") → **Mount path** olarak `/data` yaz → ekle.
   - Bu olmazsa her güncellemede müşteri verisi silinir.
5. **Adres oluştur:** Servis → **Settings → Networking → Generate Domain**.
   - Sana `https://saha-takip-xxxx.up.railway.app` gibi bir adres verir.
6. Bu adresi tarayıcıda aç — uygulama açılmalı. (İlk açılışta 10 profil, PIN 1234.)

> Not: Railway PORT'u kendi atar; `server.py` bunu otomatik kullanır, ayar gerekmez.

## Bölüm 3 — Telefona "yükle" (ana ekrana ekle)

Railway adresini telefon tarayıcısında aç, sonra:

**iPhone (Safari):**
1. Alttaki **Paylaş** simgesine (kare + yukarı ok) dokun.
2. **Ana Ekrana Ekle** → **Ekle**.
3. Ana ekranda "Saha Takip" simgesi çıkar; dokununca tam ekran açılır.

**Android (Chrome):**
1. Sağ üstte **⋮** menü.
2. **Ana ekrana ekle / Uygulamayı yükle** → onayla.
3. Simge ana ekrana eklenir.

Artık internet olan her yerde bu simgeden açabilirsin. https olduğu için
**GPS "Konumum"** butonu da burada çalışır.

## Maliyet

Railway'de küçük bir aylık ücret olur (genelde ~5 USD seviyesinde kullanım
bazlı). Başlangıç kredisiyle önce ücretsiz deneyebilirsin.

## Alternatifler

- **Render.com:** Benzer akış (GitHub → Web Service → Dockerfile). Kalıcı veri
  için ücretli "Disk" (mount path `/data`) eklemek gerekir.
- **Kendi sunucun (VPS — Hetzner/DigitalOcean, ~4-6 USD/ay):** En ucuz ve tam
  kontrol. Docker kurar, `docker compose up -d` dersin; bir alan adı + Caddy ile
  otomatik https alırsın. Biraz daha teknik; istersen ayrı anlatırım.

## Yedek

Tüm veri sunucudaki `/data/saha.db` (SQLite) dosyasında. Railway/Render
panelinden ya da VPS'te bu dosyayı indirip yedekleyebilirsin.
