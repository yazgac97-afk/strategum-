# Strategum 6.5 — sorun defteri ve teslim raporu

- **Dal:** `iyilestirme-6.5`, yerel. Push yok, yayın yok, sürüm imzası kullanılmadı, API kredisi harcanmadı.
- **Temel:** 6.4 / 2.4 (`aec80ea`).
- **Test profili:** `tests/sentetik_ilerleme.json` (sentetik). `tests/izole.sh` ile ayrı bir `veri/` klasöründe açılıyor; gerçek ilerlemeye dokunulmadı.
- **Fotoğraf testi:** Sentetik çizim (`tests/fixtures/kollar_sentetik.jpg`) kullanıldı, kitap görseli değil.
- **Ortam:** Linux bulut kabı, 2 çekirdek, Chromium (Playwright).
  - Windows, gerçek Android ve gerçek Fold'da çalıştırılmadı. Telefon ve Fold sonuçları **tarayıcı benzetimi**dir.

Durum etiketleri:
- **yeniden üretildi:** hata kodda ya da çalışırken gösterildi
- **düzeltildi:** test ile doğrulandı
- **mevcut davranış doğrulandı**
- **kısmi**
- **ertelendi**
- **engellendi**
- **referans gözlemi:** yalnızca ekran görüntüsü ya da rehberden

## Hemen yapabileceklerin

1. `Strategum_Masaustu_6.5.zip` dosyasını mevcut Strategum klasörünün **üstüne** çıkar ve `baslat.vbs`'ye çift tıkla.
   - `veri/` klasörüne dokunulmaz; 6.4 sunucusu kendiliğinden kapanıp 6.5 açılır.
   - Açık kalan 6.4 penceresi 15 saniye içinde yenilenir. Bu arada yaptığın değişiklikler de kaydedilir (benzetimle doğrulandı).
2. Bugün ekranı:
   - Tek ana düğme var: "12 kartı çalış". Toplam bekleyen ile bu turdaki kart sayısı ayrı yazar.
   - Planın ilk satırı aynı turu açar.
3. Asistan artık sol kenar çubuğunda ("✦ Asistana sor").
   - Geniş pencerede soru sütunu en az 480 px kalacak şekilde sağa yerleşir.
   - Dar pencerede tam ekran açılır; kapatınca seçimin ve odağın yerinde kalır.

## Özet matris (S01–S12, J1–J5)

| ID | Durum | Kullanıcının göreceği değişiklik | Regresyon testi / kanıt |
|---|---|---|---|
| P0-01..05 | düzeltildi | Başka site ilerlemeyi silemez. İki pencere birbirini ezmez; çakışmada sorar. Yedek önceki hâlden alınır. Kayıt hatası kalıcı uyarı + Yeniden dene. | `tests/test_sunucu.py` (10), `e2e/p0_kayit.js` (11), `kanit/p0_cakisma.png` |
| P0-06 sınav | düzeltildi (+ mevcut davranış doğrulandı) | Sınavda "Sor", seçim balonu, fotoğraf ekleme ve kenar girişi kapalı; açık panel taslağı korur. Gönderim engeli zaten vardı. | `e2e/p0_sinav.js` (9), `kanit/p0_sinav_asistan.png` |
| S01 | düzeltildi | Tek önerilen eylem ve fiilli düğme. "100" halkası yerine "10/10 ders okundu · test geçildi" ve "derslerini yeniden oku". Öncelik kartı ile ikinci "Devam et" kaldırıldı; kavram ikincil bağlantı oldu. | `e2e/p1_bugun.js`, `kanit/s01_bugun_pc.png`, `s01_bugun_tel.png` |
| S02 | düzeltildi | "Bugün 188 kartın tekrarı var. Bu turda 12 tanesini çalışacaksın." 10 kart sonra: turda 2, genelde 178. Süre değişince yalnız kalan değişir; dil değişimi ve yenileme sırayı bozmaz. Hatalar "50 hatadan 3’ü". | `e2e/p1_bugun.js` (34 denetim, PC + 360×800) |
| S03 | düzeltildi | Asistan, soru ≥480 px ve panel ≥320 px sığarsa yan sütunda; kavramda ikincil sütun daralır. Sığmazsa tam ekran; arka plan `inert`, kapatınca odak ve taslak geri gelir. | `e2e/p1_asistan_yer.js` (77 denetim; 7 boyut, %125/%150 dahil; merkez + iki köşe isabet testi) |
| S04 | düzeltildi | Yüzen "Sor" ≥600 px'te kaldırıldı; asistan kenar çubuğunda kalıcı giriş. | aynı test: `#/arsiv`, `#/alintilar`, `#/istatistik`, `#/atlas` |
| S05 | düzeltildi | Doğru cevapta seçim bir kez ("Cevabın"), belirleyici neden ve kaynak var. Doğru cevapta "Yeniden dene" yok. İleri düğmesi hedefini söylüyor: "İkinci örneğe geç", "Tekrar adımına geç". Bitmemiş adımda alttaki "sonraki adım" düğmesi gizli. | `e2e/p1_kavram.js`, `kanit/s05_uygula_*` |
| S06 | düzeltildi | Telefonda beş adımın hepsi görünür (sarılı liste, ≥44 px, yatay kaydırma yok). "Ders ~15 dk · kalan ~9 dk". | `e2e/p1_kavram.js` |
| S07 | düzeltildi | Dokunmatikte "1–4 / A–D / boşluk / Enter" ipuçları gizli; fiziksel klavye kullanılınca görünür. Basılı tutulan tuş ikinci kez puanlamaz. | `e2e/p1_kavram.js` (dokunmatik denetim) |
| S08 | kısmi | Asistan açıkken tek yardımcı sütun ilkesi kavram sayfasında uygulandı. Fold simgeleri, öğrenme yolu / kavram ayrımı ve kısayol sayfası yapılmadı. | — |
| S09 | düzeltildi (model sözleşmesi + uygulama denetimi) | Fotoğraflı cevap şu sırayla gelir: Görülen → Bu kareden bilinemeyen → Kitapta geçen yorum (koşullu, kaynaklı) → Diğer açıklamalar → Kontrol sorusu. Sınır eksikse ya da yorum önce geldiyse cevabın altında uyarı çıkar. | `e2e/j5_foto.js` (20), `kanit/j5_foto_cevap.png` |
| S10 | düzeltildi | İlerleme ekranı: metrik tanımı, "13/17 cevap", <5 cevap "az veri". Sıralama Wilson üst sınırıyla (0/1 kalıcı zayıflık sayılmaz). Satır, arkasındaki soru kayıtlarına açılır. XP çubukları odaklanabilir; değer tablosu var. | `e2e/s10_ilerleme.js`, `kanit/s10_ilerleme.png` |
| S11 | ertelendi | Kapsam sayılarının katalogdan türetilmesi ve tarama / OCR / eksik durumları yapılmadı. | — |
| S12 | kısmi | Rozet 57 / 171 farkı: rozet = toplam vadeli kart (sentetik profilde 188). Bugün kartında "(toplam)" olarak etiketlendi. Aynı kayıtla Bugün = rozet = kart sayfası. Tam mutabakat testi yazılmadı. | — |
| J1 | düzeltildi (tarayıcı) | Tek dokunuşla tur. Kart aç, puanla, yenile: aynı kart açık yüzüyle gelir. Özet: takvime yazılan, turda kalan, genelde vadeli. | `e2e/p1_bugun.js` |
| J2 | kısmi | Arama: "temel cizgi" = "temel çizgi" = "TEMEL ÇİZGİ" (aynı sıra); vurgu özgün metinde. Geri: sorgu, seçili satır ve kaydırma korunuyor. Alıntı → orijinal → aynı paragraf döngüsü test edilmedi. | `e2e/j2_arama.js` (9) |
| J3 | düzeltildi (benzetim) | İlk 3 satır + ipucu sonra katla (884→412), tema değiştir, yenile, aç: seçimler ve ipucu korunur. Bitince tek alıştırma, bir kez "ipuçlu" yazılır. Yarım soruyla adım değiştirmek onay ister. | `e2e/p1_kavram.js`, `kanit/j3_siniflandir_fold.png` |
| J4 | ertelendi | Hata → ders → geri dönüş akışı yeniden tasarlanmadı. Sınavda ipucu ve asistan kapalı olduğu doğrulandı. | `e2e/p0_sinav.js` |
| J5 | düzeltildi (sahte taşıma) | Doğrulananlar: 4 fotoğraf / 5. red, kaldırma, bağlam kaldırma, çevrimdışı taslak, bağlantı gelince **kendiliğinden gönderim yok**, düzenleyip tek gönderim, iptal (geç cevap eklenmez), anahtarsız istek yok, sınavda kapalı. | `e2e/j5_foto.js` |

## Bulunan ve değiştirilmeyen kurallar (karar senin)

- **SM-2 "Zor":**
  - Olgun bir kartta (10 gün, ef 2.5) "Zor" sonraki aralığı **kısaltmıyor**; "İyi" ile aynı 25 gün, yalnız ef 2.36'ya düşüyor. Bu klasik SM-2 davranışı.
  - Mevcut kurallar `e2e/sm2.js` ile sabitlendi. Değiştirmek takvimini etkileyeceği için dokunmadım.
- **"Tekrar" kartı:** "Tekrar" verilen kart aynı gün yeniden puanlanabiliyor (aralık 0 olduğu için koruma devreye girmiyor). Brif "ikinci takvim puanı olmasın" diyor; ertelendi.
- **Asistan kurulum ekranındaki fiyat:** "web araması 1.000 aramada 10 $" yazıyor. Bu oturumda doğrulamadım; bilmiyorum, kontrol etmek gerekiyor.

## Ertelenenler (P2 ve büyük içerik işleri)

- **A–F puanlama düzeneği:**
  - "İlk denemede doğru 2/3", "yardımsız 1/2" ve gecikmeli bağımsız uygulama ayrımı.
  - Kavram kanıtında kısmen var (yardımsız / ipuçlu / farklı örnek). Genel test motorunda yok.
- **Beş yeni iki dilli kavram ünitesi ve "tedarikçi" alıştırması:** İçerik yazımı gerekiyor; yapılmadı.
- **Diğer ertelenenler:**
  - Hatalarım filtreleri ve "Üçünü şimdi tekrar et"
  - Hata nedeni → uyarlanmış sonraki etkinlik
  - PC ↔ telefon ilerleme aktarımı
  - Okuyucu paragraf çapası
  - Kısayol sayfası
  - Editoryal tarama
  - "Bu öğeyi bildir"
- **Android 2.5:** APK, kullanıcının açık isteğiyle (20 Ara) mevcut sürüm anahtarıyla imzalandı.
  - versionCode 12, versionName 2.5. jarsigner doğrulandı.
  - Sertifika SHA-256 C8:F8:D7:69:…:43:04:99:97, 2.4 ile aynı; yerinde güncellenir.
  - Paketteki www tarayıcıda 412×915 ve 884×1104'te açıldı: Bugün turu yerel depoya yazıyor, sunucuya istek yok, beş adım görünüyor, sayfa hatası yok (`kanit/apk25_*.png`).
  - Gerçek cihazda kurulum, Back, süreç ölümü ve galeri: **engellendi** (cihaz yok).
- **Windows:** %125 / %150 ölçek yalnız tarayıcı CSS benzetimi. Gerçek Windows'ta `baslat.vbs`, ikinci monitör ve yüksek DPI denenmedi.

## Ölçümler

Aynı makine, sentetik profil, Chromium headless, sıcak sunucu.

| Ölçüm | 6.4 | 6.5 | Hedef |
|---|---|---|---|
| Bugün'ün eyleme hazır olması (5 açılış) | p50 500 ms, en kötü 1071 ms | p50 499 ms, en kötü 730 ms | — |
| Arama sayfası, giriş → sonuç (20 sorgu) | p50 31 ms, p95 42 ms | p50 63 ms, p95 84 ms | p95 < 200 ms ✓ |

Arama yavaşladı ama hedefin altında kaldı. Nedeni katlamalı vurgunun uzun ders metinlerinde karakter eşlemesi yapması; ileride yalnızca parçaya vurgu yapılarak hızlandırılabilir.

## Güncelleme, yedek, geri alma

**Güncelleme:**
- 6.4 kurulumunun üstüne ZIP açıldı. `veri/ilerleme.json` aynı kaldı (SHA-256 eşleşti).
- 6.5 başlatıcısı 6.4 sunucusunu kapattı.
- Açık 6.4 penceresinin yeni sunucuya yaptığı kayıt kabul edildi, pencere 6.5'e yenilendi.
- Ortam: Linux benzetimi.

**Yedek:** `veri/yedek_YYYYAAGG.json` artık o günün ilk yazımından **önceki** hâl.

**Geri alma:**
- 6.4 ZIP'ini aynı klasöre açmak yeterli; `veri/` biçimi değişmedi.
- Eklenen alanlar eski sürümde yok sayılır: `gunluk_tur`, `ayarlar.hiz`.
- Tek uyumsuzluk: 6.4'e dönersen o pencerenin yazmaları yeni korumayı kullanmaz.

**Paket denetimi:**
- ZIP'te `veri/` boş; `tests/`, `docs/`, `android/`, `.github/` yok.
- `sk-ant-…` anahtar taraması temiz.

## Değişen dosyalar

- `main.py`
- `web/app.js`, `web/sayfalar.js`, `web/kavram.js`, `web/asistan.js`
- `web/style.css`, `web/index.html`
- `web/i18n_en_65.js` (yeni)
- `android/hazirla.py`
- `.github/workflows/release.yml` (ZIP hariç tutmaları)
- `tests/**`, `docs/**`

## Komutlar

```
python3 -m unittest discover -s tests          # 10 test, OK
tests/izole.sh /tmp/profil tests/sentetik_ilerleme.json &   # izole sunucu
cd tests/e2e && for t in p0_kayit p0_sinav p1_bugun p1_kavram p1_asistan_yer j2_arama j5_foto sm2; do node $t.js; done
```

Son çalıştırma (20 Ara 2026): 10 birim testi ve 181 tarayıcı denetimi geçti, 0 hata.

## 40 referans görüntü kaydı

| Görüntü | Durum |
|---|---|
| masaustu/01_bugun | S01–02 düzeltildi |
| masaustu/02_kutuphane | ertelendi (halka tanımı, filtre dönüşü) |
| masaustu/03_modul_ders | ertelendi (J2 kaynak dönüşü) |
| masaustu/04_test_geri_bildirim | ertelendi |
| masaustu/05_gozlem_testleri | ertelendi |
| masaustu/06_kavram_dersleri | değişmedi |
| masaustu/07_kavram_ogren | S08 kısmi |
| masaustu/08_kavram_hatirla | değişmedi (taslak zaten vardı; ayrıca denetlenmedi) |
| masaustu/09_kavram_ece_yorum | değişmedi |
| masaustu/10_kavram_ayirt_geri_bildirim | S05 düzeltildi |
| masaustu/11_kavram_yanlis_cevap | yanlışta seçim + beklenen + kural korunur; Devam erişilebilir |
| masaustu/12_kavram_siniflandir | J3 düzeltildi, tek sonuç |
| masaustu/13_kavram_kural_karti | mevcut: ertesi gün kilidi ve günlük tek puan (`son_deg`) |
| masaustu/14_ogretmen_paneli | S03 düzeltildi |
| masaustu/15_kart_tekrari | basılı tuş koruması; tek tuş puan (mevcut) |
| masaustu/16_gorsel_atlas | ertelendi |
| masaustu/17_orijinal_kitaplar | S04 düzeltildi; S11 ertelendi |
| masaustu/18_ilerleme | S10 düzeltildi |
| masaustu/19_arama | J2 düzeltildi |
| masaustu/20_alintilar | S04 düzeltildi; dışa aktarma kapsamı ertelendi |
| masaustu/21_ayarlar | ertelendi |
| masaustu/22_ase_beyaz_bugun | S01 (tema bağımsız) |
| masaustu/23_ase_beyaz_kavram | S06 durum ayrımı |
| masaustu/24_ai_foto_ekleme | J5 |
| masaustu/25_ai_foto_cevap | S09 |
| masaustu/26_ai_kitap_gorselleri | kullanıcı fotoğrafı ile kitap görseli ayrımı doğrulandı; yakınlaştırma dönüşü denetlenmedi |
| telefon/01_bugun | S01–02 (360×800) |
| telefon/02_kavram_ogren | S06 |
| telefon/03_kavram_uygula | S05 |
| telefon/04_test | S07 kısmi (Atla / Bitir ayrımı ertelendi) |
| telefon/05_kart | S07 |
| telefon/06_kutuphane | ertelendi |
| telefon/07_ders | ertelendi |
| telefon/24_ai_foto_ekleme | J5 |
| telefon/25_ai_foto_cevap | S09 |
| telefon/26_ai_kitap_gorselleri | denetlenmedi |
| fold/01_bugun | S12 kısmi |
| fold/02_kavram_ayirt | J3 + S03 (tam ekran asistan) |
| fold/03_ders | ertelendi |
| fold/04_atlas | S04 (Sor engeli yok); yakınlaştırma ertelendi |

## Beş dakikalık tekrar yürüyüşü

1. **Bugün → "12 kartı çalış":**
   - Bir kartı aç (boşluk ya da dokun), 3 ile "İyi" ver.
   - Sayfayı yenile: aynı kart, aynı yüz.
   - Bugün'e dön: "… tamam, … kaldı" ve toplam ayrı yazıyor.
2. **Kavram dersleri → Gözlem ve çıkarım → Ayırt et:**
   - İlk üç satırı işaretle, bir ipucu al.
   - Pencereyi daralt ya da temayı değiştir, sayfayı yenile: seçimler yerinde.
   - Kalanları bitir, kontrol et: sonuç bir kez yazılır.
3. **Uygula:** Doğru cevap ver. Cevap bir kez görünür, düğme "İkinci örneğe geç" der.
4. **Kenar çubuğu → "✦ Asistana sor":**
   - Geniş pencerede soru solda kalır, şıklar ve Kontrol açık.
   - Pencereyi daralt: asistan tam ekrana geçer, kapatınca seçimin yerinde.
5. **İlerleme → "Desteğe ihtiyacı olan modüller":**
   - Bir satırı aç; kaç cevaba dayandığını ve hangi soruların sayıldığını gör.

## 6.7 / Android 2.6 — Trader Math düzeni (27 Ara 2026)
- İstek: navigasyon ve görünüm Trader Math Course gibi olsun, isim aynı kalsın (masaüstü + APK).
- Yapılan: koyu kenar çubuğu (logo + daralt, "Ara veya git… Ctrl K", başlıksız ana bölümler, gruplar, kitap ağacı: halka + yüzde, açınca numaralı modüller), altta Ayarlar + tema + EN/TR; koyu üst çubuk (konum izi, Aa, Sohbet = tam ekran asistan, turuncu AI); açık içerik, Roboto Flex (yerel woff2, OFL); telefonda koyu üst çubuk + 5 sekme (Bugün, Kurslar, AI hapı, Kartlar, Pratik).
- Yeni temalar: "tm" (varsayılan) ve "tm-koyu"; ilk açılışta bir kez tm'ye geçilir (ayarlar.tm67). Eski temalar duruyor. İlerleme verisine dokunulmadı.
- Test: tüm e2e (j2, j5, p0_kayit, p0_sinav, p1_asistan_yer, p1_bugun, p1_kavram, s10, sm2) + 10 sunucu testi geçti. p1_asistan_yer: kalıcı giriş artık üst çubuktaki AI düğmesi (yan-ai gizli).
- Kanıt: docs/kanit/tm67_*.png

## 7.0 / Android 3.0 — okuyucu, kart tekrarı, ilerleme (31 Ara 2026)
| ID | Durum | Değişiklik | Test |
|---|---|---|---|
| Konum izi | düzeltildi | Başlık yazmayan sayfalarda (Kart tekrarı, İlerleme) önceki sayfanın adı konum izinde kalıyordu; yönlendirme başında başlık sıfırlanıyor. | `e2e/s70.js` |
| Kenar çubuğu | düzeltildi | Kitap/modül sayfasından çıkınca kenar çubuğu kitap ağacında kaydırılmış kalıyordu; etkin menü öğesi görünür yapılıyor. | `e2e/s70.js` |
| İlerleme halkaları | düzeltildi | Kenar çubuğunun `.halka` kuralı SVG halkalara bulaşıyordu (kalın siyah disk); kural `span.halka` ile sınırlandı. | `e2e/s70.js` |
| Okuyucu | eklendi | Ders sonu "Kendini yokla" (dersBul ile derse eşlenen sorular, soru kaydına yazar), "Hatırla" (boşluklu nokta, kendin puanla), "Dinle" (yalnız konuşma sentezi olan tarayıcıda), ders okuma süreleri, okuma çizgisi. | `e2e/s70.js` |
| Kart tekrarı | eklendi | 14 günlük vade takvimi, kart durumu dağılımı, kitap kitap tablo + Çalış, en zor kartlar, kart tarayıcı (arama + durum süzgeci, serbest çalışma takvime yazmaz). | `e2e/s70.js` |
| İlerleme | eklendi | 26 haftalık ısı haritası, haftalık karşılaştırma, kitap kitap ilerleme; modül tabloları katlanır (sayfa ~31.000 px → ~4.500 px). | `e2e/s70.js` |
| Uyarlanır test | düzeltildi | Soru havuzu önceden rastgele kesildiği için bir düzeyin soruları kalmayabiliyordu; artık bütün havuz kalır, seçilen sayıya ulaşınca biter. | `e2e/masa69.js` |

## 6.9 / Android 2.9 — Çalışma masası, Shredder mantığı (29 Ara 2026)
| ID | Durum | Değişiklik | Test |
|---|---|---|---|
| Masa | eklendi | `#/masa` ve `#/masa/<modül>/<sekme>`: modül modül ilerleme halkası, sıradaki adım; sekmeler Özet (6 mod), Ana fikirler, Kavramlar, Sayılar, Argümanlar, Uygula, Bana öğret, Test, Geçmiş. AI sonuçları cihazda (`strategum_masa_v1`, son 3 sürüm); testler ve anlatımlar `P.masa` içinde. | `e2e/masa69.js` (33) |
| Test türleri | eklendi | Çevrimdışı: hazır, boşluk, eşleştir, bu modülde mi. AI: çoktan, D/Y, çoklu, hatayı bul, açık uçlu (sonda puanlanır), senaryo. Düzey "uyarlanır": 2'den başlar, doğru → üst, yanlış → alt düzey. | `e2e/masa69.js` |
| AI kullanımı | eklendi | Her AI isteği günlüğe (iş, model, token, tahmini $; içerik yok); aylık sınır ve "AI kapalı" istek göndermeyi engeller. Fiyatlar Anthropic fiyat sayfasından (Opus 5.5 4/20, Sonnet 5.5 2/10, Haiku 5.5 0,10/0,50 $/MTok; web araması 10 $/1.000). | `e2e/masa69.js` |
| Seçim menüsü | eklendi | Açıkla / Örnek / Nasıl kullanırım? / Çevir; AI panelinde seçilen yanıt parçası için "Bunu sor / Kısalt". | `e2e/masa69.js` |
| Kayıtlı yalnız-AI test seçimi | düzeltildi | Anahtar yokken kayıtlı türler yalnız AI ise çevrimdışı türlere döner (test başlatılamaz kalmıyordu). | `e2e/masa69.js` |
| p1_kavram yarış | düzeltildi | Test, sayfayı yenilemeden önce kaydı sunucuya yazdırıyor (400 ms gecikmeli kayıt yarışı, ara sıra 11/12). | `e2e/p1_kavram.js` |

## 6.8 / Android 2.8 — açık kalanlar kapatıldı (28 Ara 2026)
| ID | Durum | Değişiklik | Test |
|---|---|---|---|
| J4 | düzeltildi | Yanlış cevapta "📖 Dersi oku" ilgili dersi (soru + doğru şık + açıklama ↔ ders metni eşleşmesi) testten çıkmadan çekmecede açar; doğru cevap ve anahtar kelimeler işaretli; "Turun sonunda yeniden sor"; "Teste dön" odağı Devam'a geri verir. Özet ekranında da var. | `e2e/s68.js` |
| "Tekrar" kartı | düzeltildi | Aynı gün "Tekrar" denen kartın turdaki ikinci cevabı SM-2'ye ikinci puan yazmaz (ef / tekrar değişmez; bilinirse yarına, yine Tekrar ise bugün). | `e2e/sm2.js` (+2) |
| Hatalarım | düzeltildi | `#/hatalarim` sayfası: kitap / tür / neden / zaman filtreleri, "Üçünü şimdi tekrar et", "Filtredekilerin hepsini çöz", satırdan ders. | `e2e/s68.js` |
| S07 Atla / Bitir | düzeltildi | "✕ Bitir" ayrı (telefonda 42 px aralık), kalan soru varken onay ister. | `e2e/s68.js` |
| J2 alıntı döngüsü | düzeltildi | Orijinal metin alıntısı → okuyucuda aynı paragraf işaretli + "Alıntılarıma dön". | `e2e/s68.js` |
| S11 | düzeltildi | Orijinal kitaplar > Kapsam: kitap başına modül, ders, soru, görsel soru, kart, görsel, sayfa ve tam metin / yalnız tarama / yok; toplamlar katalogla eşleşir. | `e2e/s68.js` |
| S12 | düzeltildi | Mutabakat testi: rozet = kart sayfası = Bugün (sentetik profilde 289). | `e2e/s68.js` |
| Kısayol sayfası | düzeltildi | "?" tuşu ve Ayarlar kartı. | `e2e/s68.js` |
| "Bu öğeyi bildir" | düzeltildi | Test geri bildiriminde ve özette ⚑ Bildir; ilerleme kaydında `bildirimler`; Ayarlar > Bildirdiklerim (kopyala / temizle). | `e2e/s68.js` |
| Asistan fiyat metni | doğrulandı | "web araması 1.000 aramada 10 $" Anthropic duyurusuyla uyumlu (token ücretine ek): https://anthropic.com/news/web-search-api | — |
| PC ↔ telefon aktarımı | mevcut davranış doğrulandı | Bilgisayarda "İlerlemeyi indir", telefonda "Yapıştırarak yükle" (ve tersi) zaten var. | — |
- Hâlâ açık: beş yeni iki dilli kavram ünitesi + "tedarikçi" alıştırması (içerik yazımı), A–F puanlama düzeneğinin genel test motoruna taşınması, editoryal tarama.
