# Strategum 6.5 — sorun defteri

Dal: `iyilestirme-6.5` (yerel; push yok, yayın yok, sürüm imzası kullanılmadı).
Test profili: `tests/sentetik_ilerleme.json` (sentetik), `tests/izole.sh` ile ayrı `veri/` klasörü.
Kanıtlar: `docs/kanit/` (ekran görüntüleri), test çıktıları bu dosyada.

Durum etiketleri: **referans gözlemi** (yalnızca ekran görüntüsü/rehber) · **yeniden üretildi** · **doğrulanmış mevcut davranış** · **iyileştirme** · **engellendi** · **düzeltildi**.

| ID | Öncelik | Konu | Durum |
|---|---|---|---|
| P0-01 | P0 | Başka bir site yerel sunucuya ilerleme yazabiliyor / sunucuyu kapatabiliyor | düzeltildi |
| P0-02 | P0 | Günlük yedek günün ilk *yeni* yazımından alınıyor (bozuk yazım yedeği de bozuyor) | düzeltildi |
| P0-03 | P0 | İki pencere: son yazan kazanıyor, öbür pencerenin değişiklikleri sessizce kayboluyor | düzeltildi |
| P0-04 | P0 | Kayıt hatası 2,6 sn'lik geçici bildirimle kayboluyor; yeniden deneme yok | düzeltildi |
| P0-05 | P0 | `veri/` klasörü (ilerleme, yedekler, günlük) HTTP ile servis ediliyor; Host denetimi yok (DNS rebinding) | düzeltildi |

---

## P0-01 · Başka siteden yazma / kapatma
- **Kanıt:** izole kopyada `curl -X POST /api/ilerleme -H "Origin: https://kotu-site.example" -H "Content-Type: text/plain" --data '{"xp":0}'` → `{"tamam": true}`; `veri/ilerleme.json` içeriği `{"xp":0}` oldu. text/plain + POST tarayıcıda ön denetimsiz "basit istek" olduğundan, tarayıcıda açık herhangi bir site bunu yapabilir.
- **Etki:** Tüm ilerleme (XP, kartlar, hatalar, alıntılar) tek istekle silinebilir; `/api/kapat` ile uygulama kapatılabilir.
- **Beklenen:** Yalnızca uygulamanın kendi sayfası yazabilmeli.
- **Değişiklik:** `main.py` — POST için `X-Strategum: 1` özel başlığı zorunlu (CORS ön denetimini tetikler; sunucu OPTIONS'a 403 döner, ACAO göndermez), Origin varsa yalnız `http://127.0.0.1:<port>` / `http://localhost:<port>`, `Content-Type: application/json` zorunlu, gövde `surum` alanı olan bir nesne olmalı. `web/app.js`, `web/sayfalar.js` — kayıt ve kapatma isteklerine başlık eklendi. Başlatıcı (eski sürümü kapatırken) başlığı gönderir.
- **Regresyon testi:** `tests/test_sunucu.py` → `test_baska_siteden_yazma_reddedilir`, `test_baska_siteden_kapatma_reddedilir`, `test_on_denetim_izni_yok`, `test_gecersiz_ilerleme_reddedilir`, `test_yerel_sayfa_yazabilir`.

## P0-02 · Günlük yedek
- **Kanıt:** Yukarıdaki saldırı denemesinden sonra `veri/yedek_20261220.json` da `{"xp":0}` içeriyordu: yedek, günün ilk yazımının *yeni* gövdesinden alınıyordu.
- **Değişiklik:** Yedek artık günün ilk yazımından **önceki** dosyadan, geçici dosya + `fsync` + atomik `os.replace` ile alınıyor; ana dosya yazımı da `fsync`'li.
- **Test:** `test_gunluk_yedek_onceki_hali_saklar`.

## P0-03 · İki pencere
- **Kanıt:** Kodda her kayıt tüm `P` nesnesini koşulsuz yazıyor; iki sekmede A +7 XP, B +3 XP → yalnızca B'nin hâli kalıyordu (eski kodla akıl yürütme; yeni kodla `p0_kayit.js` bunu sınıyor).
- **Değişiklik:** Sunucu dosyanın parmak izini (`X-Strategum-Rev`, SHA-256'nın ilk 16 hanesi) GET ve POST yanıtlarında döndürür; istemci yüklediği izi gönderir, eşleşmezse 409. Pencere kaydetmeyi durdurur ve kapanmayan bir uyarı gösterir: "Öbür penceredeki ilerlemeyi yükle" ya da (onaylı) "Bu penceredekini kaydet". Uçuştaki kayıtlar sıraya alınır.
- **Test:** `test_rev_ve_cakisma` (sunucu), `tests/e2e/p0_kayit.js` (tarayıcı: iki sekme, çakışma, zorla yazma, yeniden yükleme). Kanıt: `docs/kanit/p0_cakisma.png`.
- **Not:** Otomatik birleştirme yapılmadı (brif: uyumsuz geçmişleri sessizce birleştirme). Android'de tek WebView olduğundan etkilenmez; Android yaması güncellendi.

## P0-04 · Kayıt hatası görünürlüğü
- **Değişiklik:** Kayıt başarısızsa kalıcı uyarı + "Yeniden dene"; değişiklikler pencerede kalır. Başarılı kayıtta uyarı kalkar.
- **Test:** `tests/e2e/p0_kayit.js` (ağ kesme → uyarı → yeniden dene → kaydedildi).

## P0-05 · veri/ servisi ve Host denetimi
- **Değişiklik:** Statik izin listesinden `veri` çıkarıldı. Tüm GET/POST'larda Host yalnızca `127.0.0.1:<port>` veya `localhost:<port>`.
- **Test:** `test_veri_klasoru_servis_edilmez`, `test_dns_rebinding_host_reddedilir`.
