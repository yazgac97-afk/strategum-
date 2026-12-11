# -*- coding: utf-8 -*-
MODULLER = [{'id': 'dk21',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Küçük Sayılar Yasası',
  'alt': 'Küçük örneklemler neden aşırı sonuç verir ve zihnimiz neden şansa sebep uydurur?',
  'ozet': 'Kahneman bu bölüme böbrek kanseri haritasıyla başlıyor ve gösteriyor ki küçük örneklemler hem çok yüksek hem çok düşük '
          'sonuçları daha sık üretir. Sistem 1 her şeye bir sebep arar, “salt istatistiksel” gerçeklerle ise başa çıkamaz. Rastlantıda '
          'desen görme eğilimi; sıcak el yanılgısından küçük okul yatırımına kadar pahalı hatalara yol açar.',
  'dersler': [{'baslik': 'Böbrek kanseri haritası: aynı ilçeler hem en iyi hem en kötü',
               'metin': 'ABD’deki 3.141 ilçede böbrek kanseri sıklığına bakıldığında, en düşük oranların çoğunlukla kırsal, seyrek nüfuslu '
                        've geleneksel olarak Cumhuriyetçi eyaletlerdeki ilçelerde olduğu görülür. İlk akla gelen açıklama kırsal hayatın '
                        'temizliğidir: hava ve su kirliliği yok, katkısız taze yiyecek var. Ama en yüksek oranlar da aynı türden ilçelerde '
                        'çıkar ve bu kez akla yoksulluk, sağlık hizmetine erişimsizlik, yağlı beslenme, alkol ve tütün gelir. Kırsal yaşam '
                        'hem çok yüksek hem çok düşük oranı birden açıklayamaz. Asıl etken, kırsal ilçelerin nüfusunun küçük olmasıdır. '
                        'Yazar örneği istatistikçiler Howard Wainer ve Harris Zwerling’den aldığını söylüyor. Ders epidemiyoloji değil; '
                        'zihnimizle istatistik arasındaki zor ilişki.',
               'noktalar': ['3.141 ilçe; en düşük ve en yüksek oranlar aynı tip (kırsal, seyrek) ilçelerde',
                            'Kırsal yaşam iki zıt sonucu birden açıklayamaz',
                            'Gerçek etken: küçük nüfus = küçük örneklem',
                            'Sistem 1 nedensellik bulmakta usta, “salt istatistik” karşısında beceriksiz'],
               'gorseller': []},
              {'baslik': 'Torba ve bilyeler: tesadüfün düzenli matematiği',
               'metin': 'Tek bir rastlantısal olay açıklanamaz ama rastlantısal olayların toplamı çok düzenli davranır. Yarısı kırmızı, '
                        'yarısı beyaz bilyelerle dolu bir torbadan körlemesine 4 bilye çekip geri attığınızı ve bunu defalarca '
                        'tekrarladığınızı düşünün. “2 kırmızı 2 beyaz” sonucu, “4 kırmızı” ya da “4 beyaz” sonucundan neredeyse tam 6 kat '
                        'daha sık çıkar. Bu, yumurtaya çekiçle vurunca ne olacağını bilmek kadar kesin bir matematik gerçeğidir; kabuğun '
                        'nasıl dağılacağını tek tek bilemezsiniz ama genel sonucu bilirsiniz. Fark şu: çekiç-yumurta örneğindeki tatmin '
                        'edici sebep-sonuç hissi, örneklemede hiç yoktur. Jack her seferinde 4, Jill 7 bilye çekerse, tamamen tek renk '
                        '(homojen) örneği Jack 8 kat daha sık görür: beklenen oranlar %12,5 ve %1,56.',
               'noktalar': ['4 bilyede “2-2” sonucu “4-0”dan ~6 kat sık',
                            'Jack (4 bilye) homojen örneği Jill’den (7 bilye) 8 kat sık görür',
                            'Beklenen oranlar: %12,5’e karşı %1,56',
                            'Örneklemede çekiç-yumurta gibi bir nedensellik hissi yoktur'],
               'gorseller': []},
              {'baslik': 'Yapay sonuç (artifact): açıklanacak bir şey yok',
               'metin': 'ABD nüfusunu dev bir torba gibi düşünün; bazı bilyeler “BK” (böbrek kanseri) işaretli. Her ilçeyi bu torbadan '
                        'çekilmiş bir örneklemle doldurduğunuzda, kırsal ilçelerin örneklemi küçük olur. Jack ile Jill oyununda olduğu '
                        'gibi aşırı sonuçlar en çok seyrek nüfuslu ilçelerde çıkar. Bu açıklama nedensel değil, istatistikseldir: küçük '
                        'nüfus kanseri ne yapar ne önler, sadece oranın çok yüksek ya da çok düşük görünmesine izin verir. Analizi gelecek '
                        'yıl tekrarlasanız aynı genel desen çıkar ama geçen yıl kanserin yaygın göründüğü ilçeler bu yıl öyle olmayabilir. '
                        'Bilim insanlarının “artifact” dediği şey budur: tamamen araştırma yönteminin bir özelliğinden, burada örneklem '
                        'büyüklüğünden doğan gözlem.',
               'noktalar': ['Aşırı sonuçlar (yüksek de düşük de) küçük örneklemlerde daha olası',
                            'Açıklama nedensel değil istatistiksel',
                            'Artifact: yöntemin (örneklem büyüklüğünün) ürettiği gözlem',
                            'Ertesi yıl “uç” ilçeler değişebilir; desen aynı kalır'],
               'gorseller': []},
              {'baslik': 'Biliyordunuz ama iyi bilmiyordunuz',
               'metin': 'Büyük örneklemlerin küçüklerden daha güvenilir olduğunu, istatistik bilmeyen insanlar bile büyük sayılar yasası '
                        'adıyla duymuştur. Ama yazara göre “bilmek” evet-hayır meselesi değildir. Hikâyeyi okurken “seyrek nüfuslu” '
                        'özelliği muhtemelen hemen dikkatinizi çekmedi, 4 ile 7 bilye arasındaki farkın büyüklüğü de sizi biraz şaşırttı. '
                        'Şu iki cümlenin tamamen aynı anlama geldiğini görmek hâlâ çaba ister: “Büyük örneklemler küçüklerden daha '
                        'kesindir” ve “Küçük örneklemler aşırı sonuçları daha sık üretir.” İlki kulağa doğru gelir, ama ikincisi sezgisel '
                        'olarak oturmadan ilkini gerçekten anlamış sayılmazsınız. Kahneman’a göre Amos’la yaptıkları ilk çalışma, '
                        'deneyimli araştırmacıların bile örnekleme etkileri konusunda zayıf sezgilere sahip olduğunu gösterdi.',
               'noktalar': ['Büyük sayılar yasası: büyük örneklem daha güvenilir',
                            '“Daha kesin” ile “küçük örneklem daha sık uç sonuç verir” aynı şey',
                            'İkinci cümle sezgisel oturmadan birinci anlaşılmış değildir',
                            'Uzman araştırmacılar da örnekleme sezgisinde zayıf'],
               'gorseller': []},
              {'baslik': 'Araştırmacının kumarı ve “Küçük Sayılar Yasasına İnanç”',
               'metin': 'Kahneman ile Amos’un işbirliği 1970’lerin başında, eğitimsiz insanların iyi “sezgisel istatistikçi” olduğu '
                        'iddiasıyla başladı; Michigan Üniversitesi’ndeki bazı araştırmacılar bu konuda iyimserdi. Bir araştırmacı için '
                        'örnekleme oynaklığı pahalı bir engeldir: altı yaşındaki kızların kelime dağarcığı erkeklerden gerçekten geniş '
                        'olsa bile, şansa bağlı olarak sonuçsuz ya da tersi bir örneklem seçebilirsiniz. Riski azaltmanın tek yolu '
                        'yeterince büyük örneklemdir. Yazarın okuduğu bir makale, psikologların doğru hipotezlerini doğrulayamama riskinin '
                        '%50 olduğu kadar küçük örneklemler seçtiğini gösteriyordu. Kahneman istatistik öğrettiği hâlde örneklem '
                        'büyüklüğünü hiç hesapla seçmemişti; gelenek ve sezgisine güvenmişti. Amos’la, aralarında iki istatistik ders '
                        'kitabı yazarının da bulunduğu uzmanlara anket uyguladılar. Ortak makalelerinin adı “Küçük Sayılar Yasasına İnanç” '
                        'oldu: sezgiler, büyük sayılar yasasının küçük sayılara da uygulandığını varsayar gibi davranıyordu. Öneri netti: '
                        'istatistiksel sezgilere şüpheyle bakın, mümkün olduğunda izlenim yerine hesap kullanın.',
               'noktalar': ['Michigan’daki iyimserler: insanlar iyi sezgisel istatistikçidir (yanlış çıktı)',
                            'Psikologların örneklemleri %50 başarısızlık riski taşıyordu',
                            'Kahneman da örneklem büyüklüğünü hesapla değil sezgiyle seçmişti',
                            'Makale: “Belief in the Law of Small Numbers”',
                            'Öneri: izlenim oluşturmayı mümkün olduğunca hesapla değiştir'],
               'gorseller': []},
              {'baslik': 'Şüphe yerine kesinlik önyargısı',
               'metin': '“300 yaşlıyla yapılan bir telefon anketinde %60 başkanı destekliyor.” Bunu üç kelimeyle özetleyin derseniz büyük '
                        'ihtimalle “yaşlılar başkanı destekliyor” dersiniz. Anketin telefonla ve 300 kişiyle yapılması arka plan '
                        'bilgisidir ve ilgi çekmez; örneklem 150 ya da 3.000 olsa da özetiniz değişmez. Mesajda iki tür bilgi vardır: '
                        'hikâye ve hikâyenin kaynağı; doğal olarak hikâyeye odaklanırız. Güvenilirlik açıkça düşükse (“taraflı bir grubun '
                        'çarpık anketi”) mesajı reddederiz, ama “New York Times’ta okudum” ile “su sebilinin başında duydum” arasını '
                        'yeterince ayırt eder miyiz? WYSIATI (gördüğün neyse o) ilkesi, Sistem 1’in inanç derecelerini ayırt edemediğini '
                        'düşündürür. Sistem 1 şüpheye yatkın değildir; belirsizliği bastırır ve olabildiğince tutarlı hikâyeler kurar. '
                        'Sistem 2 şüphe edebilir ama şüpheyi sürdürmek kesinliğe kaymaktan daha zordur.',
               'noktalar': ['İnsanlar örneklem büyüklüğüne yeterince duyarlı değil (150 ≈ 3.000)',
                            'Mesaj = hikâye + kaynak; dikkat hikâyeye gider',
                            'Sistem 1 şüphe etmez, tutarlı hikâye kurar',
                            'Sistem 2 şüphe edebilir ama bu emek ister',
                            'Küçük sayılar yasası, kesinliği şüpheye tercih eden genel önyargının bir yüzü'],
               'gorseller': []},
              {'baslik': 'Fazla anlamlı bir dünya: hale etkisiyle akrabalık',
               'metin': 'Küçük örneklemlerin geldikleri topluluğa çok benzediğine inanma eğilimi daha büyük bir hikâyenin parçasıdır: '
                        'gördüğümüz şeyin tutarlılığını abartırız. Araştırmacıların birkaç gözlemden öğrenilebileceklere aşırı güvenmesi, '
                        'hale etkisiyle yakından ilişkilidir; çok az tanıdığımız birini anladığımız hissi de buradan gelir. Sistem 1 '
                        'kırıntı kanıtlardan zengin bir resim kurarak gerçeklerin önünden koşar. Yazarın deyişiyle, sonuca atlayan bir '
                        'makine küçük sayılar yasasına inanıyormuş gibi davranır ve gerçekliğin olduğundan daha anlamlı bir temsilini '
                        'üretir.',
               'noktalar': ['Gördüğümüzün tutarlılığını abartırız',
                            'Birkaç gözleme aşırı güven ≈ hale etkisi',
                            'Sistem 1 kırıntılardan zengin resim kurar',
                            'Sonuca atlayan makine = küçük sayılar yasasına inanan makine'],
               'gorseller': []},
              {'baslik': 'Sebep ve şans: altı bebek ve aslanlar',
               'metin': 'Çağrışımsal makine sebep arar; istatistiksel bakış ise olayı “onun yerine ne olabilirdi” sorusuyla '
                        'ilişkilendirir. Bir hastanede art arda doğan altı bebeğin cinsiyet sırasını düşünün: EEEKKK, KKKKKK ve EKEEKE. '
                        'Olaylar bağımsız ve E ile K yaklaşık eşit olası olduğu için altı doğumluk her dizi diğeri kadar olasıdır. Yine de '
                        'sezgi “tabii ki değil” der ve sadece üçüncüsü rastlantısal göründüğü için ona daha yüksek olasılık verir. Biz '
                        'desen arayan, tutarlı bir dünyaya inanan varlıklarız; altı kızlık bir dizinin mekanik bir sebepten ya da birinin '
                        'niyetinden doğduğunu düşünürüz. Yazara göre nedensellik varsaymanın evrimsel bir avantajı olmuş olabilir: '
                        'aslanlar ovada rastgele zamanlarda görünse bile, görünme sıklığındaki belirgin bir artışı fark edip tepki vermek, '
                        'bu artış rastlantısal dalgalanma olsa bile daha güvenlidir.',
               'noktalar': ['Bağımsız olaylarda her dizi eşit olasıdır (EEEKKK = KKKKKK = EKEEKE)',
                            'Sadece “karışık görünen” dizi rastlantısal görünür',
                            'Desen gördüğümüzde sürecin rastlantısal olduğunu çabucak reddederiz',
                            'Evrimsel uyanıklık: aslan sıklığında artış varsaymak güvenliydi'],
               'gorseller': []},
              {'baslik': 'Londra bombardımanı ve iki filo',
               'metin': 'İstatistikçi William Feller’in örneğinde, İkinci Dünya Savaşı’nda Londra’ya yağan roketlerin isabet haritasında '
                        'göze batan boşluklar vardı; bombardımanın rastgele olamayacağı düşünüldü, hatta bazıları hasarsız bölgelerde '
                        'Alman casusları olduğundan şüphelendi. Dikkatli analiz, dağılımın tipik bir rastlantısal süreç olduğunu gösterdi. '
                        'Feller’in sözüyle, eğitimsiz göze rastlantı düzenlilik ya da kümelenme eğilimi gibi görünür. Kahneman bunu 1973 '
                        'Yom Kippur Savaşı’nda uyguladı: Aynı üsten uçan iki filodan biri dört uçak kaybetmiş, diğeri hiç kaybetmemişti ve '
                        '“şanssız” filonun neyi yanlış yaptığını bulmak için soruşturma başlatılmıştı. İki filo arasında önceden bir fark '
                        'beklemek için sebep yoktu ve operasyonel fark bulunamadı. Yazar soruşturmanın durdurulmasını önerdi: en olası '
                        'açıklama şanstı, belirsiz bir sebebi rastgele aramak umutsuzdu ve kayıp veren filonun pilotlarına, kendilerinin '
                        've ölen arkadaşlarının suçlu olduğu hissini yüklemek gereksizdi.',
               'noktalar': ['Feller: rastlantı eğitimsiz göze kümelenme gibi görünür',
                            'Londra’daki “boşluklar” casus değil şanstı',
                            '1973: bir filo 4 uçak, diğeri 0 kaybetti',
                            'Kahneman’ın tavsiyesi: şansı kabul et, soruşturmayı durdur'],
               'gorseller': []},
              {'baslik': 'Sıcak el yanılgısı (hot hand)',
               'metin': 'Amos ile öğrencileri Tom Gilovich ve Robert Vallone, basketboldaki “sıcak el” inancını incelediler. Bir oyuncu '
                        'art arda üç dört basket atınca, onun o an “ısındığı”, sayı atma eğiliminin geçici olarak arttığı yargısına '
                        'direnmek imkânsız gibidir; takım arkadaşları ona daha çok pas verir, rakip ona çift adam savunma yapar. Binlerce '
                        'atış dizisinin analizi hayal kırıklığı yaratan bir sonuç verdi: profesyonel basketbolda ne sahadan atışta ne '
                        'serbest atışta sıcak el diye bir şey vardı. Bazı oyuncular elbette daha isabetlidir ama isabet ve ıska dizileri '
                        'rastlantısallığın bütün testlerini geçer. Sıcak el tamamen izleyenin gözündedir. Basın bulguyu şaşırtıcı olduğu '
                        'için haberleştirdi ve genel tepki inanmamak oldu; Boston Celtics’in ünlü koçu Red Auerbach “Bu adam da kim? Bir '
                        'araştırma yapmış. Umurumda değil” dedi. Yazara göre rastlantıda desen görme eğilimi, bir araştırmadan çok daha '
                        'etkileyicidir.',
               'noktalar': ['Gilovich, Vallone ve Tversky’nin basketbol çalışması',
                            'Profesyonel basketbolda sıcak el bulunamadı (saha ve serbest atış)',
                            'Atış dizileri rastlantısallık testlerini geçiyor',
                            'Red Auerbach’ın tepkisi: “Umurumda değil”',
                            'Sıcak el yaygın ve güçlü bir bilişsel yanılsama'],
               'gorseller': []},
              {'baslik': 'Yatırım danışmanı, CEO ve küçük okullar',
               'metin': 'Desen yanılsaması basketbol sahası dışında da etkilidir. Bir yatırım danışmanının olağanüstü yetenekli olduğuna '
                        'karar vermek için kaç iyi yıl beklemelisiniz? Bir CEO’nun satın almalarda üstün yetenekli olduğuna inanmak için '
                        'kaç başarılı satın alma gerekir? Yazarın kısa cevabı: sezginizi izlerseniz çoğu zaman rastlantısal bir olayı '
                        'sistematik sanma hatası yaparsınız. Wainer ve Zwerling’in makalesi Gates Vakfı’nın başarılı okulların '
                        'özelliklerine dair bulguları izlemek için yaptığı yaklaşık 1,7 milyar dolarlık yatırımı anlatır. '
                        'Pennsylvania’daki 1.662 okulluk bir araştırmada en iyi 50 okulun 6’sı küçüktü; bu 4 kat fazla temsil demekti. '
                        'Vakıf küçük okullar kurmaya, büyük okulları bölmeye yöneldi; Annenberg Vakfı, Pew Charitable Trust ve ABD Eğitim '
                        'Bakanlığı’nın Smaller Learning Communities programı da katıldı. Oysa en kötü okullara bakılsaydı onların da '
                        'ortalamadan küçük olduğu görülecekti: küçük okullar daha iyi değil, sadece daha değişkendir. Wainer ve Zwerling’e '
                        'göre büyük okullar, özellikle ders seçeneğinin değerli olduğu üst sınıflarda, daha iyi sonuç bile veriyor '
                        'olabilir.',
               'noktalar': ['Kaç iyi yıl “yetenek” demeye yeter? Sezgi rastlantıyı sistematik sanar',
                            'Gates Vakfı: ~1,7 milyar dolar, küçük okullar',
                            '1.662 okul; en iyi 50’nin 6’sı küçük (4 kat fazla temsil)',
                            'En kötü okullar da küçük: küçük okul = daha değişken',
                            'Kolay kurulan nedensel hikâye (kişisel ilgi) yanlış olgulara dayanıyordu'],
               'gorseller': []},
              {'baslik': 'İki büyük ders ve “Küçük sayılar üzerine konuşurken”',
               'metin': 'Yazara göre küçük sayılar yasası zihnin işleyişine dair iki büyük hikâyenin parçasıdır. Birincisi: mesajların '
                        'içeriğine, güvenilirlik bilgisinden daha çok dikkat ederiz ve sonunda verilerin haklı çıkardığından daha basit ve '
                        'tutarlı bir dünya görüşüne varırız. Sonuca atlamak, hayal dünyamızda gerçek dünyadakinden daha güvenli bir '
                        'spordur. İkincisi: istatistik, nedensel açıklama ister gibi görünen ama buna izin vermeyen pek çok gözlem üretir; '
                        'dünyadaki birçok olgu örnekleme kazaları dahil şansa bağlıdır ve şans olaylarının nedensel açıklamaları '
                        'kaçınılmaz olarak yanlıştır. Bölüm sonundaki örnek cümleler bunu iş hayatına taşır: yeni CEO’dan sonra üç '
                        'başarılı filmi olan stüdyo için “sıcak el” ilan etmek için erken; yeni trader’ın serisinin şans olma olasılığını '
                        'bir istatistikçiye hesaplatmadan ona dahi denmemeli; gözlem sayısı çıkarım için az; ve yeterli örneklem olana '
                        'kadar deney sonuçlarını gizli tutmak, erken sonuca varma baskısını önler.',
               'noktalar': ['İçeriğe güvenilirlikten çok dikkat ederiz → fazla basit dünya görüşü',
                            'Şans olaylarının nedensel açıklamaları kaçınılmaz olarak yanlış',
                            '“Üç başarılı film sıcak el demek için erken”',
                            '“Trader’ın serisinin şans olasılığını istatistikçiye sor”',
                            '“Yeterli örneklem olana kadar sonuçları gizli tut”'],
               'gorseller': []}],
  'puf': ['Bir “en iyi” listesine bakarken “en kötü” listesine de bak; ikisinde de aynı tip (küçük) birimler varsa büyük ihtimalle şans '
          'görüyorsun.',
          'Bir oranın kaç kişi/işlem üzerinden hesaplandığını mutlaka sor; küçük tabanlı oranlar uç değerlere yatkındır.',
          'Bir fon yöneticisinin ya da trader’ın birkaç iyi yılını “yetenek” saymadan önce bu serinin şansla çıkma olasılığını hesapla ya '
          'da hesaplat.',
          'Kendi deney veya test sonuçlarını (A/B testi, pilot proje) yeterli örneklem toplanana kadar paylaşma; erken baskı seni yanlış '
          'sonuca iter.',
          'Haberi okurken “kaynak ne, örneklem kaç?” sorularını hikâyenin kendisi kadar önemse.',
          'Rastgele bir dizide (fiyat hareketi, kazanma serisi) düzen görüyorsan, önce “bu tamamen şans olsaydı neye benzerdi?” diye sor.',
          'Bir ekibin kötü sonucu için suçlu arayan bir soruşturma başlatmadan önce, iki ekip arasında gerçek bir fark beklemek için sebep '
          'var mı diye bak.',
          'Örneklem büyüklüğünü sezgiyle değil hesapla belirle; Kahneman’ın tavsiyesi izlenim yerine hesap kullanmak.',
          '“Sıcak el” hissine kapılıp bir kişiye ya da stratejiye fazla kaynak yığmadan önce dizinin rastlantı testlerinden geçip '
          'geçmediğine bak.',
          'Birkaç gözlemden bir insan hakkında zengin bir kanaat oluşturduğunu fark ettiğinde, bunun hale etkisi olabileceğini hatırla.',
          '“Küçük birimler daha iyi” gibi bir bulguya dayanarak büyük yatırım yapmadan önce küçük birimlerin sadece daha değişken olup '
          'olmadığını kontrol et.',
          'Bir dönem iyi giden bir yöneticiye ya da şirkete “artık hep böyle gider” demek yerine, gözlem sayısının çıkarım için yeterli '
          'olup olmadığını sor.'],
  'senaryolar': [{'durum': 'Bir gazete, ülkedeki en düşük boşanma oranına sahip ilçelerin çoğunun küçük dağ köyleri olduğunu yazıyor ve '
                           'bunu “geleneksel yaşamın gücü” ile açıklıyor.',
                  'soru': 'Kahneman’ın yaklaşımıyla ilk sorman gereken şey ne?',
                  'secenekler': ['Geleneksel yaşamın aile bağlarını nasıl güçlendirdiği',
                                 'En yüksek oranlı ilçeler de küçük yerler mi acaba?',
                                 'Gazetenin bu haberi hangi siyasi amaçla yaptığı',
                                 'Dağ köylerinde ortalama evlilik yaşının kaç olduğu'],
                  'dogru': 1,
                  'aciklama': 'Küçük nüfuslu birimler hem çok düşük hem çok yüksek oranları daha sık üretir. En kötü listede de küçük '
                              'yerler varsa, gördüğün şey bir sebep değil örnekleme etkisidir (artifact).'},
                 {'durum': 'Ekibine yeni katılan bir trader ilk dört ayın dördünde de kâr etti. Müdürün ona hemen iki kat limit vermek '
                           'istiyor.',
                  'soru': 'Bölümün bakış açısına en uygun tepki hangisi?',
                  'secenekler': ['Dört ayın dördü de kârlı olduğuna göre yeteneği artık açıktır',
                                 'Limiti hemen artırmak, motivasyonunu korumak için gerekli',
                                 'Serinin şans olma olasılığını tahmin etmeden dahi ilan etme',
                                 'Kârlı ayların ardından zarar gelecek, limiti hemen düşür'],
                  'dogru': 2,
                  'aciklama': 'Bölüm sonundaki örnek cümle tam da bu: yeni trader’ın serisinin tesadüf olma ihtimalini bir istatistikçiye '
                              'hesaplatmadan ona dahi denmemeli. Zarar geleceğini kesin varsaymak da ayrı bir nedensel hatadır.'},
                 {'durum': 'Şirketin iki satış bölgesi var; aynı ürün, benzer ekip. Bu çeyrekte bölgelerden biri hedefin çok altında '
                           'kaldı, diğeri hedefi tutturdu. Yönetim zayıf bölgeyi mercek altına almak için uzun bir iç soruşturma '
                           'başlatıyor.',
                  'soru': 'Kahneman’ın Yom Kippur Savaşı’ndaki tavsiyesine göre ne önerirdin?',
                  'secenekler': ['Önce aralarında gerçek fark beklemek için sebep var mı bak',
                                 'Zayıf bölgedeki bütün çalışanları tek tek sorgulayıp raporla',
                                 'Başarılı bölgenin yöntemlerini hemen zayıf bölgeye kopyalat',
                                 'Zayıf bölgenin müdürünü bir uyarıyla hemen görevden al'],
                  'dogru': 0,
                  'aciklama': 'İki filo örneğinde olduğu gibi, önceden bir fark beklemek için sebep yoksa en olası açıklama şanstır. '
                              'Rastgele sebep aramak umutsuzdur ve ekibe gereksiz suçluluk yükler.'},
                 {'durum': 'Bir arkadaşın rulette son altı turun hepsinde kırmızı geldiğini görüyor ve “Bu masa bozuk, ya da sıradaki '
                           'kesin siyah” diyor.',
                  'soru': 'Bölüme göre doğru düşünce hangisi?',
                  'secenekler': ['Art arda altı kırmızı, masanın hileli olduğunu kanıtlar',
                                 'Sırada siyah gelme olasılığı artık belirgin şekilde yüksek',
                                 'Kırmızı ısınmış durumda, kırmızıya oynamaya devam etmek gerekir',
                                 'Bağımsız turlarda her altılı dizi eşit derecede olasıdır'],
                  'dogru': 3,
                  'aciklama': 'Altı bebek örneğindeki gibi bağımsız olaylarda her dizi eşit olasıdır. Düzen gören zihin hemen “rastlantı '
                              'değil” sonucuna atlar; rastlantısal süreçler de düzenli görünen diziler üretir.'},
                 {'durum': 'Bir vakıf, ülkedeki en başarılı 100 okulun belirgin biçimde küçük okullardan oluştuğunu görüp büyük okulları '
                           'bölmek için büyük bir bütçe ayırmayı planlıyor.',
                  'soru': 'Karar vermeden önce hangi veriye bakılmalı?',
                  'secenekler': ['Küçük okullardaki öğretmenlerin memnuniyet anketleri',
                                 'En başarısız okulların da küçük olup olmadığı',
                                 'Büyük okulları bölmenin bina ve taşınma maliyeti',
                                 'Velilerin küçük okulları tercih edip etmediği'],
                  'dogru': 1,
                  'aciklama': 'Gates Vakfı örneğinde en kötü okulların da küçük olduğu ortaya çıktı. Küçük okullar daha iyi değil, daha '
                              'değişkendir; nedensel hikâye yanlış olgulara kurulmuştu.'},
                 {'durum': 'Bir ürün sayfasında “Kullanıcılarımızın %90’ı memnun!” yazıyor; küçük harflerle ankete 10 kişinin katıldığı '
                           'belirtilmiş.',
                  'soru': 'Bölüme göre zihnin bu mesajı nasıl işleme eğiliminde?',
                  'secenekler': ['Örneklemin yalnızca 10 kişi olduğunu hemen fark edip mesajı reddeder',
                                 'Hikâyeye (memnuniyet) odaklanıp örneklem bilgisini geçiştirir',
                                 'Rakamı abartılı bulup mesajın tam tersine inanmaya başlar',
                                 'Sadece güvenilir bir kaynaktan geliyorsa mesajı dikkate alır'],
                  'dogru': 1,
                  'aciklama': 'Telefon anketi örneğindeki gibi insanlar örneklem büyüklüğüne yeterince duyarlı değildir; mesajın hikâyesi '
                              'kaynağının güvenilirliğinden daha çok dikkat çeker. Sistem 1 inanç derecelerini ayırt etmekte zayıftır.'},
                 {'durum': 'Yeni bir film stüdyosu CEO’su göreve geldikten sonra arka arkaya üç gişe başarısı geldi. Yönetim kurulu ona '
                           'beş yıllık dev bir prim paketi önermek istiyor.',
                  'soru': 'Bölümün “konuşurken” cümlelerinden hangisi buraya uyar?',
                  'secenekler': ['“Üç film, CEO’nun sıcak eli olduğunu söylemek için erken.”',
                                 '“Üç başarı yeteneği kanıtlar, primi hemen verelim.”',
                                 '“Başarıların ardından mutlaka bir çöküş gelecektir.”',
                                 '“Filmlerin başarısının tamamı aslında pazarlama ekibine aittir.”'],
                  'dogru': 0,
                  'aciklama': 'Bölüm sonundaki ilk cümle birebir bu durumu anlatır: üç başarılı film sıcak el ilan etmek için yeterli '
                              'değildir.'},
                 {'durum': 'Bir müşteri temsilcisi, geçen hafta şikâyet eden üç müşterinin hepsinin aynı mahalleden olduğunu fark edip '
                           'mahallede “bir sorun olduğu” sonucuna varıyor.',
                  'soru': 'Bu düşünceyi bölümle ilişkilendirirsek en isabetli yorum hangisi?',
                  'secenekler': ['Üç gözlem, bir eğilimi kesin olarak kanıtlamak için yeterlidir',
                                 'Mahallede kesinlikle bir rakip firma faaliyet gösteriyor',
                                 'Kümelenme rastlantıda da çıkar; az gözlemle sebep uydurmayalım',
                                 'Şikâyetler tesadüf olamaz, çünkü hepsi aynı hafta içinde geldiler'],
                  'dogru': 2,
                  'aciklama': 'Feller’in dediği gibi rastlantı eğitimsiz göze kümelenme olarak görünür. Örneklem çok küçükken sebep aramak '
                              'küçük sayılar yasasına teslim olmaktır.'}],
  'sorular': [{'soru': 'ABD’deki böbrek kanseri örneğinde en düşük VE en yüksek oranların kırsal ilçelerde çıkmasının asıl nedeni nedir?',
               'secenekler': ['Kırsal bölgelerde sağlık kayıtlarının eksik tutulması',
                              'Cumhuriyetçi eyaletlerdeki sağlık politikaları',
                              'Kırsal yaşamın hem sağlıklı hem sağlıksız yönleri',
                              'Kırsal ilçelerin nüfuslarının çok küçük olması'],
               'dogru': 3,
               'aciklama': 'Küçük nüfus küçük örneklem demektir; küçük örneklemler iki yönde de uç sonuçları daha sık üretir.',
               'zorluk': 1},
              {'soru': 'Yarısı kırmızı yarısı beyaz bir torbadan 4 bilye çekildiğinde “2 kırmızı 2 beyaz” sonucu “4 kırmızı” sonucuna göre '
                       'yaklaşık kaç kat sık çıkar?',
               'secenekler': ['Yaklaşık 2 kat', 'Yaklaşık 4 kat', 'Yaklaşık 6 kat', 'Yaklaşık 10 kat'],
               'dogru': 2,
               'aciklama': 'Kitaba göre “2-2” sonucu, “4 kırmızı” ya da “4 beyaz” sonucundan neredeyse tam 6 kat daha sık gözlenir.',
               'zorluk': 2},
              {'soru': 'Jack her seferinde 4, Jill 7 bilye çekiyor. Tamamen tek renkli örnek gözlemleme oranları kitapta nasıl verilir?',
               'secenekler': ['Jack %12,5 — Jill %1,56', 'Jack %25,0 — Jill %6,25', 'Jack %6,25 — Jill %1,56', 'Jack %12,5 — Jill %3,125'],
               'dogru': 0,
               'aciklama': 'Beklenen oranlar %12,5 ve %1,56’dır; yani Jack homojen örneği 8 kat daha sık görür.',
               'zorluk': 3},
              {'soru': 'Bilimde “artifact” (yapay sonuç) ne demektir?',
               'secenekler': ['Bir deneyde bilerek ve kasıtlı olarak üretilmiş sahte veri',
                              'Tamamen araştırma yönteminin bir yönünden doğan gözlem',
                              'Tekrarlandığında aynen çıkan güvenilir ve sağlam bir bulgu',
                              'Nedensel bir mekanizmanın dolaylı ama güçlü bir kanıtı'],
               'dogru': 1,
               'aciklama': 'Kitaptaki tanım: tamamen araştırma yönteminin bir özelliğinden (burada örneklem büyüklüğü farkından) üretilen '
                           'gözlem.',
               'zorluk': 2},
              {'soru': 'Yazara göre hangi iki cümle tamamen aynı anlama gelir?',
               'secenekler': ['“Büyük örneklem daha kesindir” / “Küçük örneklem daha sık uç sonuç verir”',
                              '“Küçük örneklem daha hızlıdır” / “Büyük örneklem daha pahalıdır”',
                              '“Büyük örneklem daha temsilidir” / “Küçük örneklem daha yanlıdır”',
                              '“Küçük örneklem daha az güvenilirdir” / “Büyük örneklem her zaman doğrudur”'],
               'dogru': 0,
               'aciklama': 'İkinci ifade sezgisel olarak oturmadan, birinciyi gerçekten anlamış sayılmazsınız.',
               'zorluk': 2},
              {'soru': 'Kahneman’ın okuduğu makaleye göre psikologlar örneklemlerini ne kadar küçük seçiyordu?',
               'secenekler': ['Doğru hipotezleri doğrulayamama riski yaklaşık %10 olacak kadar',
                              'Doğru hipotezleri doğrulayamama riski %25 olacak kadar',
                              'Doğru hipotezleri doğrulayamama riski %50 olacak kadar',
                              'Doğru hipotezleri doğrulayamama riski %75 olacak kadar'],
               'dogru': 2,
               'aciklama': 'Makale, psikologların doğru hipotezlerini doğrulayamama riskini %50’ye çıkaran küçüklükte örneklemler '
                           'seçtiğini gösteriyordu.',
               'zorluk': 2},
              {'soru': 'Kahneman ve Tversky’nin ilk ortak makalesinin adı nedir?',
               'secenekler': ['“Heuristics and Biases in Judgment”',
                              '“Belief in the Law of Small Numbers”',
                              '“Prospect Theory: Decision Under Risk”',
                              '“The Hot Hand in Basketball Shooting”'],
               'dogru': 1,
               'aciklama': 'Makale “Küçük Sayılar Yasasına İnanç” adını taşıyordu.',
               'zorluk': 1},
              {'soru': 'O makaledeki tavsiyeye göre araştırmacılar ne yapmalı?',
               'secenekler': ['Sezgilerine güvenip deneyime göre örneklem büyüklüğü seçmeli',
                              'Küçük örneklemli sonuçları hiçbir zaman yayımlamamalı',
                              'Sadece büyük ve deneyimli ekiplerle araştırma yapmalı',
                              'İzlenim yerine mümkün olduğunca hesap kullanmalı'],
               'dogru': 3,
               'aciklama': 'Öneri: istatistiksel sezgilere uygun şüpheyle bakmak ve mümkün olduğunda izlenim oluşturmayı hesapla '
                           'değiştirmek.',
               'zorluk': 1},
              {'soru': '“300 yaşlıyla telefon anketinde %60 başkanı destekliyor” cümlesi hakkında yazarın vurguladığı nokta nedir?',
               'secenekler': ['Örneklem 150 ya da 3.000 olsa da özetimiz pek değişmez',
                              'İnsanlar telefon anketlerine genellikle hiç güvenmez',
                              'Yaşlıların siyasi görüşü anketlerle sağlıklı ölçülemez',
                              'Örneklem büyüklüğü cümlede okurun ilk dikkatini çeken unsurdur'],
               'dogru': 0,
               'aciklama': 'Profesyonel değilseniz 150 ile 3.000 kişilik örneğe pek farklı tepki vermezsiniz; insanlar örneklem '
                           'büyüklüğüne yeterince duyarlı değildir.',
               'zorluk': 1},
              {'soru': 'Kitaba göre şüphe ile kesinlik arasındaki ilişki nasıldır?',
               'secenekler': ['Sistem 1 doğası gereği şüphecidir, Sistem 2 ise kesinlik arar',
                              'İki sistem de şüpheyi kendiliğinden ve kolayca sürdürür',
                              'Sistem 2 şüphe edebilir ama bu kesinliğe kaymaktan zordur',
                              'Kesinlik hissi ancak büyük örneklemlerde ortaya çıkar'],
               'dogru': 2,
               'aciklama': 'Sistem 2 birbiriyle uyumsuz olasılıkları aynı anda tutabildiği için şüphe edebilir; ama şüpheyi sürdürmek '
                           'kesinliğe kaymaktan daha çok emek ister.',
               'zorluk': 2},
              {'soru': 'EEEKKK, KKKKKK ve EKEEKE bebek dizilerinin olasılıkları için doğru olan hangisi?',
               'secenekler': ['EKEEKE diğer iki diziden daha olasıdır',
                              'KKKKKK üçü arasında en düşük olasılıklıdır',
                              'EEEKKK ile EKEEKE eşit, KKKKKK daha düşüktür',
                              'Üç dizinin olasılığı da birbirine eşittir'],
               'dogru': 3,
               'aciklama': 'Doğumlar bağımsız ve E ile K yaklaşık eşit olası olduğu için altı doğumluk her dizi diğeri kadar olasıdır.',
               'zorluk': 1},
              {'soru': 'Yazara göre nedensellik varsaymanın evrimsel avantajını hangi örnek açıklar?',
               'secenekler': ['Ovada görünen aslanların sıklığındaki artışa tepki vermek',
                              'Mevsimlere göre avın göç yollarını dikkatle takip etmek',
                              'Yenilebilir bitkileri renklerinden ve kokularından tanımak',
                              'Kabile içinde liderin hareketlerini izleyip taklit etmek'],
               'dogru': 0,
               'aciklama': 'Aslanlar rastgele zamanlarda görünse bile, görünme sıklığında belirgin bir artış fark edip tepki vermek daha '
                           'güvenliydi.',
               'zorluk': 2},
              {'soru': 'İkinci Dünya Savaşı’nda Londra’ya düşen roketlerin haritasıyla ilgili sonuç neydi?',
               'secenekler': ['Boşluklar Alman casuslarının yaşadığı bölgeleri gösteriyordu',
                              'Harita eksik veriler yüzünden yanıltıcı çizilmişti',
                              'Roketler belirli hedeflere bilinçli yönlendirilmişti',
                              'İsabetlerin dağılımı tipik bir rastlantısal süreçti'],
               'dogru': 3,
               'aciklama': 'Feller’in aktardığı analiz, isabet dağılımının tipik bir rastlantısal süreç olduğunu ve aynı zamanda rastlantı '
                           'olmadığı izlenimi uyandırdığını gösterdi.',
               'zorluk': 1},
              {'soru': 'Yom Kippur Savaşı’nda Kahneman’ın iki filo hakkındaki tavsiyesi neydi?',
               'secenekler': ['Kayıp veren filonun eğitim programını yenilemek',
                              'İki filonun pilotlarını karıştırıp yeniden dağıtmak',
                              'Farkı şansa bağlayıp pilotlarla görüşmeleri durdurmak',
                              'Kayıpsız filonun taktiklerini tüm hava kuvvetlerine yaymak'],
               'dogru': 2,
               'aciklama': 'En olası açıklama şanstı; belirsiz bir sebebi rastgele aramak umutsuzdu ve pilotlara ek suçluluk yükü '
                           'bindirmemek gerekiyordu.',
               'zorluk': 2},
              {'soru': 'Gilovich, Vallone ve Tversky’nin basketbol araştırmasının sonucu neydi?',
               'secenekler': ['Sıcak el sadece serbest atışlarda vardır',
                              'Sıcak el yalnızca yıldız oyuncularda görülür',
                              'Atış dizileri rastlantısallık testlerini geçer',
                              'Sıcak el, ev sahibi takımlarda daha belirgindir'],
               'dogru': 2,
               'aciklama': 'Binlerce atış dizisinin analizi, profesyonel basketbolda ne saha atışında ne serbest atışta sıcak el '
                           'olmadığını gösterdi.',
               'zorluk': 2},
              {'soru': 'Pennsylvania’daki 1.662 okulluk araştırmada en iyi 50 okul içinde küçük okulların durumu neydi?',
               'secenekler': ['50 okulun 6’sı küçüktü; 4 kat fazla temsil',
                              '50 okulun 12’si küçüktü; 2 kat fazla temsil',
                              '50 okulun 4’ü küçüktü; 6 kat fazla temsil',
                              '50 okulun 25’i küçüktü; 3 kat fazla temsil'],
               'dogru': 0,
               'aciklama': 'En iyi 50 okulun 6’sı küçüktü; bu, 4 katlık bir fazla temsil anlamına geliyordu.',
               'zorluk': 3},
              {'soru': 'Gates Vakfı örneğinde temel hata neydi?',
               'secenekler': ['Küçük okulların öğretmen maaşları hesaba katılmamıştı',
                              'Büyük okulların verileri hiç toplanmamış, eksik kalmıştı',
                              'Yatırım tek bir eyalete fazlasıyla yoğunlaşmıştı',
                              'En kötü okulların da küçük olduğu gözden kaçmıştı'],
               'dogru': 3,
               'aciklama': 'Kötü okullar da ortalamadan küçüktü; küçük okullar daha iyi değil sadece daha değişkendi.',
               'zorluk': 2},
              {'soru': 'Yazara göre şans olaylarına getirilen nedensel açıklamalar için ne söylenebilir?',
               'secenekler': ['Çoğu zaman kısmen doğrudur',
                              'Büyük örneklemde doğru olur',
                              'Uzmanlar yaptığında doğrudur',
                              'Kaçınılmaz olarak yanlıştır'],
               'dogru': 3,
               'aciklama': 'Kitaptaki sonuç cümlesi: şans olaylarının nedensel açıklamaları kaçınılmaz olarak yanlıştır.',
               'zorluk': 1},
              {'soru': 'Küçük örneklemlere aşırı güven, kitapta hangi etkiyle yakından ilişkilendirilir?',
               'secenekler': ['Çapalama etkisi', 'Hale (halo) etkisi', 'Sahiplik etkisi', 'Seyirci etkisi'],
               'dogru': 1,
               'aciklama': 'Birkaç gözlemden çok şey çıkarılabileceğine inanmak, çok az tanıdığımız birini anladığımızı sanmamıza yol açan '
                           'hale etkisiyle yakından ilişkilidir.',
               'zorluk': 2},
              {'soru': 'Bölümün sonundaki örnek cümlelerden birine göre deney sonuçları neden gizli tutulmalı?',
               'secenekler': ['Erken sonuca varma baskısından korunmak için',
                              'Rakiplerin fikri çalmasını önlemek için',
                              'Katılımcıların davranışını etkilememek için',
                              'Sonuçları daha çarpıcı biçimde açıklamak için'],
               'dogru': 0,
               'aciklama': '“Yeterince büyük örneklem olana kadar sonuçları gizli tutacağım; yoksa erken sonuca varma baskısıyla '
                           'karşılaşırız.”',
               'zorluk': 1},
              {'soru': 'Kahneman’ın istatistikle ilgili kişisel itirafı neydi?',
               'secenekler': ['Üniversitede hiçbir zaman istatistik dersi almamış olması',
                              'İstatistik öğretiyordu ama örneklem sayısını hiç hesaplamamıştı',
                              'Örneklemlerini hep gereğinden büyük seçip yıllarca zaman kaybetmişti',
                              'Amos’un hesaplarını yıllarca hiç kontrol etmeden kullanmıştı'],
               'dogru': 1,
               'aciklama': 'Örneklem büyüklüğünü nasıl hesaplayacağını bilip öğrettiği hâlde, kendi deneylerinde gelenek ve sezgiye '
                           'güvenmişti.',
               'zorluk': 2}],
  'kartlar': [{'on': 'Küçük sayılar yasası (law of small numbers)',
               'arka': 'Büyük sayılar yasasının küçük örneklemlere de uygulandığını sanan sezgi; küçük örneklemlerin topluluğa çok '
                       'benzediğine inanmak.'},
              {'on': 'Böbrek kanseri örneği',
               'arka': '3.141 ABD ilçesi: en düşük ve en yüksek oranlar aynı tip kırsal, seyrek nüfuslu ilçelerde. Sebep: küçük nüfus.'},
              {'on': '4 bilyede “2-2” ile “4-0” oranı',
               'arka': '“2 kırmızı 2 beyaz”, “4 kırmızı” ya da “4 beyaz”dan yaklaşık 6 kat sık çıkar.'},
              {'on': 'Jack (4) ve Jill (7)', 'arka': 'Homojen örnek oranları %12,5 ve %1,56; Jack 8 kat daha sık uç sonuç görür.'},
              {'on': 'Artifact (yapay sonuç)', 'arka': 'Tamamen araştırma yönteminden (ör. örneklem büyüklüğü farkı) doğan gözlem.'},
              {'on': 'Aynı anlama gelen iki cümle',
               'arka': '“Büyük örneklemler daha kesindir” = “Küçük örneklemler daha sık uç sonuç üretir.”'},
              {'on': '%50 risk',
               'arka': 'Psikologların seçtiği küçük örneklemler, doğru hipotezleri doğrulayamama riskini %50’ye çıkarıyordu.'},
              {'on': 'Makalenin tavsiyesi', 'arka': 'İstatistiksel sezgilere şüpheyle bak; mümkün olduğunda izlenim yerine hesap kullan.'},
              {'on': 'Telefon anketi örneği',
               'arka': '300 yaşlı, %60 destek → özet: “yaşlılar başkanı destekliyor”. 150 ya da 3.000 olsa da özet değişmez.'},
              {'on': 'Mesajın iki bilgisi', 'arka': 'Hikâye ve hikâyenin kaynağı; dikkat hikâyeye gider, güvenilirlik geri planda kalır.'},
              {'on': 'Sistem 1 ve şüphe',
               'arka': 'Sistem 1 şüpheye yatkın değildir, belirsizliği bastırır; Sistem 2 şüphe edebilir ama bu zordur.'},
              {'on': 'Altı bebek dizisi', 'arka': 'EEEKKK, KKKKKK, EKEEKE eşit olasıdır; ama sadece sonuncusu rastlantısal görünür.'},
              {'on': 'Feller’in sözü', 'arka': '“Eğitimsiz göze rastlantı, düzenlilik ya da kümelenme eğilimi gibi görünür.”'},
              {'on': 'Londra roket bombardımanı',
               'arka': 'Haritadaki boşluklar casus şüphesi doğurdu; dağılım aslında tipik bir rastlantıydı.'},
              {'on': 'İki filo (1973)',
               'arka': 'Biri 4 uçak, diğeri 0 kaybetti. Kahneman: şans; soruşturmayı durdurun, pilotlara suç yüklemeyin.'},
              {'on': 'Sıcak el (hot hand)',
               'arka': 'Profesyonel basketbolda bulunamadı; isabet dizileri rastlantı testlerini geçiyor. Yaygın bir bilişsel yanılsama.'},
              {'on': 'Red Auerbach', 'arka': 'Boston Celtics koçu; sıcak el araştırmasına “Bu adam da kim? Umurumda değil” dedi.'},
              {'on': 'Gates Vakfı ve küçük okullar',
               'arka': '~1,7 milyar dolar; en iyi okullar küçüktü ama en kötüler de küçüktü. Küçük okul = daha değişken.'},
              {'on': 'Pennsylvania okulları', 'arka': '1.662 okul; en iyi 50’nin 6’sı küçük, yani 4 kat fazla temsil.'},
              {'on': 'Bölümün iki büyük dersi',
               'arka': '1) İçeriğe güvenilirlikten çok dikkat ederiz. 2) Şans olaylarına nedensel açıklama kaçınılmaz olarak yanlıştır.'},
              {'on': 'Konuşurken: yeni CEO', 'arka': '“Üç başarılı film var ama sıcak eli olduğunu söylemek için erken.”'},
              {'on': 'Konuşurken: yeni trader', 'arka': '“Serisinin şans olma olasılığını bir istatistikçiye sormadan ona dahi demem.”'},
              {'on': 'Konuşurken: gizli sonuçlar',
               'arka': '“Örneklem yeterince büyüyene kadar sonuçları gizli tutalım; yoksa erken sonuç baskısı gelir.”'},
              {'on': 'Konuşurken: küçük örneklem', 'arka': '“Gözlem sayısı çıkarım yapmak için çok az; küçük sayılar yasasına uymayalım.”'},
              {'on': 'Sonuca atlayan makine',
               'arka': 'Küçük sayılar yasasına inanıyormuş gibi davranır; gerçekliği olduğundan daha anlamlı gösterir.'}],
  'gorsel_sorular': []},
 {'id': 'dk22',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Çapalar',
  'alt': 'Masadaki her sayı tahminini çeker: çapalama etkisinin iki mekanizması, ölçümü ve savunması',
  'ozet': 'Kahneman, hileli bir çarkıfelekle başlayan deneylerden Alman hâkimlere kadar çapalama etkisini anlatıyor. Çapalama iki yoldan '
          'çalışır: Sistem 2’nin yetersiz ayarlaması ve Sistem 1’in hazırlama (priming) etkisi. Etki ölçülebilir, büyüktür ve uzmanları da '
          'kapsar; pazarlıkta ve kamu politikasında bilinçli olarak kullanılabilir.',
  'dersler': [{'baslik': 'Hileli çarkıfelek: anlamsız bir sayının gücü (Gandhi ve ev fiyatı)',
               'metin': 'Kahneman ve Amos, 0’dan 100’e kadar numaralı ama sadece 10 ya da 65’te duran bir çarkıfelek yaptırdılar. Oregon '
                        'Üniversitesi öğrencilerinden çarkın gösterdiği sayıyı yazmalarını, sonra iki soruyu cevaplamalarını istediler: BM '
                        'üyeleri arasında Afrika ülkelerinin yüzdesi bu sayıdan büyük mü küçük mü, ve en iyi tahmininiz nedir? Çarkın '
                        'hiçbir bilgi vermediği açıktı, ama katılımcılar onu görmezden gelemedi: 10’u görenlerin ortalama tahmini %25, '
                        '65’i görenlerinki %45 oldu. Bu, çapalama etkisidir: bilinmeyen bir nicelik için önce belirli bir değeri düşünen '
                        'insanların tahmini o sayıya yakın kalır. Yazara göre bu, deneysel psikolojinin en güvenilir ve sağlam '
                        'bulgularından biridir. Bu deney, çapalamanın saçmalığını ilk kez gösteren çalışmaydı ve Science makalelerinin en '
                        'bilinen bulgularından biri oldu. Etki her yerdedir: Gandhi öldüğünde 114 yaşından büyük müydü diye sorulursanız, '
                        'soru 35 yaşını andığındakinden çok daha yüksek bir tahmin yaparsınız. Bir evin istenen fiyatı da, etkisine '
                        'direnmeye kararlı olsanız bile, aynı evi daha değerli ya da daha değersiz gösterir. Kural: bir tahmin probleminde '
                        'olası çözüm olarak düşünmeniz istenen her sayı bir çapalama etkisi yaratır.',
               'noktalar': ['Çark sadece 10 veya 65’te duruyordu',
                            'Soru: BM’deki Afrika ülkelerinin yüzdesi',
                            'Ortalama tahminler: 10 → %25, 65 → %45',
                            'Çapalama: tahmin, önce düşünülen sayıya yakın kalır',
                            'Gandhi 114 mü 35 mi? Liste fiyatı yüksekse ev daha değerli görünür',
                            'Düşünülen her sayı potansiyel çapadır'],
               'gorseller': []},
              {'baslik': 'Mekanizma 1: ayarlama olarak çapalama (Sistem 2)',
               'metin': 'Amos “çapala ve ayarla” sezgisel yöntemini savunuyordu: bir sayıdan başlarsın, çok mu yüksek çok mu düşük diye '
                        'bakarsın ve tahminini çapadan zihnen “uzaklaştırarak” ayarlarsın. Ayarlama genellikle erken biter, çünkü insanlar '
                        'daha ileri gitmeleri gerektiğinden emin olmadıkları noktada dururlar. Bunun kanıtını yıllar sonra, Amos’la erken '
                        'kariyerlerinde çalışmış Eldar Shafir ve Tom Gilovich öğrencileriyle birlikte buldu; yazar onlara Amos’un '
                        '“entelektüel torunları” diyor. Kendiniz deneyin: cetvelsiz, sayfanın altından yukarı 2½ inçlik (yaklaşık 6,35 cm) '
                        'bir çizgi çizin; sonra başka bir sayfada yukarıdan başlayıp alttan 2½ inç kalana kadar aşağı çizin. Büyük '
                        'ihtimalle ilk çizgi daha kısa olur, çünkü belirsizlik bölgesinin başladığınız taraftaki kenarında durursunuz.',
               'noktalar': ['Çapala ve ayarla: çapadan başla, yönünü belirle, uzaklaş',
                            'Ayarlama erken biter: emin olmadığın yerde durursun',
                            'Kanıt: Shafir ve Gilovich (Amos’un “entelektüel torunları”)',
                            '2½ inçlik çizgi deneyi: başladığın kenarda durursun'],
               'gorseller': []},
              {'baslik': 'Yetersiz ayarlama: otoyol çıkışı, yüksek müzik, Everest',
               'metin': 'Robyn Le Boeuf ve Shafir bu mekanizmanın günlük hayattaki örneklerini buldular. Otoyoldan şehir içine çıkınca, '
                        'özellikle yanınızdakiyle sohbet ediyorsanız, fazla hızlı gitmeniz yetersiz ayarlamadır. Çok yüksek sesle müzik '
                        'dinleyen iyi niyetli bir genç, ebeveyninin “makul bir ses” isteği üzerine sesi kısar ama yüksek çapadan yeterince '
                        'uzaklaşamaz ve gerçek uzlaşma çabasının görmezden gelindiğini hisseder. Sürücü de genç de bilerek aşağı ayarlar, '
                        'ikisi de yeterince ayarlayamaz. George Washington ne zaman başkan oldu ya da Everest’in tepesinde su kaç derecede '
                        'kaynar diye düşündüğünüzde de önce bir çapa gelir: 1776’dan sonra ve 100°C’nin altında. Doğru yönü bilirsiniz, '
                        'çapadan uzaklaşmak için gerekçe bulursunuz ve daha ileri gitmekten emin olmadığınız noktada, yani belirsizlik '
                        'bölgesinin yakın kenarında durursunuz.',
               'noktalar': ['Otoyoldan çıkınca fazla hızlı sürmek (sohbet ederken daha çok)',
                            'Sesi kısan genç: yüksek çapadan yeterince inemez',
                            'Washington: 1776’dan sonra; Everest: 100°C’nin altı',
                            'Belirsizlik bölgesinin yakın kenarında durulur'],
               'gorseller': []},
              {'baslik': 'Kafa sallamak, rakam ezberlemek, hafif sarhoşluk',
               'metin': 'Nick Epley ve Tom Gilovich ayarlamanın çapadan uzaklaşmak için bilinçli gerekçe arama çabası olduğunu '
                        'gösterdiler. Çapayı duyunca reddeder gibi başını iki yana sallaması istenen kişiler çapadan daha çok uzaklaştı; '
                        'başını onaylar gibi sallayanlarda çapalama güçlendi. Ayarlamanın emek isteyen bir işlem olduğunu da doğruladılar: '
                        'zihinsel kaynakları tükenmiş insanlar, örneğin hafızaları rakamlarla yüklü olanlar ya da hafif sarhoş olanlar, '
                        'daha az ayarlıyor yani çapaya daha yakın kalıyordu. Yazarın özeti: yetersiz ayarlama, zayıf ya da tembel bir '
                        'Sistem 2’nin başarısızlığıdır. Böylece Amos en azından belirli bir yönde bilinçli ayarlama içeren çapalama '
                        'vakalarında haklı çıktı.',
               'noktalar': ['Başını “hayır” diye sallayan çapadan daha çok uzaklaşır',
                            'Başını “evet” diye sallayan çapaya daha çok yapışır',
                            'Rakam yükü veya hafif sarhoşluk → daha az ayarlama',
                            'Yetersiz ayarlama = zayıf/tembel Sistem 2'],
               'gorseller': []},
              {'baslik': 'Mekanizma 2: hazırlama (priming) olarak çapalama (Sistem 1)',
               'metin': 'Kahneman ayarlamanın bilinçli bir etkinlik olduğunu, oysa çoğu çapalama vakasında buna karşılık gelen bir öznel '
                        'deneyim olmadığını düşünüyordu. “Gandhi öldüğünde 144 yaşından büyük müydü küçük mü?” sorusundan sonra '
                        'tahmininizi 144’ten aşağı ayarlayarak yapmadınız, ama bu saçma yüksek sayı yine de tahmininizi etkiledi. Yazarın '
                        'sezgisi çapalamanın bir telkin (suggestion) olduğuydu: “Sol bacağınızda hafif bir uyuşma hissediyor musunuz?” '
                        'sorusu hep birkaç kişinin bacağının tuhaf hissettiğini söylemesine yol açar. Amos haklı olarak telkini de '
                        'açıklayamadığımız için bunun pek bir şey açıklamadığını söyledi. Bugün bilmece çözülmüştür: telkin, uyumlu '
                        'kanıtları seçici olarak çağıran bir hazırlama etkisidir. Gandhi’nin 144 yıl yaşadığına bir an bile inanmadınız, '
                        'ama çağrışım makineniz çok yaşlı bir insan izlenimi üretti. Sistem 1 cümleleri doğru kılmaya çalışarak anlar ve '
                        'çapanın gerçek sayı olduğu bir dünya kurmaya çalışır; bu, kitabın ilk kısmındaki çağrışımsal tutarlılığın bir '
                        'görünümüdür.',
               'noktalar': ['Çoğu çapalamada bilinçli ayarlama deneyimi yoktur',
                            'Telkin: bir şeyi sadece akla getirerek hissettirmek (sol bacak uyuşması)',
                            'Telkin = uyumlu kanıtları seçici çağıran hazırlama etkisi',
                            'Sistem 1 çapanın doğru olduğu bir dünya kurar',
                            'İkisi de haklıydı: bir mekanizma Sistem 2’de, biri Sistem 1’de'],
               'gorseller': []},
              {'baslik': 'Mussweiler ve Strack: yaz kelimeleri, kış kelimeleri, Mercedes ve Volkswagen',
               'metin': 'Alman psikologlar Thomas Mussweiler ve Fritz Strack çağrışımsal tutarlılığın çapalamadaki rolünü en ikna edici '
                        'biçimde gösterdiler. Katılımcılara Almanya’nın yıllık ortalama sıcaklığının 20°C’den (68°F) ya da 5°C’den (40°F) '
                        'yüksek mi düşük mü olduğu soruldu. Ardından kısa süre gösterilen kelimeleri tanımaları istendi. Yüksek çapa '
                        '“güneş”, “plaj” gibi yaz kelimelerini, düşük çapa “don”, “kayak” gibi kış kelimelerini tanımayı kolaylaştırdı. '
                        'Yüksek ve düşük sayılar hafızada farklı fikir kümelerini harekete geçirir, tahminler de bu yanlı fikir '
                        'örneklerinden beslendiği için yanlı olur. Alman arabalarının ortalama fiyatı sorulduğunda da yüksek çapa lüks '
                        'markaları (Mercedes, Audi), düşük çapa kitlesel markaları (Volkswagen) hazırladı. Telkin ve çapalama Sistem 1’in '
                        'aynı otomatik işlemiyle açıklanır.',
               'noktalar': ['Almanya sıcaklığı: 20°C mi 5°C mi?',
                            'Yüksek çapa → yaz kelimeleri (güneş, plaj) daha kolay tanınır',
                            'Düşük çapa → kış kelimeleri (don, kayak)',
                            'Araba fiyatı: yüksek çapa Mercedes/Audi, düşük çapa Volkswagen',
                            'Sayılar hafızada farklı fikirleri seçici olarak harekete geçirir'],
               'gorseller': []},
              {'baslik': 'Çapalama endeksi: sekoya ağacı ve emlakçılar',
               'metin': 'Çapalama, ölçülebilen nadir psikolojik etkilerden biridir. San Francisco Exploratorium ziyaretçilerine en uzun '
                        'sekoya ağacının 1.200 feet’ten uzun mu kısa mı olduğu soruldu; diğer gruba düşük çapa olarak 180 feet verildi. '
                        'Çapalar arasındaki fark 1.020 feet’ti. Ortalama tahminler 844 ve 282 feet oldu; fark 562 feet. Çapalama endeksi '
                        'bu iki farkın oranıdır: 562/1.020 = %55. Çapayı köle gibi benimseyenler için endeks %100, onu tamamen görmezden '
                        'gelenler için sıfır olur; %55 tipik bir değerdir. Gerçek dünyada da güçlüdür: satıştaki bir evi gezen ve istenen '
                        'fiyatı içeren ayrıntılı bir dosya okuyan emlakçıların yarısı fiyatın çok üstünde, yarısı çok altında bir rakam '
                        'gördü. Emlakçılar istenen fiyatı dikkate almadıklarını gururla söylediler ama çapalama etkisi %41’di. Gayrimenkul '
                        'deneyimi olmayan işletme öğrencilerinde endeks %48’di. Tek fark, öğrencilerin etkilendiklerini kabul etmesi, '
                        'profesyonellerin inkâr etmesiydi.',
               'noktalar': ['Sekoya: çapalar 1.200 ve 180 feet (fark 1.020)',
                            'Tahminler 844 ve 282 feet (fark 562) → endeks %55',
                            'Endeks %100 = çapayı aynen almak; %0 = tamamen yok saymak',
                            'Emlakçılar %41, işletme öğrencileri %48',
                            'Profesyoneller etkiyi inkâr etti, öğrenciler kabul etti'],
               'gorseller': []},
              {'baslik': 'Paradaki çapalar: deniz kuşları, Marsilya, “hemen al” fiyatı',
               'metin': 'Exploratorium ziyaretçilerine petrol tankerlerinin Pasifik’teki çevre zararı anlatıldı ve “50.000 kıyı deniz '
                        'kuşunu küçük petrol sızıntılarından kurtarmak” için yıllık ne kadar bağış yapacakları soruldu. Bu soru yoğunluk '
                        'eşleştirmesi (intensity matching) ister: duygunun şiddetine denk düşen dolar miktarını bulmak. Çapa verilmeyenler '
                        'ortalama 64 dolar dedi. “5 dolar öder miydiniz?” diye çapalananlar ortalama 20 dolar, oldukça abartılı 400 '
                        'dolarla çapalananlar 143 dolar söyledi. Yüksek ve düşük çapa grupları arasındaki fark 123 dolardı; etki %30’un '
                        'üzerindeydi, yani ilk talebi 100 dolar artırmak ortalama bağış isteğinde 30 dolar getiriyordu. Yoğun kirliliğe '
                        'maruz Marsilya bölgesinde, daha temiz bir bölgede yaşamak için kabul edilecek yaşam maliyeti artışı sorulduğunda '
                        'etki %50’nin üzerindeydi. Aynı ürünün farklı “hemen al” fiyatlarıyla satıldığı çevrimiçi ticarette ve sanat '
                        'müzayedelerindeki “tahmini değer”de de çapalama görülür; tahmini değer ilk teklifi etkiler.',
               'noktalar': ['Çapasız: 64$; 5$ çapa: 20$; 400$ çapa: 143$',
                            'Fark 123$; etki %30’un üzerinde (100$ → 30$)',
                            'Yoğunluk eşleştirmesi: duyguya denk düşen tutarı bulmak',
                            'Marsilya kirlilik çalışması: etki %50’nin üzerinde',
                            '“Hemen al” fiyatları ve müzayede tahmini değeri de çapadır'],
               'gorseller': []},
              {'baslik': 'Rastgele çapalar da işe yarar: zar atan hâkimler',
               'metin': 'Bazen çapaya tutunmak makul görünebilir: Kaliforniya ağaçları hakkında hiçbir şey bilmiyorsanız, 1.200 feet '
                        'sorusunu gerçeği bilen birinin hazırladığını düşünüp sayıyı ipucu sayabilirsiniz. Ama çapalama araştırmasının '
                        'temel bulgusu, açıkça rastgele olan çapaların bilgi taşıyabilecek çapalar kadar etkili olabildiğidir. '
                        'Çarkıfelekli BM deneyinde endeks %44’tü. Sosyal güvenlik numarasının son haneleri çapa olarak kullanıldığında da '
                        '(ör. şehirdeki doktor sayısını tahmin ederken) benzer büyüklükte etkiler görüldü. Daha rahatsız edici bir '
                        'deneyde, ortalama on beş yıldan fazla deneyimi olan Alman hâkimler mağazadan hırsızlık yapan bir kadının '
                        'dosyasını okudu, sonra hep 3 ya da 9 gelecek şekilde hileli zarlar attı. Zarı 9 gelenler ortalama 8 ay, 3 '
                        'gelenler 5 ay hapis verdi; çapalama etkisi %50’ydi. Sonuç açık: çapalar, insanlar onları bilgilendirici sandığı '
                        'için etkili değildir.',
               'noktalar': ['Bilgi taşıyabilecek çapa “saman çöpü” olabilir ama şart değil',
                            'Çarkıfelek deneyi: endeks %44',
                            'Sosyal güvenlik numarası son haneleri de çapa olur',
                            'Hâkimler (15+ yıl): zar 9 → 8 ay, zar 3 → 5 ay; etki %50',
                            'Çapalar bilgi sanıldıkları için değil, otomatik olarak etkiler'],
               'gorseller': []},
              {'baslik': 'Çapanın kullanımı ve kötüye kullanımı: çorba kutuları ve pazarlık',
               'metin': 'Iowa’nın Sioux City kentinde süpermarket müşterileri Campbell çorbasında yaklaşık %10 indirimle karşılaştı. Bazı '
                        'günler rafta “kişi başı en fazla 12”, bazı günler “sınır yok” yazıyordu. Sınır varken müşteriler ortalama 7 kutu '
                        'aldı; bu, sınır yokken aldıklarının iki katıydı. Tek açıklama çapalama değildir; sınır, ürünün kapış kapış '
                        'gittiğini ve stok yapmak gerektiğini de ima eder. Ama 12 sayısının olası bir alım miktarı olarak anılması, rulet '
                        'çarkından çıkmış olsa bile çapalama yaratırdı. Aynı strateji ev pazarlığında satıcının liste fiyatını koyarak ilk '
                        'hamleyi yapmasında görülür; fiyatın tek konu olduğu pazarlıklarda ilk hamle avantajdır. Kahneman’ın müzakere '
                        'öğrencilerine tavsiyesi: karşı taraf fahiş bir teklif yaparsa aynı derecede fahiş bir karşı teklifle cevap '
                        'vermeyin; aradaki uçurum sonra kapanmaz. Bunun yerine tepki gösterin, masadan kalkın ya da kalkmakla tehdit edin '
                        've o rakam masadayken müzakereye devam etmeyeceğinizi hem kendinize hem karşı tarafa netleştirin.',
               'noktalar': ['Keyfi tayınlama: “en fazla 12” → ortalama 7 kutu (iki kat)',
                            'Sınırın bir de “ürün tükeniyor” aciliyeti etkisi var',
                            'Tek konulu pazarlıkta ilk hamle avantajdır',
                            'Fahiş teklife fahiş karşı teklifle cevap verme',
                            'Tepki göster / masadan kalk; o rakamla devam etmeyeceğini netleştir'],
               'gorseller': []},
              {'baslik': 'Çapaya karşı savunma ve tazminat tavanı paradoksu',
               'metin': 'Adam Galinsky ve Thomas Mussweiler müzakerede çapaya direnmenin daha incelikli yollarını önerdi: dikkatini '
                        'odaklayıp hafızanda çapaya karşı argümanlar aramak. Sistem 2’yi harekete geçirme talimatı işe yaradı. Örneğin '
                        'ikinci hamleyi yapan taraf, rakibin kabul edeceği asgari teklife ya da anlaşma olmazsa rakibin katlanacağı '
                        'maliyetlere odaklandığında çapalama azaldı ya da yok oldu. Genel olarak bilerek “tersini düşünmek”, bu etkiyi '
                        'doğuran yanlı düşünce toplamayı etkisizleştirdiği için iyi bir savunma olabilir. Kamu politikası örneği: '
                        'hastaneler ve kimya şirketleri gibi sık dava edilen işletmeler kişisel yaralanma tazminatlarına tavan konmasını '
                        'ister. Ama tazminatlara 1 milyon dolarlık tavan konduğunu düşünün: daha büyük tazminatlar ortadan kalkar, fakat '
                        'çapa aksi hâlde çok daha küçük olacak birçok tazminatı yukarı çeker. Yazara göre bu kural büyük olasılıkla ciddi '
                        'kusurlulara ve büyük firmalara küçüklerden çok daha fazla yarar sağlar.',
               'noktalar': ['Çapaya karşı argüman ara: Sistem 2’yi devreye sok',
                            'Karşı tarafın kabul edeceği asgari teklife odaklan',
                            'Anlaşmazlığın karşı tarafa maliyetine odaklan',
                            '“Tersini düşünmek” iyi bir savunmadır',
                            '1 milyon $ tavan: küçük tazminatları yukarı çekebilir'],
               'gorseller': []},
              {'baslik': 'Çapalama ve iki sistem; “Çapalar üzerine konuşurken”',
               'metin': 'Çapalama, sonunda Sistem 2’nin tamamladığı yargı ve seçim görevlerinde incelenir. Ama Sistem 2, Sistem 1’in '
                        'otomatik ve istemsiz biçimde hafızadan getirdiği verilerle çalışır; bu yüzden bazı bilgileri getirmeyi '
                        'kolaylaştıran çapaların etkisine açıktır, üstelik bu etki üzerinde ne kontrolü ne bilgisi vardır. Saçma çapalara '
                        '(Gandhi 144) maruz kalanlar etkilenmediklerini kendinden emin biçimde söyler ve yanılırlar. WYSIATI gereği, '
                        'yaralı bir dağcının kahramanca kurtarılması hikâyesi haber de olsa film özeti de olsa çağrışım hafızasına benzer '
                        'etki yapar; rastgele çapa bunun uç örneğidir. Hazırlama araştırmalarının ana dersi de buydu: düşünce ve '
                        'davranışlarımız anlık çevreden bildiğimizden çok daha fazla etkilenir. Pek çok insan bu sonuçlara inanmaz, çünkü '
                        'öznel deneyime uymaz; bazıları da özerklik ve irade duygusunu tehdit ettiği için rahatsız olur: alakasız bir '
                        'bilgisayardaki ekran koruyucunun içeriği, farkında olmadan yabancılara yardım etme isteğinizi etkileyebiliyorsa '
                        'ne kadar özgürsünüz? Çapalama da benzer biçimde tehdit edicidir. Çapayı her zaman fark edersiniz ama onun '
                        'düşüncenizi nasıl yönlendirdiğini bilemezsiniz, çünkü çapa farklı olsaydı nasıl düşüneceğinizi hayal edemezsiniz. '
                        'Yazarın tavsiyesi: masadaki her sayının sizi çapaladığını varsayın ve risk yüksekse Sistem 2’yi seferber edin. '
                        'Bölüm sonu cümleleri: satın alacağımız firmanın gelir beklentisini kenara koyalım; planlar en iyi senaryodur, '
                        'planın nasıl ters gidebileceğini düşünmek çapadan kurtarır; müzakerede amacımız onları bu sayıya çapalamak; '
                        'davalı avukatları gülünç derecede düşük bir tazminat rakamı anarak hâkimi buna çapaladı.',
               'noktalar': ['Sistem 2, Sistem 1’in getirdiği verilerle çalışır; etkiyi göremez',
                            'Çapayı görürüz ama yönlendirmesini göremeyiz',
                            'Masadaki her sayı seni çapaladı say; risk yüksekse Sistem 2’yi çağır',
                            '“Hedef şirketin gelir planını kenara koyalım”',
                            '“Planlar en iyi senaryodur; nasıl ters gidebileceğini düşünelim”'],
               'gorseller': []}],
  'puf': ['Bir şirketin kendi gelir projeksiyonunu ya da iş planını okumadan önce kendi tahminini yaz; sonra karşılaştır.',
          'Analist hedef fiyatı, halka arz fiyat aralığı veya “eski zirve” gibi sayıların seni çapaladığını varsay ve bağımsız bir '
          'değerleme yap.',
          'Pazarlıkta fiyat tek konuysa ilk teklifi sen yap; ilk rakam masadaki çapa olur.',
          'Karşı taraf fahiş bir rakamla açarsa fahiş bir karşı teklif verme; o rakamla görüşmeye devam etmeyeceğini net biçimde söyle.',
          'Çapaya karşı “tersini düşün”: rakamın neden yanlış olabileceğine dair gerekçeleri bilinçli olarak sırala.',
          'Müzakerede karşı tarafın kabul edeceği asgari teklife ve anlaşma olmazsa onun katlanacağı maliyetlere odaklan.',
          'Plan ve bütçeleri en iyi senaryo kabul et; tahmin yaparken planın nasıl ters gidebileceğini ayrıca düşün.',
          'Yorgunken, aklın başka işle meşgulken ya da hafif alkollüyken önemli rakam kararları verme; ayarlama zayıflar.',
          '“Kişi başı en fazla X adet” gibi sınırlar gördüğünde alacağın miktarı önceden belirle.',
          'İndirimli fiyatı değerlendirirken “eski fiyat”ı değil, ürünün sana gerçek değerini sor.',
          'Bir sayıyı reddediyorsan bunu içinden de net yap; araştırmaya göre “hayır” tavrı çapadan uzaklaşmayı artırıyor.',
          'Önemli kararlarda “bu sayı hiç söylenmeseydi ne derdim?” sorusunu yazılı olarak cevapla.',
          'Uzman olmak seni korumaz: emlakçılar etkiyi inkâr etti ama %41 çapalandı; kendine de aynı şüpheyle bak.'],
  'senaryolar': [{'durum': 'Bir şirketi satın almayı değerlendiriyorsunuz. Hedef şirket, gelecek üç yıl için çok iddialı bir gelir planı '
                           'göndermiş ve ekibiniz değerlemeyi doğrudan bu rakamlardan başlatmak istiyor.',
                  'soru': 'Bölümdeki tavsiyeye en uygun yaklaşım hangisi?',
                  'secenekler': ['Planı temel alıp sadece küçük bir iskonto uygulamak',
                                 'Plandaki rakamları kenara koyup bağımsız tahmin yapmak',
                                 'Planı daha da yükselterek rekabette rakiplerin önüne geçmek',
                                 'Planın rakamlarını sektör ortalamasıyla birleştirip ortalamak'],
                  'dogru': 1,
                  'aciklama': 'Bölüm sonundaki cümle: hedef şirketin beklediği gelir rakamı düşüncemizi etkilememeli, kenara koyalım. '
                              'Küçük bir iskonto uygulamak yetersiz ayarlamanın tam örneğidir.'},
                 {'durum': 'Bir pazarda satıcı, değeri yaklaşık 2.000 TL olduğunu düşündüğünüz bir halı için 15.000 TL istiyor.',
                  'soru': 'Kahneman’ın müzakere öğrencilerine verdiği tavsiyeye göre ne yapmalısınız?',
                  'secenekler': ['Aynı derecede uç bir rakamla, örneğin 500 TL ile karşılık vermek',
                                 '15.000’den başlayıp yavaş yavaş inmesi için pazarlık etmek',
                                 'Bu rakamla görüşmeyeceğinizi net söyleyip gerekirse kalkmak',
                                 'İki rakamın ortası olan 7.750 TL’yi hemen teklif etmek'],
                  'dogru': 2,
                  'aciklama': 'Fahiş teklife fahiş karşı teklif aradaki uçurumu kapanmaz hale getirir. Yazar tepki göstermeyi, kalkmayı ya '
                              'da kalkmakla tehdit etmeyi ve o rakam masadayken devam etmeyeceğinizi netleştirmeyi öneriyor. Ortayı bulmak '
                              'da çapaya teslim olmaktır.'},
                 {'durum': 'Bir yatırımcı, aylar önce 120 TL’den aldığı hissenin bugün 60 TL olduğunu, “en azından 120’ye dönünce satarım” '
                           'diyerek bekliyor.',
                  'soru': 'Bölüm açısından buradaki sorun ne?',
                  'secenekler': ['Alış fiyatı, değer hakkındaki yargıyı çapalıyor',
                                 'Hisse mutlaka 120 TL’ye dönecektir, beklemesi doğru',
                                 'Satış kararı tamamen şirketin temettüsüne bağlıdır',
                                 'Uzun vadeli yatırımcı fiyatı hiç takip etmemelidir'],
                  'dogru': 0,
                  'aciklama': 'Masadaki her sayı bir çapadır; alış fiyatı da şirketin bugünkü değerine dair tahmini kendine çeker. Bölümün '
                              'tavsiyesi bu sayının etkilediğini varsayıp yargıyı bağımsız yeniden kurmaktır.'},
                 {'durum': 'Bir arkadaşın kirada oturduğu evi satın almak istiyor. Ev sahibi “Bu sitede evler 9 milyondan aşağı gitmiyor” '
                           'diyerek konuşmayı açtı. Arkadaşın ikinci hamleyi yapacak.',
                  'soru': 'Galinsky ve Mussweiler’in önerisine en yakın strateji hangisi?',
                  'secenekler': ['Ev sahibinin söylediği rakama hemen yakın bir teklif vermek',
                                 'Satışın olmamasının ev sahibine maliyetine odaklanmak',
                                 'Rakamı duymamış gibi yapıp konuyu tamamen değiştirmek',
                                 'Komşulara sorup aynı rakamı onaylatmaya çalışmak'],
                  'dogru': 1,
                  'aciklama': 'Araştırmaya göre ikinci hamleyi yapan taraf, rakibin kabul edeceği asgari teklife ya da anlaşma olmamasının '
                              'rakibe maliyetine odaklanınca çapalama azalıyor veya yok oluyor.'},
                 {'durum': 'Proje ekibi, yönetime sunulacak tamamlanma tahminini hazırlarken başlangıçtaki iyimser planı baz alıp “biraz '
                           'pay ekleyelim” diyor.',
                  'soru': 'Bölümdeki “konuşurken” cümlelerinden hangisi bu duruma uyar?',
                  'secenekler': ['“Planı aşabilmek için ekibe şimdiden daha fazla baskı yapalım.”',
                                 '“Plan tutarsa prim verelim, tutmazsa da ceza keselim.”',
                                 '“Planı açıklamadan önce rakiplerin hamlesini bekleyelim.”',
                                 '“Planlar en iyi senaryodur; ters gidebilecekleri düşünelim.”'],
                  'dogru': 3,
                  'aciklama': 'Kitaptaki cümle: Planlar en iyi senaryolardır; gerçek sonuçları tahmin ederken planlara çapalanmayalım; '
                              'planın nasıl ters gidebileceğini düşünmek bunun bir yoludur.'},
                 {'durum': 'Bir e-ticaret sitesi aynı kulaklığı bir hafta “hemen al: 4.000 TL, şimdi 2.500 TL”, ertesi hafta sadece “2.500 '
                           'TL” diye sunuyor.',
                  'soru': 'Bölüme göre ilk sunumun etkisini en iyi ne açıklar?',
                  'secenekler': ['4.000 TL, ürünün değeri hakkındaki tahmini yukarı çeker',
                                 'Müşteriler indirimli ürünleri neredeyse her zaman kalitesiz bulur',
                                 'Fiyat gösterimi yalnızca deneyimsiz müşterileri etkiler',
                                 'Yüksek rakam görülünce müşteri satın almaktan vazgeçer'],
                  'dogru': 0,
                  'aciklama': 'Kitap çevrimiçi ticarette farklı “hemen al” fiyatlarının çapa etkisi yarattığını söylüyor. Uzmanların da '
                              'etkilendiğini emlakçı deneyi gösterir.'},
                 {'durum': 'Bir hukuk bürosunda çalışıyorsunuz. Karşı tarafın avukatları duruşmada önemsiz bir emsale atıfla gülünç '
                           'derecede düşük bir tazminat rakamı andılar ve hâkimin kararı bu rakama yakın çıktı.',
                  'soru': 'Bu olayı bölümle en iyi hangi ifade açıklar?',
                  'secenekler': ['Hâkim emsali hukuken bağlayıcı bulduğu için uydu',
                                 'Düşük rakam ciddiye alınmasa bile hâkimi çapaladı',
                                 'Hâkimler deneyimli olduğu için bu etki rastlantıdır',
                                 'Rakam bilgilendirici olduğu için hâkim onu kullandı'],
                  'dogru': 1,
                  'aciklama': 'Bölüm sonundaki örnek cümle tam olarak budur. Alman hâkimlerin zar deneyi, deneyimin rastgele çapalara '
                              'karşı korumadığını gösterir; çapalar bilgilendirici sanıldıkları için etkili değildir.'},
                 {'durum': 'Bir hayır kurumu bağış formuna seçenek olarak “100 TL / 250 TL / 500 TL / Diğer” yazıyor. Siz önceden 50 TL '
                           'vermeyi düşünüyordunuz.',
                  'soru': 'Bölümdeki deneylere göre ne olması beklenir?',
                  'secenekler': ['Seçenekler kararınızı hiç etkilemez, çünkü niyetiniz belliydi',
                                 'Formdaki rakamlar, bağış niyetinizi yukarı doğru çekebilir',
                                 'Yüksek rakamlar bağış yapma isteğinizi tamamen yok eder',
                                 'Sadece çevre konularındaki bağışlarda böyle bir etki olur'],
                  'dogru': 1,
                  'aciklama': 'Deniz kuşu deneyinde 5 dolarlık çapa ortalamayı 20 dolara indirdi, 400 dolarlık çapa 143 dolara çıkardı. '
                              'Bağış isteği tutarlar çapalara çok duyarlıdır.'}],
  'sorular': [{'soru': 'Hileli çarkıfelek deneyinde çark hangi sayılarda duruyordu?',
               'secenekler': ['5 ve 50', '10 ve 65', '20 ve 80', '15 ve 100'],
               'dogru': 1,
               'aciklama': 'Çark 0-100 arası numaralıydı ama sadece 10 ya da 65’te duracak şekilde yapılmıştı.',
               'zorluk': 1},
              {'soru': 'Çarkıfelek deneyinde 10 ve 65 görenlerin BM’deki Afrika ülkeleri oranı için ortalama tahminleri neydi?',
               'secenekler': ['%15 ve %55', '%20 ve %50', '%25 ve %45', '%30 ve %40'],
               'dogru': 2,
               'aciklama': '10’u görenler ortalama %25, 65’i görenler %45 tahmin etti.',
               'zorluk': 2},
              {'soru': 'Kitaba göre çapalamanın iki mekanizması hangileridir?',
               'secenekler': ['Sistem 1’de bilinçli ayarlama, Sistem 2’de hazırlama',
                              'İkisi de Sistem 2’de: ayarlama ve bilinçli hesaplama',
                              'Sistem 2’de ayarlama, Sistem 1’de hazırlama etkisi',
                              'İkisi de Sistem 1’de: telkin ve anlık duygu tepkisi'],
               'dogru': 2,
               'aciklama': 'Bilinçli ayarlama Sistem 2’nin, hazırlama (priming) yoluyla çapalama Sistem 1’in işidir. Amos da Kahneman da '
                           'haklı çıktı.',
               'zorluk': 2},
              {'soru': 'Yetersiz ayarlamada insanlar neden erken durur?',
               'secenekler': ['Daha ileri gitmeleri gerektiğinden artık emin olmadıkları için',
                              'Doğru cevabı bildikleri hâlde açıkça söylemekten çekindikleri için',
                              'Çapanın doğru olduğuna bilinçli olarak inandıkları için',
                              'Ayarlamanın yönünü hiçbir zaman kestiremedikleri için'],
               'dogru': 0,
               'aciklama': 'Ayarlama, belirsizlik bölgesinin yakın kenarında, daha ileri gitmekten emin olunmayan noktada biter.',
               'zorluk': 2},
              {'soru': '2½ inçlik çizgi alıştırmasında genellikle ne olur?',
               'secenekler': ['Yukarıdan aşağı çizilen çizgi daha kısa kalır',
                              'Aşağıdan yukarı çizilen çizgi daha kısa olur',
                              'İki çizgi de neredeyse tam olarak 2½ inç çıkar',
                              'İki çizgi de belirgin şekilde uzun çıkar'],
               'dogru': 1,
               'aciklama': 'Sayfanın altından başlayınca belirsizlik bölgesinin alt kenarında, üstten başlayınca üst kenarında durursunuz; '
                           'bu yüzden ilk tahmin genellikle daha kısadır.',
               'zorluk': 2},
              {'soru': 'Epley ve Gilovich’in deneyinde çapayı duyunca başını onaylar gibi sallayanlarda ne oldu?',
               'secenekler': ['Çapadan çok daha fazla uzaklaştılar',
                              'Çapalama etkisi tamamen ortadan kalktı',
                              'Tahminleri rastgele dağılmaya başladı',
                              'Çapalama etkisi daha da güçlendi'],
               'dogru': 3,
               'aciklama': 'Başını “evet” der gibi sallayanlarda çapalama arttı; “hayır” der gibi sallayanlar çapadan daha çok uzaklaştı.',
               'zorluk': 2},
              {'soru': 'Hangi durumda insanlar daha az ayarlama yapar (çapaya daha yakın kalır)?',
               'secenekler': ['Hafızaları rakam dizileriyle yüklüyken',
                              'Konunun gerçek uzmanı olduklarında',
                              'Çapanın rastgele olduğunu bildiklerinde',
                              'Para ödülü vaat edildiği zamanlarda'],
               'dogru': 0,
               'aciklama': 'Zihinsel kaynakları tükenmiş olanlar (rakam yükü, hafif sarhoşluk) daha az ayarlar; yetersiz ayarlama zayıf ya '
                           'da tembel Sistem 2’nin başarısızlığıdır.',
               'zorluk': 2},
              {'soru': 'Mussweiler ve Strack’ın deneyinde yüksek sıcaklık çapası (20°C) ne yaptı?',
               'secenekler': ['Kış kelimelerini tanımayı kolaylaştırdı',
                              'Sadece tahmini etkiledi, kelimeleri etkilemedi',
                              'Kelime tanıma hızını genel olarak düşürdü',
                              'Yaz kelimelerini tanımayı kolaylaştırdı'],
               'dogru': 3,
               'aciklama': 'Yüksek çapa güneş, plaj gibi yaz kelimelerini; düşük çapa don, kayak gibi kış kelimelerini tanımayı '
                           'kolaylaştırdı.',
               'zorluk': 1},
              {'soru': 'Kahneman’ın çapalama için ilk sezgisi hangi kavramdı?',
               'secenekler': ['Kayıptan kaçınma etkisi', 'Telkin (suggestion)', 'Bilişsel uyumsuzluk', 'Sosyal kanıt etkisi'],
               'dogru': 1,
               'aciklama': 'Yazar çapalamanın bir telkin örneği olduğunu sezmişti; bugün telkinin uyumlu kanıtları seçici olarak çağıran '
                           'bir hazırlama etkisi olduğu biliniyor.',
               'zorluk': 1},
              {'soru': 'Sekoya deneyinde çapalama endeksi nasıl hesaplandı?',
               'secenekler': ['562 / 1.020 = %55', '282 / 180 = %157', '844 / 1.200 = %70', '1.020 / 1.380 = %74'],
               'dogru': 0,
               'aciklama': 'Tahminler arası fark (844−282=562) çapalar arası farka (1.200−180=1.020) bölünür: %55.',
               'zorluk': 3},
              {'soru': 'Çapalama endeksi %100 olsaydı bu ne anlama gelirdi?',
               'secenekler': ['İnsanlar çapayı tamamen görmezden gelmeyi başarıyor',
                              'Yüksek ve düşük çapa aynı sonucu veriyor',
                              'Çapa, doğru cevaba tam olarak eşit çıkıyor',
                              'İnsanlar çapayı aynen tahmin olarak benimsiyor'],
               'dogru': 3,
               'aciklama': '%100, çapayı köle gibi benimseyenleri; sıfır, onu tamamen yok sayabilenleri gösterir.',
               'zorluk': 1},
              {'soru': 'Emlakçı deneyinde profesyoneller ile işletme öğrencileri arasındaki tek fark neydi?',
               'secenekler': ['Öğrenciler etkiyi kabul etti, uzmanlar inkâr etti',
                              'Profesyonellerin endeksi öğrencilerinkinden çok düşüktü',
                              'Profesyoneller liste fiyatını hiçbir zaman görmedi',
                              'Öğrenciler evi hiç gezmeden yalnızca dosyadan tahmin yaptı'],
               'dogru': 0,
               'aciklama': 'Endeksler %41 (emlakçı) ve %48 (öğrenci) ile birbirine yakındı; fark, kabul ve inkârdaydı.',
               'zorluk': 2},
              {'soru': 'Emlakçıların çapalama endeksi kaçtı?',
               'secenekler': ['%21', '%33', '%41', '%55'],
               'dogru': 2,
               'aciklama': 'Emlakçılar liste fiyatından etkilenmediklerini söylese de etki %41’di.',
               'zorluk': 2},
              {'soru': 'Deniz kuşu bağış deneyinde 400 dolarlık çapa verilen grubun ortalama bağış isteği neydi?',
               'secenekler': ['64 dolar', '100 dolar', '143 dolar', '200 dolar'],
               'dogru': 2,
               'aciklama': 'Çapasız 64$, 5$ çapayla 20$, 400$ çapayla 143$.',
               'zorluk': 2},
              {'soru': 'Deniz kuşu deneyinde etki “%30’un üzerinde” deniyor. Bu pratikte ne demek?',
               'secenekler': ['Bağışçıların yaklaşık %30’u çapa rakamını aynen yazdı',
                              'Çapasız gruba göre bağışlar ortalama %30 düştü',
                              'Çapa verilen grupların %30’u bağıştan vazgeçti',
                              'İlk talebi 100$ artırmak ortalamayı ~30$ artırdı'],
               'dogru': 3,
               'aciklama': 'Yüksek ve düşük çapa grupları arasındaki fark 123$’dı; ilk talepteki 100$’lık artış ortalama 30$ getiriyordu.',
               'zorluk': 3},
              {'soru': 'Alman hâkimlerle yapılan zar deneyinde zarı 9 gelen hâkimler ortalama kaç ay hapis verdi?',
               'secenekler': ['8 ay', '6 ay', '5 ay', '9 ay'],
               'dogru': 0,
               'aciklama': 'Zarı 9 gelenler ortalama 8 ay, 3 gelenler 5 ay verdi; etki %50’ydi.',
               'zorluk': 2},
              {'soru': 'Çapalama araştırmasının temel bulgularından biri hangisidir?',
               'secenekler': ['Sadece bilgi taşıyan çapalar tahmini etkiler',
                              'Açıkça rastgele çapalar da benzer güçte etkiler',
                              'Uzmanlar rastgele çapalardan hiç etkilenmez',
                              'Çapanın etkisi yalnızca laboratuvar ortamında görülür'],
               'dogru': 1,
               'aciklama': 'Çarkıfelek (%44) ve sosyal güvenlik numarası örnekleri, çapaların bilgilendirici sanıldıkları için etkili '
                           'olmadığını gösterir.',
               'zorluk': 1},
              {'soru': 'Sioux City’deki Campbell çorbası promosyonunda “kişi başı en fazla 12” yazısı varken ne oldu?',
               'secenekler': ['Ortalama 7 kutu alındı, sınırsız günlerin iki katı',
                              'Satışlar sınırsız günlere göre yarı yarıya azaldı',
                              'Müşterilerin çoğu sınır olan tam 12 kutuyu aldı',
                              'Sınırlı ve sınırsız günler arasında hiçbir fark görülmedi'],
               'dogru': 0,
               'aciklama': 'Sınır varken ortalama 7 kutu alındı; bu, sınır olmadığı günlerin iki katıydı.',
               'zorluk': 2},
              {'soru': 'Galinsky ve Mussweiler müzakerede çapaya karşı ne önerdi?',
               'secenekler': ['Karşı tarafın rakamını aynen kabul edip görüşmeyi hızla bitirmek',
                              'Müzakereyi her zaman ve yalnızca yazılı ortamda yürütmek',
                              'Hiç rakam konuşmadan yalnızca duygulara hitap etmek',
                              'Hafızada çapaya karşı argüman arayarak Sistem 2’yi çalıştırmak'],
               'dogru': 3,
               'aciklama': 'Çapaya karşı argüman aramak, rakibin kabul edeceği asgari teklife ya da anlaşmazlığın ona maliyetine '
                           'odaklanmak etkiyi azaltır veya yok eder.',
               'zorluk': 2},
              {'soru': 'Kişisel yaralanma tazminatlarına 1 milyon dolar tavan konmasının yazara göre olası yan etkisi nedir?',
               'secenekler': ['Büyük firmaların ödediği tazminatları ciddi ölçüde artırması',
                              'Küçük tazminatları yukarı çekip büyük firmalara yaraması',
                              'Mahkemelerin tazminat davalarını toptan reddetmeye başlaması',
                              'Hastanelerin sigorta primlerini birkaç katına çıkarması'],
               'dogru': 1,
               'aciklama': 'Tavan büyük tazminatları kaldırır ama çapa olarak birçok küçük tazminatı yukarı çeker; ciddi kusurlulara ve '
                           'büyük firmalara daha çok yarar.',
               'zorluk': 3},
              {'soru': 'Yazar çapalamaya karşı genel tavsiye olarak ne söylüyor?',
               'secenekler': ['Rakam içeren her teklifi baştan ve peşinen reddetmek',
                              'Masadaki her sayının seni çapaladığını varsaymak',
                              'Sadece uzman görüşü alındıktan sonra karar vermek',
                              'Rakamlara bakmadan sezgiyle karar vermek'],
               'dogru': 1,
               'aciklama': 'Masadaki her sayının çapa etkisi yaptığını varsay; risk yüksekse Sistem 2’yi seferber et.',
               'zorluk': 1},
              {'soru': 'Sanat müzayedelerinde çapa işlevi gören şey nedir?',
               'secenekler': ['Eserin boyutu ve malzemesi',
                              'Salonun büyüklüğü ve yeri',
                              'Sanatçının yaşı ve ünü',
                              'Katalogdaki tahmini değer'],
               'dogru': 3,
               'aciklama': 'Kitaba göre müzayedelerdeki tahmini değer ilk teklifi etkileyen bir çapadır.',
               'zorluk': 1}],
  'kartlar': [{'on': 'Çapalama etkisi',
               'arka': 'Bilinmeyen bir niceliği tahmin etmeden önce belirli bir değeri düşünmek, tahmini o değere yakın tutar.'},
              {'on': 'Çarkıfelek deneyi', 'arka': 'Çark 10 ya da 65’te durdu; BM’deki Afrika ülkeleri tahmini: %25 ve %45. Endeks %44.'},
              {'on': 'Gandhi soruları',
               'arka': '114 ya da 144 gibi saçma yüksek çapalar, Gandhi’nin ölüm yaşı tahminini yukarı çeker; 35 aşağı.'},
              {'on': 'Çapala ve ayarla (anchor and adjust)',
               'arka': 'Çapadan başlayıp zihnen uzaklaşmak; ayarlama erken biter. Sistem 2 mekanizması (Amos’un görüşü).'},
              {'on': 'Hazırlama olarak çapalama',
               'arka': 'Çapa uyumlu fikirleri seçici olarak çağırır; Sistem 1 çapanın doğru olduğu bir dünya kurar (Kahneman’ın görüşü).'},
              {'on': '2½ inçlik çizgi',
               'arka': 'Alttan yukarı çizince daha kısa, üstten aşağı çizince daha uzun: belirsizlik bölgesinin yakın kenarında durulur.'},
              {'on': 'Le Boeuf ve Shafir örnekleri',
               'arka': 'Otoyoldan çıkınca fazla hızlı sürmek; yüksek müziği yeterince kısmayan genç.'},
              {'on': 'Epley ve Gilovich',
               'arka': 'Baş sallama “hayır” → daha çok ayarlama; “evet” → daha çok çapalama. Rakam yükü/sarhoşluk ayarlamayı azaltır.'},
              {'on': 'Telkin (suggestion)',
               'arka': 'Bir şeyi sadece akla getirerek hissettirmek (“sol bacağında uyuşma var mı?”); aslında bir hazırlama etkisi.'},
              {'on': 'Mussweiler ve Strack',
               'arka': '20°C çapası yaz kelimelerini, 5°C kış kelimelerini kolaylaştırdı; araba fiyatında Mercedes/Audi ↔ Volkswagen.'},
              {'on': 'Çapalama endeksi',
               'arka': '(Tahminler arası fark) / (çapalar arası fark). Sekoya: 562/1.020 = %55. %100 = aynen benimseme, %0 = yok sayma.'},
              {'on': 'Sekoya deneyi rakamları', 'arka': 'Çapalar 1.200 ve 180 feet; ortalama tahminler 844 ve 282 feet.'},
              {'on': 'Emlakçı deneyi', 'arka': 'Emlakçılar %41, işletme öğrencileri %48 çapalandı; profesyoneller etkiyi inkâr etti.'},
              {'on': 'Deniz kuşu bağışı', 'arka': 'Çapasız 64$, 5$ çapa → 20$, 400$ çapa → 143$. Fark 123$; etki %30’un üstünde.'},
              {'on': 'Yoğunluk eşleştirmesi (intensity matching)',
               'arka': 'Duygunun şiddetine denk düşen bir tutarı (ör. bağış) bulmak; çapalara çok açıktır.'},
              {'on': 'Marsilya çalışması',
               'arka': 'Daha az kirli bölgede yaşamak için kabul edilen maliyet artışında çapalama etkisi %50’nin üstünde.'},
              {'on': 'Zar atan hâkimler', 'arka': '15+ yıl deneyimli Alman hâkimler; hileli zar 9 → 8 ay, 3 → 5 ay hapis. Etki %50.'},
              {'on': 'Sosyal güvenlik numarası',
               'arka': 'Son haneler çapa olarak kullanılınca (ör. doktor sayısı tahmini) benzer büyüklükte etki.'},
              {'on': 'Keyfi tayınlama', 'arka': 'Campbell çorbası: “en fazla 12” → ortalama 7 kutu, sınırsız günlerin iki katı.'},
              {'on': 'Pazarlıkta ilk hamle', 'arka': 'Fiyat tek konuysa ilk hamle avantajdır; ilk rakam güçlü bir çapa olur.'},
              {'on': 'Fahiş teklife cevap',
               'arka': 'Fahiş karşı teklif verme; tepki göster, kalk ya da kalkmakla tehdit et; o rakamla devam etmeyeceğini netleştir.'},
              {'on': 'Tersini düşünmek',
               'arka': 'Çapaya karşı argüman aramak; rakibin asgari kabul edeceği teklif ya da anlaşmazlığın ona maliyeti üzerine '
                       'odaklanmak.'},
              {'on': 'Tazminat tavanı paradoksu',
               'arka': '1 milyon $ tavan büyük tazminatları kaldırır ama küçükleri yukarı çeker; büyük firmalara yarar.'},
              {'on': 'Çapa ve özgürlük',
               'arka': 'Çapayı görürüz ama etkisini göremeyiz; çapa farklı olsaydı nasıl düşüneceğimizi hayal edemeyiz.'},
              {'on': 'Konuşurken: iş planı',
               'arka': '“Satın almak istediğimiz firmanın gelir beklentisi düşüncemizi etkilemesin. Kenara koyalım.”'},
              {'on': 'Konuşurken: planlar',
               'arka': '“Planlar en iyi senaryodur. Gerçek sonuçları tahmin ederken planlara çapalanmayalım.”'},
              {'on': 'Konuşurken: müzakere', 'arka': '“Müzakerede amacımız onları bu sayıya çapalamak.”'},
              {'on': 'Konuşurken: düşük tazminat',
               'arka': '“Davalı avukatları gülünç derecede düşük bir tazminat rakamı anıp hâkimi ona çapaladı!”'}],
  'gorsel_sorular': []},
 {'id': 'dk23',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Kullanılabilirliğin Bilimi',
  'alt': 'Akla kolay gelen şey sık sanılır: kullanılabilirlik sezgisi, akıcılık ve Schwarz’ın paradoksları',
  'ozet': 'Kullanılabilirlik sezgisi, bir kategorinin sıklığını örneklerin akla gelme kolaylığıyla tahmin etmektir. Kahneman bu kolaylığı '
          'sıklık dışında nelerin artırdığını ve bunun hangi önyargıları doğurduğunu anlatıyor. Norbert Schwarz’ın deneyleri ise '
          'belirleyici olanın hatırlanan örnek sayısı değil, hatırlamanın beklenenden kolay ya da zor gelmesi olduğunu gösteriyor.',
  'dersler': [{'baslik': 'Eugene yılı ve kullanılabilirlik sezgisinin tanımı (availability heuristic)',
               'metin': 'Kahneman ve Amos en verimli yıllarını 1971–72’de Oregon’un Eugene kentinde, Oregon Araştırma Enstitüsü’nün konuğu '
                        'olarak geçirdiler. Ev sahipleri Amos’un Ann Arbor’dan sınıf arkadaşı Paul Slovic’ti; Slovic sonraları risk '
                        'araştırmalarının önde gelen psikoloğu oldu. Koşu, mangal ve çocukları basketbol maçlarına götürmenin yanında '
                        'onlarca deney yaptılar; Kahneman geceleri “Attention and Effort” kitabını yazıyordu. Bu yılın projelerinden biri '
                        'kullanılabilirlik sezgisiydi. Soru şuydu: İnsanlar “60 yaşından sonra boşananlar” ya da “tehlikeli bitkiler” gibi '
                        'bir kategorinin sıklığını tahmin etmek istediklerinde gerçekte ne yapar? Cevap: hafızadan örnekler getirilir; '
                        'getirme kolay ve akıcıysa kategori büyük sanılır. Tanım: sıklığı “örneklerin akla gelme kolaylığına” göre '
                        'yargılama süreci. O zaman iki sistem yaklaşımı yoktu; bugün her iki sistemin de işin içinde olduğunu biliyoruz.',
               'noktalar': ['1971–72, Eugene; ev sahibi Paul Slovic',
                            'Tanım: sıklığı örneklerin akla gelme kolaylığıyla yargılamak',
                            'Örnek kategoriler: 60 yaş sonrası boşananlar, tehlikeli bitkiler',
                            'Hem Sistem 1 hem Sistem 2 rol oynar'],
               'gorseller': []},
              {'baslik': 'Hiç örnek getirmeden bile: XUZONLCJM ve TAPCERHOB',
               'metin': 'Kolaylık izlenimi edinmek için kaç örnek hatırlamak gerekir? Yazara göre cevap: hiç. XUZONLCJM ve TAPCERHOB harf '
                        'kümelerinden kaç kelime türetilebileceğini düşünün. Tek bir kelime üretmeden, ikinci kümenin çok daha fazla '
                        'olanak sunduğunu, muhtemelen 10 kat ya da daha fazla, hemen bilirsiniz. Benzer şekilde geçen yıl Belçika, Çin, '
                        'Fransa, Kongo, Nikaragua, Romanya gibi ülkelerin haberlerde ne sıklıkla geçtiği hakkında belirli haberleri '
                        'hatırlamadan iyi bir fikriniz olur. Kullanılabilirlik, diğer yargı sezgileri gibi bir soruyu başka bir soruyla '
                        'değiştirir: bir kategorinin büyüklüğünü ya da bir olayın sıklığını tahmin etmek istersiniz ama örneklerin akla '
                        'gelme kolaylığına dair izleniminizi bildirirsiniz. Soru ikamesi kaçınılmaz olarak sistematik hatalar üretir.',
               'noktalar': ['Kolaylık izlenimi için örnek getirmeye gerek yok',
                            'TAPCERHOB, XUZONLCJM’den ~10 kat ya da daha çok kelime verir',
                            'Ülkelerin haberlerdeki sıklığını haber hatırlamadan biliriz',
                            'Kullanılabilirlik = soru ikamesi → sistematik hatalar'],
               'gorseller': []},
              {'baslik': 'Önyargı kaynakları listesi: dikkat çeken, dramatik, kişisel',
               'metin': 'Yazar sezginin nasıl önyargıya dönüştüğünü bulmak için basit bir yöntem öneriyor: sıklık dışında örnek bulmayı '
                        'kolaylaştıran etkenleri listele; her etken potansiyel bir önyargı kaynağıdır. Birincisi dikkat çeken (salient) '
                        'olaylardır: Hollywood ünlülerinin boşanmaları ve politikacıların seks skandalları çok ilgi çeker, örnekler kolay '
                        'akla gelir ve ikisinin de sıklığını abartırız. İkincisi dramatik olaylardır: medyada geniş yer bulan bir uçak '
                        'kazası bir süre uçuş güvenliğine dair hislerinizi değiştirir; yol kenarında yanan bir araba görünce bir süre '
                        'kazalar aklınızdan çıkmaz ve dünya daha tehlikeli görünür. Üçüncüsü kişisel deneyimler, resimler ve canlı '
                        'örneklerdir: bunlar başkalarının başına gelenlerden, sadece kelimelerden ya da istatistiklerden daha '
                        'kullanılabilirdir. Sizi doğrudan etkileyen bir adli hata, gazetede okuduğunuz benzer bir olaydan çok daha fazla '
                        'adalete güveninizi sarsar.',
               'noktalar': ['Yöntem: sıklık dışındaki kolaylaştırıcıları listele',
                            'Dikkat çeken olaylar: ünlü boşanmaları, politik skandallar',
                            'Dramatik olaylar: uçak kazası, yanan araba (geçici etki)',
                            'Kişisel deneyim, resim, canlı örnek > kelime ve istatistik',
                            'Size olan adli hata, okuduğunuzdan daha çok sarsar'],
               'gorseller': []},
              {'baslik': 'Önyargıya direnmek: yorucu ama bazen değer',
               'metin': 'Bu kadar çok kullanılabilirlik önyargısına direnmek mümkündür ama yorucudur. İzlenimlerinizi ve sezgilerinizi şu '
                        'tür sorularla yeniden düşünmeniz gerekir: “Gençlerin hırsızlığının büyük bir sorun olduğu inancımız '
                        'mahallemizdeki birkaç yeni olaydan mı kaynaklanıyor?” ya da “Geçen yıl tanıdıklarımdan kimse grip olmadığı için '
                        'mi grip aşısına gerek duymuyorum?” Yazara göre önyargılara karşı uyanık kalmak angarya bir iştir, ama pahalı bir '
                        'hatadan kaçınma şansı bazen bu çabaya değer.',
               'noktalar': ['Direnmek mümkün ama yorucu',
                            'Soru: “Bu inanç birkaç yakın olaydan mı geliyor?”',
                            'Soru: “Çevremde kimse yaşamadı diye mi önemsemiyorum?”',
                            'Pahalı hatalarda uyanıklık çabaya değer'],
               'gorseller': []},
              {'baslik': 'Eşler, ekipler ve %100’ü aşan katkı',
               'metin': 'Ünlü bir çalışmada eşlere “Evi derli toplu tutmaya kişisel katkınız yüzde kaç?” diye soruldu; çöp çıkarma, sosyal '
                        'etkinlik başlatma gibi işler için de benzer sorular soruldu. Beklendiği gibi eşlerin kendi tahminlerinin toplamı '
                        '%100’ü aştı. Açıklama basit bir kullanılabilirlik önyargısıdır: her eş kendi çabasını diğerininkinden çok daha '
                        'net hatırlar, hatırlamadaki fark yargılanan sıklıkta farka dönüşür. Önyargı illa çıkarcı değildir: eşler '
                        'kavgaları başlatmadaki paylarını da abarttı, ama olumlu sonuçlardaki paylarından daha az. Aynı önyargı, ekip '
                        'üyelerinin çoğunun payından fazlasını yaptığını ve diğerlerinin yeterince minnettar olmadığını hissetmesine de '
                        'katkıda bulunur. Kahneman önyargıların kişisel kontrolü konusunda genelde iyimser değil ama bu bir istisna: '
                        'emeğin takdir edilmediği gerginlikleri tanımak kolaydır ve ortada genellikle %100’den fazla kredi olduğunu '
                        'hatırlamak çoğu zaman durumu yatıştırmaya yeter.',
               'noktalar': ['Eşlerin kendi katkı tahminlerinin toplamı %100’ü aşıyor',
                            'Neden: kendi çabanı daha net hatırlarsın',
                            'Çıkarcı değil: kavga başlatma payı da abartılıyor (daha az)',
                            'Ekiplerde herkes payından fazlasını yaptığını hisseder',
                            'Çözüm: “Ortada %100’den fazla kredi var” diye hatırlamak'],
               'gorseller': []},
              {'baslik': 'Schwarz’ın deneyi: 6 mı 12 mi örnek? Akıcılık sayıyı yener',
               'metin': '1990’ların başında Norbert Schwarz liderliğindeki Alman psikologlar ilginç bir soru sordu: Belli sayıda örnek '
                        'listelemek, bir kategorinin sıklığı izlenimini nasıl etkiler? Katılımcılardan önce kendilerini girişken '
                        '(assertive) davrandıkları altı durumu listelemeleri, sonra ne kadar girişken olduklarını değerlendirmeleri '
                        'istendi; bazılarından ise on iki durum istendi. Örnek listelemek yargıyı iki yoldan etkileyebilir: getirilen '
                        'örnek sayısı ve örneklerin akla gelme kolaylığı. On iki örnek istemek bu ikisini çatıştırır: çok sayıda örnek '
                        'bulmuşsunuzdur ama son birkaçını bulmak zorlanarak olmuştur. Sonuç netti: on iki örnek listeleyenler kendilerini '
                        'altı listeleyenlerden daha az girişken değerlendirdi. Girişken olmadıkları on iki durumu listeleyenler ise '
                        'kendilerini oldukça girişken bulmaya başladı. Uysal davranış örneklerini kolayca bulamıyorsanız hiç de uysal '
                        'olmadığınız sonucuna varırsınız. Öz değerlendirmeyi akla gelme kolaylığı belirledi; akıcı hatırlama deneyimi, '
                        'hatırlanan sayıdan baskın çıktı.',
               'noktalar': ['Girişkenlik: 6 örnek vs 12 örnek',
                            'İki yol: örnek sayısı ve akla gelme kolaylığı',
                            '12 örnek listeleyen kendini DAHA AZ girişken buldu',
                            '12 “girişken olmadığım” örnek → kendini girişken buldu',
                            'Akıcılık, hatırlanan sayıyı yendi'],
               'gorseller': []},
              {'baslik': 'Gülümseyenler ve kaşını çatanlar',
               'metin': 'Aynı gruptaki başka psikologlar akıcılığın rolünü daha doğrudan gösterdi. Tüm katılımcılar altı girişken (ya da '
                        'girişken olmayan) davranış listeledi, ama bunu belirli bir yüz ifadesini korurken yaptılar. “Gülümseyenler” hafif '
                        'bir gülümseme oluşturan zigomatik kası kasmaya, “kaş çatanlar” alınlarını kırıştırmaya yönlendirildi. Kaş çatmak '
                        'normalde bilişsel zorlanmaya eşlik eder ve etki simetriktir: bir görev sırasında kaş çatması istenen insanlar '
                        'gerçekten daha çok çabalar ve daha fazla zorlanma yaşar. Araştırmacılar kaş çatanların girişken örnekleri '
                        'bulmakta daha çok zorlanacağını ve kendilerini görece daha az girişken değerlendireceğini öngördüler; öyle de '
                        'oldu.',
               'noktalar': ['Gülümseme: zigomatik kas; kaş çatma: bilişsel zorlanma',
                            'Kaş çatmak zorlanmayı artırır (etki simetrik)',
                            'Kaş çatanlar örnek bulmakta zorlandı',
                            'Sonuç: kendilerini daha az girişken değerlendirdiler'],
               'gorseller': []},
              {'baslik': 'Paradoksal bulgular: bisiklet, argümanlar, araba ve UCLA dersi',
               'metin': 'Psikologlar Schwarz’ın keşfini coşkuyla uyguladı. İnsanlar çok sayıda örnek hatırladıktan sonra bisikletlerini '
                        'daha az kullandıklarına inanıyor; bir seçimi destekleyen daha fazla argüman üretmeleri istenince o seçimden daha '
                        'az emin oluyor; bir olayın önlenebileceği daha fazla yol listeledikten sonra olayın önlenebilir olduğundan daha '
                        'az emin oluyor; bir arabanın birçok avantajını listeledikten sonra arabadan daha az etkileniyor. UCLA’daki bir '
                        'profesör bu önyargıyı ustaca kullandı: farklı öğrenci gruplarından dersi iyileştirmenin yollarını listelemelerini '
                        'istedi ve istenen sayıyı değiştirdi. Daha fazla iyileştirme önerisi listeleyen öğrenciler derse daha yüksek puan '
                        'verdi.',
               'noktalar': ['Çok örnek hatırla → bisikleti daha az kullandığına inan',
                            'Daha çok argüman üret → seçimden daha az emin ol',
                            'Daha çok önleme yolu listele → önlenebilirliğe daha az inan',
                            'Çok avantaj listele → arabadan daha az etkilen',
                            'UCLA: daha çok iyileştirme listeleyen dersi daha yüksek puanladı'],
               'gorseller': []},
              {'baslik': '“Açıklanamayan kullanılamazlık” ve fon müziği',
               'metin': 'Bu araştırmanın belki en ilginç bulgusu paradoksun her zaman ortaya çıkmamasıdır; insanlar bazen kolaylığa değil '
                        'içeriğe göre karar verir. Bir davranış kalıbını gerçekten anladığınızın kanıtı onu nasıl tersine çevireceğinizi '
                        'bilmenizdir. Örnekler başta kolay gelir ama hatırlama hızla zorlaşır; katılımcı akıcılığın düşmesini bekler ama '
                        'altı ile on iki arasındaki düşüş beklediğinden diktir. Katılımcı bir çıkarım yapar: beklediğimden çok daha fazla '
                        'zorlanıyorsam pek girişken olamam. Bu çıkarım bir sürprize dayanır; bu yüzden yazar sezgiyi “açıklanamayan '
                        'kullanılamazlık” (unexplained unavailability) sezgisi olarak tanımlamayı daha doğru buluyor. Schwarz ve ekibi, '
                        'akıcılığa bir açıklama vererek sezgiyi bozdular: katılımcılara hatırlama sırasında fon müziği duyacaklarını ve '
                        'müziğin performansı etkileyeceğini söylediler. Akıcılığı “açıklanmış” olanlar onu sezgi olarak kullanmadı; '
                        'müziğin hatırlamayı zorlaştıracağı söylenenler on iki örnekten sonra da altı örnekten sonraki kadar girişken '
                        'değerlendirdi kendini. Kıvrımlı ya da düz metin kutuları, ekranın arka plan rengi gibi alakasız örtü hikâyeleri '
                        'de aynı sonucu verdi.',
               'noktalar': ['Paradoks her zaman çıkmaz; bazen içerik belirleyici olur',
                            'Akıcılık düşüşü beklenenden dik → “demek ki girişken değilim”',
                            'Doğru ad: “açıklanamayan kullanılamazlık” sezgisi',
                            'Fon müziği zorluğu “açıklayınca” etki kayboldu',
                            'Metin kutusu şekli, ekran rengi gibi açıklamalar da işe yaradı'],
               'gorseller': []},
              {'baslik': 'Sistem 1’in beklentisi ve şapkalı çocuk',
               'metin': 'Bu süreç karmaşık bir akıl yürütme zinciri gibi görünüyor: azalan akıcılık deneyimi, akıcılığın ne hızla '
                        'düşeceğine dair yanlış beklentiler ve beklenmedik düşüklüğün yargıya dönüşmesi. Otomatik Sistem 1 bunu yapabilir '
                        'mi? Yazara göre karmaşık akıl yürütmeye gerek yok. Sistem 1’in temel özelliklerinden biri beklenti kurmak ve '
                        'beklenti bozulunca şaşırmaktır; ayrıca bir sürprizin olası sebebini, genellikle yakın zamandaki sürprizler '
                        'arasında arar. Sistem 2 de Sistem 1’in beklentilerini anında yeniden ayarlayabilir. Komşunuzun üç yaşındaki '
                        'oğlunun pusetinde sık sık silindir şapka taktığı size önceden söylenirse, onu şapkayla gördüğünüzde çok daha az '
                        'şaşırırsınız. Schwarz’ın deneyinde de fon müziği zorluğun olası sebebi olarak anılmıştı; on iki örneği bulmanın '
                        'zorluğu artık sürpriz değildi ve girişkenlik yargısına daha az karışıyordu.',
               'noktalar': ['Sistem 1 beklenti kurar ve bozulunca şaşırır',
                            'Sürprizin sebebini yakın sürprizler arasında arar',
                            'Sistem 2 beklentiyi anında yeniden ayarlayabilir',
                            'Şapkalı çocuk: önceden uyarılırsan şaşırmazsın'],
               'gorseller': []},
              {'baslik': 'Kişisel ilgi içeriği öne çıkarır: kalp sağlığı çalışması',
               'metin': 'Schwarz ve ekibi, yargıyla kişisel olarak ilgili olan insanların hatırlanan örnek sayısını daha çok dikkate '
                        'aldığını, akıcılığa daha az güvendiğini buldu. Kalp sağlığı risklerine dair bir çalışmaya iki öğrenci grubu '
                        'katıldı: yarısının ailesinde kalp hastalığı öyküsü vardı ve görevi daha ciddiye alması bekleniyordu. Herkesten '
                        'rutininde kalp sağlığını etkileyebilecek üç ya da sekiz davranışı hatırlaması istendi; bazılarından riskli, '
                        'bazılarından koruyucu davranışlar. Aile öyküsü olmayanlar görevi hafife aldı ve kullanılabilirlik sezgisini '
                        'izledi: sekiz riskli davranış bulmakta zorlananlar kendini görece güvende, güvenli davranış bulmakta zorlananlar '
                        'risk altında hissetti. Aile öyküsü olanlar tam ters örüntüyü gösterdi: çok sayıda güvenli davranış hatırlayınca '
                        'daha güvende, çok sayıda riskli davranış hatırlayınca daha çok tehlikede hissettiler. Ayrıca risk '
                        'değerlendirmesinin gelecekteki davranışlarını etkileyeceğini düşünmeye daha yatkındılar.',
               'noktalar': ['Aile öyküsü olmayanlar: akıcılığa göre karar (kullanılabilirlik)',
                            'Aile öyküsü olanlar: içeriğe (sayıya) göre karar',
                            'Zor bulunan riskli davranış → “güvendeyim” yanılgısı',
                            'Kişisel ilgi Sistem 2’yi devreye sokar'],
               'gorseller': []},
              {'baslik': 'Akışa kapılanlar, güç hissi ve “Kullanılabilirlik üzerine konuşurken”',
               'metin': 'Sonuç: örneklerin akla gelme kolaylığı bir Sistem 1 sezgisidir ve Sistem 2 daha çok devredeyken yerini içeriğe '
                        'odaklanmaya bırakır. Kendini Sistem 1’e bırakan insanlar kullanılabilirlik önyargılarına daha açıktır. Yazar, '
                        'insanların “akışa kapılıp” içerikten çok kolaylıktan etkilendiği koşulları sıralıyor: aynı anda emek isteyen '
                        'başka bir işle meşgulken; hayatlarından mutlu bir anı yeni düşündükleri için iyi bir ruh halindeyken; depresyon '
                        'ölçeğinde düşük puan aldıklarında; konunun gerçek uzmanı değil “bilgili acemisi” olduklarında; sezgiye güven '
                        'ölçeğinde yüksek puan aldıklarında; güçlü olduklarında ya da güçlü hissettirildiklerinde. Yazarın en ilginç '
                        'bulduğu sonuncusu: makale George W. Bush’un Kasım 2002’deki “Doğru davranışı bana söylemesi için dünyada anket '
                        'yaptırmakla vakit harcamam; sadece ne hissettiğimi bilmem gerek” sözüyle açılıyor. Sezgiye güven kısmen kişilik '
                        'özelliğidir; insanlara güçlü oldukları bir anı hatırlatmak bile sezgilerine güveni artırıyor. Bölüm sonu '
                        'cümleleri: iki uçak kazası yüzünden trene geçmek kullanılabilirlik önyargısıdır, risk değişmedi; medyada az yer '
                        'bulduğu için ev içi kirlilik riskini küçümseyen istatistiklere bakmalı; çok casus filmi izleyen her yerde komplo '
                        'görür; art arda başarıları olan CEO’nun aklına başarısızlık kolay gelmez ve kullanılabilirlik onu aşırı özgüvenli '
                        'yapar.',
               'noktalar': ['Kolaylık = Sistem 1; Sistem 2 devredeyken içerik öne çıkar',
                            'Akışa kapılma koşulları: başka zor iş, iyi ruh hali, düşük depresyon puanı',
                            '…bilgili acemi olmak, sezgiye yüksek güven, güçlü hissetmek',
                            'Güç hatırlatması sezgiye güveni artırıyor (Bush alıntısı)',
                            '“İki uçak düştü diye trene geçmek kullanılabilirlik önyargısı”',
                            '“Art arda başarılar CEO’yu aşırı özgüvenli yapıyor”'],
               'gorseller': []}],
  'puf': ['Bir riskin ne kadar yaygın olduğunu düşünürken önce “bunu bana bu kadar canlı gösteren şey ne: haber mi, kişisel deneyim mi?” '
          'diye sor.',
          'Büyük bir piyasa çöküşünü ya da dolandırıcılık haberini yeni gördüysen, bir süre risk algının şişmiş olacağını bil ve büyük '
          'portföy kararını birkaç gün ertele.',
          'Ekipte “en çok ben çalışıyorum” hissi oluştuğunda, herkesin aynı hissi taşıyabileceğini ve toplam kredinin %100’ü aştığını '
          'hatırla.',
          'Evde iş bölümü tartışmasında kendi katkını yüzdeyle söylemeden önce eşinin yapıp senin görmediğin işleri listele.',
          'Bir yatırım kararını teyit etmek için kendine on tane gerekçe yazdırmaya çalışma; zorlandıkça karardan şüpheye düşebilirsin. '
          'Gerekçeleri içerik olarak tart.',
          'Birini (ya da kendini) ikna etmek istiyorsan ondan az sayıda, kolay bulunacak gerekçe istemek daha etkilidir; bu etkiyi fark et '
          've kötüye kullanma.',
          'Hatırlamakta zorlandığında bunun konuyla değil, yorgunluk ya da ortamla ilgili olabileceğini düşün; “açıklanmış” zorluk yargını '
          'bozmaz.',
          'Kendini çok güçlü, çok mutlu ya da başka işe dalmış hissederken önemli risk kararlarını iki kez kontrol et; bu koşullarda '
          'akıcılığa daha çok kapılırsın.',
          'Konuyla ilgili kişisel bir bağın varsa (aile öyküsü gibi) içerik odaklı düşünmen kolaylaşır; önemli kararları bu ciddiyetle ele '
          'al.',
          'Medyada az yer bulan riskler (ev içi kirlilik gibi) için hislerine değil istatistiklere bak.',
          'Art arda başarılardan sonra “başarısızlık nasıl olurdu?” senaryosunu bilinçli olarak yaz; aklına kolay gelmeyecektir.',
          'Grip aşısı, sigorta gibi kararları “çevremde kimse yaşamadı” hissine göre değil, gerçek sıklıklara göre ver.'],
  'senaryolar': [{'durum': 'Geçen ay iki uçak kazası haberi gören bir arkadaşın, iş seyahatleri için uçak yerine 12 saatlik tren '
                           'yolculuğunu tercih etmeye başladı.',
                  'soru': 'Bölüme göre bu kararı en iyi hangisi açıklar?',
                  'secenekler': ['Uçuş riskinin gerçekten belirgin biçimde arttığı',
                                 'Dramatik haberlerin riski akla çok kolay getirmesi',
                                 'Tren yolculuğunun istatistiksel olarak daha güvenli olması',
                                 'Arkadaşının uçuş korkusunun tamamen kalıtsal olması'],
                  'dogru': 1,
                  'aciklama': 'Bölüm sonundaki cümle: iki uçağın aynı ay düşmesi tesadüfü yüzünden trene geçmek kullanılabilirlik '
                              'önyargısıdır; risk gerçekten değişmedi.'},
                 {'durum': 'Proje bitti ve beş kişilik ekipte herkes ayrı ayrı “işin en az %35’ini ben yaptım, kimse takdir etmedi” diye '
                           'düşünüyor. Ortam gergin.',
                  'soru': 'Kahneman’ın önerdiği yatıştırıcı gözlem hangisi?',
                  'secenekler': ['Katkıları ölçmek için ayrıntılı bir puanlama sistemi kurmak',
                                 'En çok çalışanı belirleyip ona açıkça teşekkür etmek',
                                 'Herkesin payı toplanınca %100’ü aştığını hatırlatmak',
                                 'Gelecek projede ekibi baştan sona yeniden kurmak'],
                  'dogru': 2,
                  'aciklama': 'Herkes kendi çabasını daha net hatırladığı için tahminlerin toplamı %100’ü aşar. Yazara göre ortada '
                              '%100’den fazla kredi olduğunu fark etmek bazen durumu yatıştırmaya yeter.'},
                 {'durum': 'Bir koç, danışanından “kendini başarılı hissettiğin 12 an yaz” istiyor. Danışan ilk dördü kolayca yazıyor, '
                           'sonrasında çok zorlanıyor ve seans sonunda kendini eskisinden daha başarısız hissediyor.',
                  'soru': 'Schwarz’ın bulgularına göre ne oldu?',
                  'secenekler': ['Danışan aslında hiç de başarılı biri olmadığını keşfetti',
                                 'Hatırlamanın beklenenden zor gelmesi yargısını düşürdü',
                                 'On iki örnek yazmak özgüveni her zaman yükseltir',
                                 'Danışan, koçun yöntemine bilinçli olarak direndi'],
                  'dogru': 1,
                  'aciklama': 'On iki örnek isteyince son örnekler zorlukla gelir; beklenenden dik akıcılık düşüşü “demek ki o kadar da '
                              'değilim” çıkarımına yol açar. Akıcılık sayıdan baskındır.'},
                 {'durum': 'Aynı koç bir sonraki danışanına önceden şunu söylüyor: “Bu odada dışarıdan gelen gürültü yüzünden çoğu kişi '
                           'hatırlamakta zorlanır.” Sonra 12 başarılı an istiyor.',
                  'soru': 'Bölüme göre bu açıklamanın beklenen etkisi nedir?',
                  'secenekler': ['Zorluk gürültüye bağlandığı için yargıyı daha az etkiler',
                                 'Danışan gürültü yüzünden kendini daha da kötü hisseder',
                                 'Önceden yapılan açıklamanın yargıya hiçbir etkisi olmaz',
                                 'Danışan hiç örnek yazmayı reddedip seansı yarıda bırakır'],
                  'dogru': 0,
                  'aciklama': 'Fon müziği deneyindeki gibi, akıcılık deneyimine bir açıklama verildiğinde insanlar onu sezgi olarak '
                              'kullanmaz; zorluk artık sürpriz değildir.'},
                 {'durum': 'Yeni bir otomobil almayı düşünen biri, satış danışmanının önerisiyle arabanın 15 avantajını kâğıda yazmaya '
                           'çalışıyor; on birinciden sonra zorlanıyor.',
                  'soru': 'Bölümdeki bulgulara göre sonuç ne olabilir?',
                  'secenekler': ['Arabadan çok daha fazla etkilenir ve hemen alır',
                                 'Arabadan eskisine göre daha az etkilenmiş hisseder',
                                 'Avantaj sayısı arttıkça satın alma kararı kesinleşir',
                                 'Bundan sonra sadece fiyat bilgisine göre karar verir'],
                  'dogru': 1,
                  'aciklama': 'Kitapta sayılan paradoksal bulgulardan biri: bir arabanın birçok avantajını listeleyenler arabadan daha az '
                              'etkileniyor.'},
                 {'durum': 'Ailesinde kalp hastalığı öyküsü olan Ayşe ve olmayan Can’dan, rutinlerindeki sekiz riskli davranışı '
                           'listelemeleri isteniyor. İkisi de zorlanıyor.',
                  'soru': 'Schwarz ve ekibinin bulgularına göre kim kendini daha güvende hisseder?',
                  'secenekler': ['Ayşe, çünkü aile öyküsü onu daha temkinli yapar',
                                 'İkisi de tam olarak aynı şekilde güvende hisseder',
                                 'İkisi de kendini eskisinden daha riskli bulur',
                                 'Can, çünkü zorlanmayı güvende olmaya yoruyor'],
                  'dogru': 3,
                  'aciklama': 'Aile öyküsü olmayanlar kullanılabilirlik sezgisini izler: riskli davranış bulmakta zorlanınca kendini '
                              'güvende hisseder. Aile öyküsü olanlar içeriğe (sayıya) odaklanır.'},
                 {'durum': 'Art arda dört başarılı satın alma yapmış bir CEO, yönetim kuruluna yeni ve çok büyük bir satın almanın '
                           '“başarısız olması için hiçbir sebep göremediğini” söylüyor.',
                  'soru': 'Bölüm sonundaki cümlelerden hangisi bu durumu tarif eder?',
                  'secenekler': ['“Başarısızlık aklına kolay gelmiyor; bu onu aşırı özgüvenli yapıyor.”',
                                 '“Dört başarı, beşincinin de kesinlikle başarılı olacağını kanıtlıyor.”',
                                 '“CEO çok fazla casus filmi izlediği için komplo görüyor.”',
                                 '“Medyada az yer bulduğu için bu riski olduğundan büyük görüyor.”'],
                  'dogru': 0,
                  'aciklama': 'Kitaptaki cümle: CEO art arda başarılar yaşadı, başarısızlık aklına kolay gelmiyor; kullanılabilirlik '
                              'önyargısı onu aşırı özgüvenli yapıyor.'},
                 {'durum': 'Bir yatırım komitesi toplantısından önce yöneticiler büyük bir anlaşmayı kutladıkları için çok iyi bir ruh '
                           'halinde ve kendilerini güçlü hissediyorlar. Gündemde riskli bir karar var.',
                  'soru': 'Bölüme göre bu koşullarda ne beklenir?',
                  'secenekler': ['Kararları içerik odaklı ve her zamankinden daha temkinli olur',
                                 'İyi ruh hali risk algısını tamamen ortadan kaldırır',
                                 'Akla gelme kolaylığına göre karar verme eğilimi artar',
                                 'Güç hissi yalnızca konunun bilgili acemilerini etkiler'],
                  'dogru': 2,
                  'aciklama': 'İyi ruh hali ve güçlü hissetmek, insanların içerikten çok kolaylığa göre karar verdiği (“akışa kapıldığı”) '
                              'koşullar arasında sayılıyor; güç hatırlatması sezgiye güveni artırıyor.'}],
  'sorular': [{'soru': 'Kullanılabilirlik sezgisinin kitaptaki tanımı nedir?',
               'secenekler': ['Sıklığı örneklerin akla gelme kolaylığıyla yargılamak',
                              'Sıklığı resmi istatistik tablolarına bakarak tahmin etmek',
                              'Olasılığı stereotipe benzerliğe göre tahmin etmek',
                              'Değeri ilk duyulan sayıya yakın kalarak belirlemek'],
               'dogru': 0,
               'aciklama': 'Kullanılabilirlik sezgisi, sıklığı “örneklerin akla gelme kolaylığına” göre yargılama sürecidir.',
               'zorluk': 1},
              {'soru': 'Kahneman ve Amos’un en verimli yılı hangi yıl ve nerede geçti?',
               'secenekler': ['1969–70, Kudüs (İsrail)',
                              '1979–80, Vancouver (Kanada)',
                              '1974–75, Stanford (ABD)',
                              '1971–72, Eugene (Oregon)'],
               'dogru': 3,
               'aciklama': '1971–72’yi Eugene’de Oregon Araştırma Enstitüsü’nde geçirdiler; ev sahipleri Paul Slovic’ti.',
               'zorluk': 2},
              {'soru': 'Kolaylık izlenimi edinmek için kaç örnek hatırlamak gerekir?',
               'secenekler': ['En az üç farklı örnek', 'Tam olarak altı örnek', 'En az on iki örnek', 'Hiç örnek gerekmez'],
               'dogru': 3,
               'aciklama': 'XUZONLCJM/TAPCERHOB örneğinde olduğu gibi, hiçbir örnek üretmeden hangi kümenin daha çok kelime vereceğini '
                           'hemen biliriz.',
               'zorluk': 1},
              {'soru': 'XUZONLCJM ve TAPCERHOB örneğinde ikinci küme yaklaşık ne kadar fazla olanak sunar?',
               'secenekler': ['Yalnızca iki kat kadar',
                              'Yaklaşık beş kat kadar',
                              '10 kat ya da daha fazla',
                              'Neredeyse aynı sayıda kelime'],
               'dogru': 2,
               'aciklama': 'Yazara göre fark muhtemelen 10 kat ya da daha fazladır.',
               'zorluk': 2},
              {'soru': 'Kitaba göre Hollywood boşanmalarının sıklığını neden abartırız?',
               'secenekler': ['Çünkü bu olaylar dikkat çekicidir ve kolay hatırlanır',
                              'Çünkü gerçekten diğer meslek gruplarından çok daha sıktır',
                              'Çünkü istatistikler bu konuda eksik tutulmaktadır',
                              'Çünkü ünlüler boşanmalarını kendileri duyurmaktadır'],
               'dogru': 0,
               'aciklama': 'Dikkat çeken (salient) olaylar hafızadan kolay getirilir; bu da sıklıklarını abartmamıza yol açar.',
               'zorluk': 1},
              {'soru': 'Yazara göre hangisi bir kullanılabilirlik önyargısı kaynağı DEĞİLDİR?',
               'secenekler': ['Olayın dikkat çekici olması',
                              'Olayın dramatik biçimde yaşanması',
                              'Olayın kişisel deneyim olması',
                              'Olayın gerçekte sık yaşanması'],
               'dogru': 3,
               'aciklama': 'Önyargı kaynakları sıklık DIŞINDA örnek bulmayı kolaylaştıran etkenlerdir; gerçek sıklık kolaylığın meşru '
                           'sebebidir.',
               'zorluk': 2},
              {'soru': 'Eşlerin ev işlerine katkı tahminlerinin toplamı %100’ü neden aşar?',
               'secenekler': ['Herkes kendi çabasını daha net hatırlar',
                              'Eşler katkılarını bilerek ve isteyerek abartır',
                              'Ev işlerinin miktarı objektif olarak ölçülemez',
                              'Soru katılımcılarca sık sık yanlış anlaşılır'],
               'dogru': 0,
               'aciklama': 'Kendi katkılarını diğerininkinden daha net hatırlamaları, yargılanan sıklıkta farka dönüşür.',
               'zorluk': 1},
              {'soru': 'Eş çalışmasındaki önyargının çıkarcı olmadığını gösteren bulgu nedir?',
               'secenekler': ['Eşler kendi katkılarını genelde küçümsedi',
                              'Eşlerin tahminleri neredeyse tamamen birbirine eşitti',
                              'Eşler kavga başlatmadaki paylarını da abarttı',
                              'Eşler katkılarını ayrıntılı biçimde hatırlayamadı'],
               'dogru': 2,
               'aciklama': 'Eşler kavgalara sebep olmadaki paylarını da abarttılar, ancak olumlu sonuçlardaki paylarından daha az.',
               'zorluk': 2},
              {'soru': 'Schwarz’ın deneyinde 12 girişken davranış listeleyenler kendilerini nasıl değerlendirdi?',
               'secenekler': ['6 listeleyenlerden daha girişken',
                              'Değerlendirme yapmayı tümüyle reddetti',
                              '6 listeleyenlerle tamamen aynı düzeyde',
                              '6 listeleyenlerden daha az girişken'],
               'dogru': 3,
               'aciklama': 'Son örnekleri bulmak zor geldiği için akıcılık düştü ve kendilerini daha az girişken değerlendirdiler.',
               'zorluk': 1},
              {'soru': 'Girişken OLMADIKLARI 12 durumu listeleyenlerde ne oldu?',
               'secenekler': ['Kendilerini oldukça girişken buldular',
                              'Kendilerini oldukça uysal biri olarak gördüler',
                              'Değerlendirmelerinde değişiklik olmadı',
                              'Görevi zorlanıp yarıda bıraktılar'],
               'dogru': 0,
               'aciklama': 'Uysal davranış örneklerini kolayca bulamayınca hiç de uysal olmadıkları sonucuna vardılar.',
               'zorluk': 2},
              {'soru': 'Gülümseyen ve kaş çatan katılımcılar deneyinde kaş çatanlar neden kendilerini daha az girişken buldu?',
               'secenekler': ['Kaş çatmak kötü ruh hali yarattığı için',
                              'Kaş çatmak örnek bulmayı zorlaştırdığı için',
                              'Kaş çatanlara daha zor sorular sorulduğu için',
                              'Kaş çatanlar daha az örnek istediği için'],
               'dogru': 1,
               'aciklama': 'Kaş çatmak bilişsel zorlanmaya eşlik eder ve onu artırır; zorlanan katılımcılar örnek bulmakta güçlük çekti.',
               'zorluk': 2},
              {'soru': 'UCLA’daki profesörün deneyinde dersi iyileştirmek için daha fazla öneri listeleyen öğrenciler ne yaptı?',
               'secenekler': ['Derse çok daha düşük puan verdi',
                              'Dersi bırakmayı ciddi biçimde düşündü',
                              'Derse daha yüksek puan verdi',
                              'Öneri listelemeyi açıkça reddetti'],
               'dogru': 2,
               'aciklama': 'Çok sayıda iyileştirme bulmak zor geldiği için ders “o kadar da kötü değil” izlenimi verdi ve puanlar '
                           'yükseldi.',
               'zorluk': 1},
              {'soru': 'Yazar sezgiyi neden “açıklanamayan kullanılamazlık” sezgisi olarak adlandırmayı daha doğru buluyor?',
               'secenekler': ['Çünkü katılımcılar örneklerin hiçbirini doğru hatırlayamıyor',
                              'Çünkü çıkarım, akıcılığın beklenenden kötü olmasına dayanıyor',
                              'Çünkü katılımcılar sonuçlarını araştırmacılara açıklamayı reddediyor',
                              'Çünkü deneyin amacı katılımcılardan gizleniyor'],
               'dogru': 1,
               'aciklama': 'Akıcılık düşüşü beklenenden dik olunca “beklediğimden çok zorlanıyorsam o kadar girişken değilim” çıkarımı '
                           'yapılır; çıkarım bir sürprize dayanır.',
               'zorluk': 3},
              {'soru': 'Fon müziği deneyinde müziğin hatırlamayı zorlaştıracağı söylenenlerde ne oldu?',
               'secenekler': ['12 örnek sonrası kendilerini çok daha az girişken buldular',
                              'Kendilerini 6 örnek listeleyenlerden daha uysal buldular',
                              'Müzik yüzünden neredeyse hiç örnek bulamayıp görevi bıraktılar',
                              '12 ve 6 örnek sonrası aynı derecede girişken değerlendirdiler'],
               'dogru': 3,
               'aciklama': 'Akıcılık deneyimi “açıklandığı” için sezgi olarak kullanılmadı; 12 ve 6 örnek sonrası değerlendirmeler eşitti.',
               'zorluk': 2},
              {'soru': 'Şapkalı çocuk örneği Sistem 1’in hangi özelliğini anlatır?',
               'secenekler': ['Beklentisinin Sistem 2 ile ayarlanabilmesi',
                              'Yüzleri ve kıyafetleri çok hızlı tanıması',
                              'Gördüğü nesneleri kategorilere ayırması',
                              'Çocuklara karşı içgüdüsel olarak korumacı olması'],
               'dogru': 0,
               'aciklama': 'Önceden söylenen bilgi (Sistem 2) beklentiyi ayarlar; çocuğu şapkayla görünce çok daha az şaşırırsınız.',
               'zorluk': 2},
              {'soru': 'Kalp sağlığı çalışmasında aile öyküsü olan öğrenciler nasıl davrandı?',
               'secenekler': ['Kullanılabilirlik sezgisini diğer gruptan daha güçlü uyguladılar',
                              'Görevi diğer gruptan daha çok hafife aldılar',
                              'Hatırladıkları örneklerin içeriğine göre karar verdiler',
                              'Riskli davranışlarını listelemeyi toptan reddettiler'],
               'dogru': 2,
               'aciklama': 'Kişisel ilgisi olanlar örnek sayısını (içeriği) dikkate aldı: çok güvenli davranış hatırlayınca daha güvende, '
                           'çok riskli davranış hatırlayınca daha tehlikede hissettiler.',
               'zorluk': 2},
              {'soru': 'Aşağıdakilerden hangisi insanların “akışa kapıldığı” koşullardan biri DEĞİLDİR?',
               'secenekler': ['Aynı anda emek isteyen başka bir işle uğraşmak',
                              'Depresyon ölçeğinde düşük puan almak',
                              'Konunun gerçek ve deneyimli uzmanı olmak',
                              'Kendini güçlü hissettirilmiş olmak'],
               'dogru': 2,
               'aciklama': 'Liste “gerçek uzmanlar”a karşı “bilgili acemiler”i sayar; gerçek uzmanlık akışa kapılma koşulu değildir.',
               'zorluk': 3},
              {'soru': 'Kitaba göre insanlara güçlü oldukları bir anı hatırlatmanın etkisi nedir?',
               'secenekler': ['Sezgilerine olan güvenlerini artırır',
                              'Daha çok anket yaptırmalarını sağlar',
                              'Risk algılarını belirgin biçimde yükseltir',
                              'Daha çok örnek hatırlamalarını sağlar'],
               'dogru': 0,
               'aciklama': 'Sezgiye güven kısmen kişilik özelliğidir; güç hatırlatması bile sezgiye güveni artırır.',
               'zorluk': 2},
              {'soru': 'Bölüm sonundaki cümlelere göre ev içi kirlilik riskini küçümseyen kişi ne yapmalı?',
               'secenekler': ['Daha çok haber izlemeli',
                              'Kendi deneyimine güvenmeli',
                              'Uzman görüşünü yok saymalı',
                              'İstatistiklere bakmalı'],
               'dogru': 3,
               'aciklama': '“Medyada az haber çıktığı için riski küçümsüyor; bu kullanılabilirlik etkisi. İstatistiklere bakmalı.”',
               'zorluk': 1},
              {'soru': 'Kullanılabilirlik sezgisi hangi genel mekanizmanın bir örneğidir?',
               'secenekler': ['Kayıptan kaçınma', 'Soruların ikamesi', 'Sahiplik etkisi', 'Çerçeveleme etkisi'],
               'dogru': 1,
               'aciklama': 'Sıklık sorusu yerine “örnekler ne kadar kolay geliyor?” sorusu cevaplanır; ikame sistematik hatalar üretir.',
               'zorluk': 1}],
  'kartlar': [{'on': 'Kullanılabilirlik sezgisi (availability heuristic)',
               'arka': 'Bir kategorinin sıklığını, örneklerin akla gelme kolaylığıyla yargılamak.'},
              {'on': 'Eugene yılı',
               'arka': '1971–72; Oregon Araştırma Enstitüsü; ev sahibi Paul Slovic. Kahneman geceleri “Attention and Effort”u yazdı.'},
              {'on': 'XUZONLCJM / TAPCERHOB',
               'arka': 'Hiç kelime üretmeden ikinci kümenin ~10 kat ya da daha çok olanak sunduğunu biliriz: kolaylık izlenimi için örnek '
                       'gerekmez.'},
              {'on': 'Önyargı bulma yöntemi',
               'arka': 'Sıklık dışında örnek bulmayı kolaylaştıran etkenleri listele; her biri potansiyel bir önyargıdır.'},
              {'on': 'Dikkat çeken olaylar', 'arka': 'Ünlü boşanmaları, politik seks skandalları: kolay hatırlanır, sıklıkları abartılır.'},
              {'on': 'Dramatik olaylar',
               'arka': 'Medyada yer bulan uçak kazası ya da yol kenarında yanan araba, kategorinin kullanılabilirliğini geçici olarak '
                       'artırır.'},
              {'on': 'Kişisel deneyim',
               'arka': 'Size olan adli hata, gazetede okuduğunuzdan daha çok adalete güveni sarsar; canlı örnek istatistiği yener.'},
              {'on': 'Direnme soruları',
               'arka': '“Bu inanç birkaç yakın olaydan mı geliyor?” “Tanıdıklarımdan kimse grip olmadı diye mi aşı olmuyorum?”'},
              {'on': '%100’ü aşan katkı',
               'arka': 'Eşlerin/ekip üyelerinin kendi katkı tahminlerinin toplamı %100’ü aşar; herkes kendi çabasını daha net hatırlar.'},
              {'on': 'Önyargı çıkarcı mı?',
               'arka': 'Hayır: eşler kavga başlatmadaki paylarını da abarttı (olumlu sonuçlardakinden daha az).'},
              {'on': 'Schwarz: 6 mı 12 mi?',
               'arka': '12 girişken davranış listeleyenler kendini daha AZ girişken buldu; akıcılık sayıyı yendi.'},
              {'on': 'Tersine örnek', 'arka': '12 “girişken olmadığım” an listeleyenler kendini oldukça girişken buldu.'},
              {'on': 'Gülümseyen / kaş çatan',
               'arka': 'Kaş çatmak zorlanmayı artırdı; kaş çatanlar örnek bulmakta zorlanıp kendini daha az girişken değerlendirdi.'},
              {'on': 'Paradoksal bulgular',
               'arka': 'Çok örnek → bisikleti az kullandığına inan; çok argüman → daha az emin; çok önleme yolu → daha az önlenebilir; çok '
                       'avantaj → arabadan daha az etkilen.'},
              {'on': 'UCLA profesörü', 'arka': 'Daha çok iyileştirme önerisi listeleyen öğrenciler derse daha yüksek puan verdi.'},
              {'on': 'Açıklanamayan kullanılamazlık',
               'arka': 'Belirleyici olan, akıcılığın beklenenden kötü olması (sürpriz). Zorluk açıklanınca etki kaybolur.'},
              {'on': 'Fon müziği deneyi',
               'arka': 'Müziğin hatırlamayı zorlaştıracağı söylenenler 12 ve 6 örnek sonrası kendini eşit derecede girişken buldu.'},
              {'on': 'Şapkalı çocuk',
               'arka': 'Önceden uyarılırsan şaşırmazsın: Sistem 2, Sistem 1’in beklentilerini anında ayarlayabilir.'},
              {'on': 'Kalp sağlığı çalışması',
               'arka': 'Aile öyküsü olmayanlar akıcılığa, olanlar içeriğe göre karar verdi; ilgililer davranışlarının değişeceğini de '
                       'düşündü.'},
              {'on': 'Akışa kapılma koşulları',
               'arka': 'Başka zor iş; iyi ruh hali; düşük depresyon puanı; bilgili acemilik; sezgiye yüksek güven; güçlü (hissettirilmiş) '
                       'olmak.'},
              {'on': 'Güç ve sezgi', 'arka': 'Bush alıntısıyla açılan makale: güç hatırlatması bile sezgiye güveni artırır.'},
              {'on': 'Konuşurken: uçak kazaları',
               'arka': '“İki uçak düştü diye trene geçti. Saçma; risk değişmedi, bu bir kullanılabilirlik önyargısı.”'},
              {'on': 'Konuşurken: ev içi kirlilik', 'arka': '“Medyada az haber olduğu için riski küçümsüyor. İstatistiklere bakmalı.”'},
              {'on': 'Konuşurken: casus filmleri', 'arka': '“Son zamanlarda çok casus filmi izledi, her yerde komplo görüyor.”'},
              {'on': 'Konuşurken: CEO',
               'arka': '“Art arda başarılar yaşadı; başarısızlık aklına kolay gelmiyor. Kullanılabilirlik onu aşırı özgüvenli yapıyor.”'}],
  'gorsel_sorular': []},
 {'id': 'dk24',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Kullanılabilirlik, Duygu ve Risk',
  'alt': 'Ölüm nedenleri, duygu sezgisi, uzman–halk tartışması ve kullanılabilirlik çağlayanları',
  'ozet': 'Kullanılabilirlik, risk algısını derinden çarpıtır: medyada çok yer bulan ölüm nedenleri olduğundan sık, sessiz olanlar '
          'olduğundan nadir sanılır. Slovic’in duygu sezgisi, “Bunu seviyor muyum?” sorusunun “Ne düşünüyorum?” sorusunun yerine geçtiğini '
          'gösterir. Kahneman, risk politikasında Slovic ile Sunstein arasındaki tartışmayı, kullanılabilirlik çağlayanlarını ve olasılık '
          'ihmalini anlatıyor.',
  'dersler': [{'baslik': 'Felaket, kaygı, gevşeme döngüsü: Kunreuther’in gözlemi',
               'metin': 'Ekonomist Howard Kunreuther, kullanılabilirlik etkilerinin felaketlerden sonra sigorta alımı ve koruyucu önlem '
                        'örüntüsünü açıkladığını fark etti. Kurbanlar ve kıl payı kurtulanlar felaketten sonra çok endişelidir. Her büyük '
                        'depremden sonra Kaliforniyalılar bir süre sigorta almakta ve önlem almakta çok titizdir: kazanlarını sabitler, '
                        'bodrum kapılarını sele karşı yalıtır, acil durum malzemelerini düzenli tutarlar. Ama felaketin anısı zamanla '
                        'soluklaşır, endişe ve titizlik de onunla birlikte azalır. Hafızanın bu dinamiği, büyük acil durumlar üzerine '
                        'çalışanların bildiği felaket–kaygı–artan gevşeklik döngülerini açıklar. Kunreuther ayrıca bireylerin ya da '
                        'devletlerin koruyucu önlemlerinin genellikle gerçekten yaşanmış en kötü felakete göre tasarlandığını gözlemledi. '
                        'Firavunlar Mısır’ından beri toplumlar taşan nehirlerin en yüksek su seviyesini kaydedip ona göre hazırlanmış, '
                        'selin bu seviyeyi aşmayacağını varsaymışlardır. Daha kötü bir felaketin görüntüsü kolay akla gelmez.',
               'noktalar': ['Felaketten sonra sigorta ve önlem artar, anı soldukça azalır',
                            'Döngü: felaket → kaygı → artan gevşeklik',
                            'Önlemler yaşanmış en kötü felakete göre tasarlanır',
                            'Firavunlar Mısır’ı: en yüksek su seviyesine göre hazırlık',
                            'Daha kötüsünün görüntüsü kolay akla gelmez'],
               'gorseller': []},
              {'baslik': 'Ölüm nedenleri araştırması: medya algıyı nasıl çarpıtır',
               'metin': 'Eugene’deki Paul Slovic, uzun süreli çalışma arkadaşı Sarah Lichtenstein ve eski öğrencileri Baruch Fischhoff, '
                        'halkın risk algısı üzerine çığır açan çalışmalar yaptı. Katılımcılara diyabet–astım ya da felç–kazalar gibi ölüm '
                        'nedeni çiftleri soruldu: hangisi daha sık, oran ne? Yargılar dönemin sağlık istatistikleriyle karşılaştırıldı. '
                        'Felç, tüm kazaların toplamının neredeyse iki katı ölüme yol açtığı hâlde katılımcıların %80’i kaza ölümünü daha '
                        'olası buldu. Hortumlar astımdan daha sık öldürücü sanıldı, oysa astım 20 kat daha fazla ölüme yol açıyordu. '
                        'Yıldırım çarpması botulizmden daha az olası sanıldı, oysa 52 kat daha sıktı. Hastalıktan ölüm kaza ölümünden 18 '
                        'kat olasıyken ikisi yaklaşık eşit sanıldı. Kaza ölümü diyabetten 300 kattan fazla olası sanıldı, gerçek oran ise '
                        '1’e 4’tü.',
               'noktalar': ['Felç ≈ tüm kazaların 2 katı; ama %80 kazayı daha olası buldu',
                            'Astım hortumdan 20 kat ölümcül; hortum daha sık sanıldı',
                            'Yıldırım botulizmden 52 kat sık; daha az olası sanıldı',
                            'Hastalık kazadan 18 kat olası; eşit sanıldı',
                            'Kaza diyabetten 300+ kat sanıldı; gerçek oran 1:4'],
               'gorseller': []},
              {'baslik': 'Kafamızdaki dünya gerçeğin kopyası değildir',
               'metin': 'Ders açık: ölüm nedenlerine dair tahminler medyanın haber yapma biçimiyle çarpıtılır. Haberler de yeniliğe ve '
                        'dokunaklılığa doğru yanlıdır. Medya sadece halkın neyle ilgilendiğini şekillendirmez, halk tarafından da '
                        'şekillendirilir; editörler belirli konuların ve görüşlerin geniş yer bulması yönündeki talebi görmezden gelemez. '
                        'Botulizm gibi sıra dışı olaylar orantısız ilgi görür ve gerçekte olduklarından daha az sıra dışı algılanır. '
                        'Yazara göre kafamızdaki dünya gerçekliğin kesin bir kopyası değildir; olayların sıklığına dair beklentilerimiz, '
                        'maruz kaldığımız mesajların yaygınlığı ve duygusal yoğunluğuyla çarpıtılır. Ölüm nedeni tahminleri, çağrışım '
                        'hafızasındaki fikir aktivasyonunun neredeyse doğrudan bir temsilidir ve ikamenin iyi bir örneğidir.',
               'noktalar': ['Medya haberleri yeniliğe ve dokunaklılığa yanlıdır',
                            'Medya halkı şekillendirir, halk da medyayı',
                            'Sıra dışı olaylar (botulizm) daha az sıra dışı sanılır',
                            'Sıklık beklentisi = mesajların yaygınlığı + duygusal yoğunluğu'],
               'gorseller': []},
              {'baslik': 'Duygu sezgisi (affect heuristic) ve Damasio',
               'metin': 'Slovic ve ekibi daha derin bir şey gördü: çeşitli risklere dair fikirlerin akla gelme kolaylığı ile bu risklere '
                        'duygusal tepkiler birbirinden ayrılamaz biçimde bağlıdır. Korkutucu düşünceler ve görüntüler özellikle kolay akla '
                        'gelir; akıcı ve canlı tehlike düşünceleri de korkuyu büyütür. Slovic sonunda duygu sezgisi kavramını geliştirdi: '
                        'insanlar duygularına danışarak yargıda bulunur ve karar verir: Bunu seviyor muyum? Nefret ediyor muyum? Ne kadar '
                        'güçlü hissediyorum? Hayatın pek çok alanında insanlar duygularını ve yaklaşma–kaçınma eğilimlerini doğrudan '
                        'yansıtan görüş ve seçimler yapar, çoğu zaman bunu fark etmeden. Duygu sezgisi bir ikame örneğidir: kolay sorunun '
                        '(“Bu konuda ne hissediyorum?”) cevabı çok daha zor bir sorunun (“Bu konuda ne düşünüyorum?”) cevabı yerine geçer. '
                        'Slovic görüşlerini nörobilimci Antonio Damasio’nun çalışmalarına bağladı: Damasio’ya göre sonuçlara dair duygusal '
                        'değerlendirmeler ve bunlara eşlik eden bedensel durumlar karar vermede merkezi rol oynar. Karar öncesinde uygun '
                        'duyguları göstermeyen insanlar, örneğin beyin hasarı yüzünden, iyi karar verme yeteneğinde de bozulma gösterir. '
                        'Kötü sonuçlardan “sağlıklı bir korku” duyamamak felaket bir kusurdur.',
               'noktalar': ['Kolay akla gelme ile duygusal tepki iç içe',
                            'Duygu sezgisi: “Seviyor muyum, nefret mi ediyorum?”',
                            'İkame: “Ne hissediyorum?” → “Ne düşünüyorum?” yerine',
                            'Damasio: duygular ve bedensel durumlar kararı yönlendirir',
                            'Uygun duygu yoksa karar kalitesi bozulur (“sağlıklı korku”)'],
               'gorseller': []},
              {'baslik': 'Duygusal kuyruk rasyonel köpeği sallar: teknoloji deneyi',
               'metin': 'Slovic’in ekibi su florlama, kimya tesisleri, gıda koruyucuları ve otomobil gibi teknolojilere dair görüşleri '
                        'araştırdı ve katılımcılardan bunların faydalarını ve risklerini değerlendirmelerini istedi. Deneyin en iyi kısmı '
                        'sonra geldi: katılımcılar çeşitli teknolojilerin lehine kısa metinler okudu. Bazı metinler teknolojinin çok '
                        'sayıda faydasını, bazıları risklerinin düşüklüğünü vurguluyordu. Mesajlar teknolojilerin duygusal çekiciliğini '
                        'değiştirdi. Çarpıcı bulgu şuydu: faydaları öven mesajı okuyanlar, risk hakkında hiçbir yeni kanıt almadıkları '
                        'hâlde, teknolojinin risklerine dair inançlarını da değiştirdi; artık daha çok sevdikleri teknoloji daha az riskli '
                        'görünüyordu. Benzer biçimde sadece risklerin hafif olduğu söylenenler faydalar hakkında da daha olumlu düşünmeye '
                        'başladı. Psikolog Jonathan Haidt’in başka bir bağlamda dediği gibi: “Duygusal kuyruk rasyonel köpeği sallar.” '
                        'Duygu sezgisi gerçeklikten çok daha düzenli bir dünya yaratır: iyi teknolojilerin maliyeti az, kötülerin hiç '
                        'faydası yoktur ve bütün kararlar kolaydır. Gerçek dünyada ise çoğu zaman faydalar ile maliyetler arasında acı '
                        'ödünleşimlerle karşılaşırız.',
               'noktalar': ['Teknolojiler: su florlama, kimya tesisleri, gıda koruyucuları, otomobil',
                            'Fayda mesajı → risk algısı da düştü (yeni kanıt olmadan)',
                            'Düşük risk mesajı → fayda algısı da arttı',
                            'Haidt: “Duygusal kuyruk rasyonel köpeği sallar”',
                            'Gerçek dünyada fayda ile maliyet arasında ödünleşim vardır'],
               'gorseller': []},
              {'baslik': 'Halk ve uzmanlar: Slovic’in bakışı',
               'metin': 'Slovic’in çizdiği “Bay ve Bayan Vatandaş” portresi pek iltifat edici değildir: akıldan çok duyguyla yönlenen, '
                        'önemsiz ayrıntılarla kolayca etkilenen ve düşük olasılıklar ile ihmal edilebilir düşüklükteki olasılıklar '
                        'arasındaki farka yeterince duyarlı olmayan biri. Uzmanlar sayılarla çok daha iyidir ve aynı önyargıları daha '
                        'hafif biçimde gösterir, ama risk yargıları çoğu zaman halktan farklılaşır. Slovic bu farkın bir kısmının gerçek '
                        'bir değer çatışmasını yansıttığını vurgular. Uzmanlar riski çoğunlukla kaybedilen hayat (ya da yaşam yılı) '
                        'sayısıyla ölçer; halk ise “iyi ölümler” ile “kötü ölümler” arasında, ya da rastgele kaza ölümleri ile kayak gibi '
                        'gönüllü etkinliklerde olan ölümler arasında ayrım yapar. Sadece vaka sayan istatistikler bu meşru ayrımları '
                        'gözden kaçırır. Slovic’e göre halkın risk kavrayışı uzmanlarınkinden daha zengindir; bu yüzden uzmanların '
                        'yönetmesi ve görüşlerinin sorgusuz kabul edilmesi fikrine güçlü biçimde karşı çıkar: “Her iki taraf da diğerinin '
                        'içgörüsüne ve zekâsına saygı duymalı.”',
               'noktalar': ['Halk: duyguyla yönlenir, ayrıntıyla etkilenir, düşük olasılıkları ayırt edemez',
                            'Uzmanlar: sayılarda üstün, önyargıları daha hafif',
                            'Değer çatışması: uzman hayat sayar, halk “iyi/kötü ölüm” ayırır',
                            'Gönüllü (kayak) ve rastgele ölümler farklı algılanır',
                            '“Her iki taraf da diğerinin zekâsına saygı duymalı”'],
               'gorseller': []},
              {'baslik': '“Risk” nesnel değildir: tanımlamak bir güç gösterisidir',
               'metin': 'Slovic, risk politikasının tek başına uzmanlara bırakılmaması için uzmanlığın temelini de sorguladı: riskin '
                        'nesnel olduğu fikrini. Ona göre “risk” zihnimizden ve kültürümüzden bağımsız olarak “dışarıda” ölçülmeyi bekleyen '
                        'bir şey değildir. İnsanlar hayatın tehlikeleri ve belirsizlikleriyle başa çıkmak için risk kavramını icat '
                        'etmiştir; tehlikeler gerçektir ama “gerçek risk” ya da “nesnel risk” diye bir şey yoktur. Bunu göstermek için '
                        'havaya zehirli madde salınmasıyla ilişkili ölüm riskini tanımlamanın, “milyon kişi başına ölüm”den “üretilen '
                        'milyon dolarlık ürün başına ölüm”e uzanan dokuz yolunu sıralar. Riskin değerlendirilmesi ölçü seçimine bağlıdır '
                        've bu seçim bir sonucu tercih etme isteğiyle yapılmış olabilir. Slovic’in vardığı sonuç: “Riski tanımlamak bu '
                        'yüzden bir güç egzersizidir.” Yazar, yargı psikolojisi deneylerinden bu kadar çetrefil politika sorularına '
                        'varılmasını şaşırtıcı bulsa da politikanın sonunda insanlarla, onların ne istediği ve neyin onlar için iyi '
                        'olduğuyla ilgili olduğunu hatırlatır.',
               'noktalar': ['Slovic: “gerçek risk” ya da “nesnel risk” yoktur',
                            'Risk, tehlikeyle başa çıkmak için icat edilmiş bir kavram',
                            'Zehirli madde salınımı riskinin 9 farklı tanımı',
                            'Ölçü seçimi istenen sonuca göre yapılabilir',
                            '“Riski tanımlamak bir güç egzersizidir”'],
               'gorseller': []},
              {'baslik': 'Sunstein’ın karşı görüşü: uzmanlar popülizme karşı set',
               'metin': 'Kahneman’ın çok beğendiği bir başka dostu, ABD’nin önde gelen hukuk akademisyenlerinden Cass Sunstein, '
                        'uzman–vatandaş meselesinde Slovic’e keskin biçimde karşı çıkar ve uzmanları “popülist” aşırılıklara karşı bir set '
                        'olarak savunur. Sunstein’a göre ABD’deki düzenleme sistemi önceliklerini çok kötü belirler; bu, dikkatli nesnel '
                        'analizden çok kamuoyu baskısına tepkiyi yansıtır. Risk düzenlemesi ve risk azaltmaya yönelik devlet müdahalesi, '
                        'maliyet ve faydaların rasyonel tartılmasıyla yönlendirilmelidir; bunun doğal birimleri kurtarılan hayat sayısı '
                        '(ya da gençleri kurtarmaya daha çok ağırlık veren kurtarılan yaşam yılı) ve ekonomiye dolar cinsinden maliyettir. '
                        'Kötü düzenleme hem hayatları hem parayı israf eder; ikisi de nesnel olarak ölçülebilir. Sunstein, riskin öznel '
                        'olduğu argümanına ikna olmamıştır; bilimin, uzmanlığın ve dikkatli müzakerenin nesnellik sağlayabileceğine '
                        'inanır. Ona göre risklere yanlı tepkiler kamu politikasındaki tutarsız ve yanlış önceliklerin önemli bir '
                        'kaynağıdır; yasa koyucular hem siyasi hassasiyetten hem de aynı bilişsel önyargılara sahip oldukları için '
                        'vatandaşların akıl dışı kaygılarına fazla duyarlı olabilir.',
               'noktalar': ['Sunstein uzmanları popülist aşırılıklara karşı set olarak görür',
                            'ABD düzenlemesi öncelikleri kötü belirliyor (kamuoyu baskısı)',
                            'Ölçü: kurtarılan hayat / yaşam yılı ve dolar maliyeti',
                            'Risk nesnel ölçülebilir: bilim, uzmanlık, müzakere',
                            'Yasa koyucular aynı önyargılara sahip ve baskıya açık'],
               'gorseller': []},
              {'baslik': 'Kullanılabilirlik çağlayanı (availability cascade)',
               'metin': 'Sunstein ve hukukçu Timur Kuran, önyargıların politikaya akış mekanizmasına bir ad verdiler: kullanılabilirlik '
                        'çağlayanı. Onlara göre sosyal bağlamda “bütün sezgiler eşittir ama kullanılabilirlik diğerlerinden daha eşittir.” '
                        'Burada kullanılabilirlik sıklık dışı yargılar için de kullanılır: bir fikrin önemi çoğu zaman o fikrin akla gelme '
                        'akıcılığıyla (ve duygusal yüküyle) yargılanır. Çağlayan, görece küçük bir olayın medya haberleriyle başlayıp '
                        'kamusal paniğe ve büyük çaplı devlet müdahalesine uzanabilen, kendi kendini besleyen bir olaylar zinciridir. Bir '
                        'risk haberi halkın bir kesiminin ilgisini çeker, insanlar tedirgin olur; bu duygusal tepki başlı başına haber '
                        'olur, daha çok habere ve daha çok kaygıya yol açar. Döngü bazen sürekli endişe verici haber akışı sağlamaya '
                        'çalışan “kullanılabilirlik girişimcileri” tarafından bilerek hızlandırılır. Medya dikkat çekici manşetler için '
                        'yarıştıkça tehlike abartılır. Korkuyu yatıştırmaya çalışan bilim insanları az ilgi görür ve ilginin çoğu '
                        'düşmancadır; tehlikenin abartıldığını söyleyen herkes “iğrenç bir örtbas” ile ilişkilendirilir. Konu herkesin '
                        'aklında olduğu için siyasi önem kazanır ve siyasi sistemin tepkisi kamu duygusunun yoğunluğuyla yönlenir. '
                        'Çağlayan öncelikleri yeniden belirlemiştir; diğer riskler ve kaynakların kamu yararına kullanılabileceği diğer '
                        'yollar arka plana düşer.',
               'noktalar': ['Kuran ve Sunstein: “kullanılabilirlik diğerlerinden daha eşittir”',
                            'Fikrin önemi, akla gelme akıcılığı ve duygusal yüküyle yargılanır',
                            'Zincir: haber → kaygı → daha çok haber → panik → devlet müdahalesi',
                            '“Kullanılabilirlik girişimcileri” akışı bilerek besler',
                            'Yatıştırmaya çalışan bilim insanları “örtbasçı” sayılır'],
               'gorseller': []},
              {'baslik': 'Love Canal ve Alar: iki tartışmalı çağlayan',
               'metin': 'Love Canal’da 1979’un yağışlı mevsiminde gömülü zehirli atıklar açığa çıktı; su standart sınırların çok üstünde '
                        'kirlendi ve kötü bir koku yayıldı. Öfkeli ve korkmuş sakinlerden Lois Gibbs ilgiyi canlı tutmak için özellikle '
                        'etkindi. Çağlayan standart senaryoyla ilerledi: zirvede her gün Love Canal haberleri çıkıyor, tehlikenin '
                        'abartıldığını söyleyen bilim insanları görmezden geliniyor ya da susturuluyordu; ABC News “The Killing Ground” '
                        'adlı bir program yayımladı, meclisin önünde boş bebek tabutları taşındı. Çok sayıda sakin devlet masrafıyla '
                        'taşındı ve zehirli atık kontrolü 1980’lerin baş çevre sorunu oldu. Temizliği zorunlu kılan CERCLA yasası bir '
                        'Süperfon kurdu ve önemli bir başarı sayılıyor; ama pahalıydı ve bazılarına göre aynı para başka önceliklere '
                        'harcansa çok daha fazla hayat kurtarabilirdi. Sağlığa gerçek zarar iddiaları kanıtlanmış görünmüyor; Kuran ve '
                        'Sunstein olayı neredeyse bir sahte-olay gibi yazdı, çevreciler ise hâlâ “Love Canal felaketi” diyor. 1989’daki '
                        'Alar olayında da görüşler bölünmüş. Alar, elmaların büyümesini düzenleyip görünüşünü iyileştirmek için '
                        'püskürtülen bir kimyasaldı. Korku, devasa dozlarda tüketildiğinde fare ve sıçanlarda kanserli tümörlere yol '
                        'açtığı haberleriyle başladı. Konu gündemi sardı; aktris Meryl Streep Kongre’de ifade verdi. Elma sektörü büyük '
                        'zarar gördü; bir vatandaş elma suyunu lavaboya dökmenin mi zehirli atık sahasına götürmenin mi daha güvenli '
                        'olduğunu sordu. Üretici ürünü geri çekti, FDA yasakladı. Sonraki araştırmalar maddenin olası kanserojen olarak '
                        'çok küçük bir risk taşıyabileceğini doğruladı; ama olay küçük bir soruna devasa bir aşırı tepkiydi. Daha az '
                        'sağlıklı elma tüketildiği için olayın halk sağlığına net etkisi muhtemelen olumsuzdu.',
               'noktalar': ['Love Canal (1979): gömülü atık, Lois Gibbs, “The Killing Ground”, bebek tabutları',
                            'Sonuç: tahliye, CERCLA ve Süperfon; sağlık zararı kanıtlanmış görünmüyor',
                            'Alar (1989): elmaya püskürtülen kimyasal; devasa dozda kemirgenlerde tümör',
                            'Meryl Streep Kongre’de; üretici geri çekti, FDA yasakladı',
                            'Net etki muhtemelen olumsuz: daha az elma tüketildi'],
               'gorseller': []},
              {'baslik': 'Olasılık ihmali ve terörizm',
               'metin': 'Alar hikâyesi zihnimizin küçük risklerle başa çıkmadaki temel bir sınırını gösterir: onları ya tamamen görmezden '
                        'geliriz ya da çok fazla ağırlık veririz; arası yok. Partiden geç kalan genç kızını bekleyen her ebeveyn bu '
                        'duyguyu bilir: aslında (neredeyse) endişelenecek bir şey olmadığını bilirsiniz ama felaket görüntülerinin '
                        'aklınıza gelmesine engel olamazsınız. Slovic’in savunduğu gibi endişenin miktarı zarar olasılığına yeterince '
                        'duyarlı değildir; payı, yani haberde gördüğünüz trajik hikâyeyi hayal edersiniz, paydayı düşünmezsiniz. Sunstein '
                        'bu örüntüye “olasılık ihmali” (probability neglect) adını verdi. Olasılık ihmali ile çağlayanların sosyal '
                        'mekanizmalarının birleşimi küçük tehditlerin kaçınılmaz olarak aşırı abartılmasına yol açar. Yazara göre bugünün '
                        'dünyasında kullanılabilirlik çağlayanı yaratma sanatının en önemli uygulayıcıları teröristlerdir. 11 Eylül gibi '
                        'birkaç korkunç istisna dışında terör saldırılarındaki kayıplar diğer ölüm nedenlerine göre çok azdır. Yoğun terör '
                        'kampanyalarının hedefi olan İsrail gibi ülkelerde bile haftalık kayıp sayısı neredeyse hiçbir zaman trafik '
                        'ölümlerine yaklaşmadı. Fark, iki riskin kullanılabilirliğindedir; medyada sonsuz tekrarlanan dehşet verici '
                        'görüntüler herkesi diken üstünde tutar. Yazar kendi deneyiminden, kendini tam bir sükûnete ikna etmenin zor '
                        'olduğunu söylüyor: terörizm doğrudan Sistem 1’e konuşur.',
               'noktalar': ['Küçük riskler: ya tamamen yok sayılır ya da aşırı ağırlık verilir',
                            'Geç kalan genç kız: payı (trajik hikâye) görürüz, paydayı değil',
                            'Sunstein: olasılık ihmali (probability neglect)',
                            'İsrail’de haftalık terör kayıpları trafik ölümlerine neredeyse hiç yaklaşmadı',
                            'Terörizm doğrudan Sistem 1’e konuşur'],
               'gorseller': []},
              {'baslik': 'Kahneman’ın sentezi ve “Kullanılabilirlik çağlayanları üzerine konuşurken”',
               'metin': 'Kahneman iki dostu arasındaki tartışmada nerede duruyor? Kullanılabilirlik çağlayanları gerçektir ve kamu '
                        'kaynaklarının dağılımında öncelikleri şüphesiz çarpıtır. Sunstein, karar vericileri kamuoyu baskısından '
                        'yalıtacak, kaynakların bütün riskleri ve kaynakları geniş açıdan gören tarafsız uzmanlarca dağıtılacağı '
                        'mekanizmalar arar. Slovic ise uzmanlara daha az, halka biraz daha çok güvenir ve uzmanları halkın duygularından '
                        'yalıtmanın halkın reddedeceği politikalar üreteceğini, bunun demokraside imkânsız bir durum olduğunu söyler. '
                        'Yazar ikisine de katılıyor. Akıl dışı korkuların ve çağlayanların risk politikasına etkisinden Sunstein gibi '
                        'rahatsız; ama Slovic gibi yaygın korkuların, akıl dışı olsalar bile, politika yapıcılarca göz ardı edilmemesi '
                        'gerektiğine inanıyor. Rasyonel olsun ya da olmasın korku acı verir ve insanı zayıflatır; politika yapıcılar halkı '
                        'sadece gerçek tehlikelerden değil korkudan da korumaya çalışmalıdır. Çağlayanların uzun vadeli bir faydası da '
                        'olabilir: risk sınıflarına dikkat çekip risk azaltma bütçesini büyütebilirler; Love Canal zehirli atığa aşırı '
                        'kaynak ayrılmasına yol açmış olabilir ama çevre kaygılarının öncelik düzeyini de yükseltti. Demokrasi kaçınılmaz '
                        'olarak dağınıktır; psikoloji, uzmanların bilgisini halkın duygu ve sezgileriyle birleştiren risk politikalarının '
                        'tasarımına bilgi sağlamalıdır. Bölüm sonu cümleleri: büyük faydası olup hiç maliyeti olmayan bir yenilik hakkında '
                        'coşkuyla konuşan biri için duygu sezgisinden şüphelenin; medya ve halkın şişirdiği, ekranları kaplayan bir '
                        '“olmayan olay” bir kullanılabilirlik çağlayanıdır.',
               'noktalar': ['Sunstein: karar vericileri kamuoyu baskısından yalıt',
                            'Slovic: halkın reddedeceği politika demokraside imkânsız',
                            'Kahneman ikisine de katılıyor: korku da politika konusudur',
                            'Çağlayanların faydası olabilir: risk bütçesini ve dikkati artırır',
                            '“Faydası büyük, maliyeti yok” coşkusu → duygu sezgisi şüphesi',
                            '“Medyanın şişirdiği olmayan olay” → kullanılabilirlik çağlayanı'],
               'gorseller': []}],
  'puf': ['Bir riskin büyüklüğünü düşünürken haberde gördüğün trajik hikâyeyi (payı) değil, o riskin kaç kişiden kaçında gerçekleştiğini '
          '(paydayı) sor.',
          'Bir felaketten hemen sonra aldığın önlemleri anı soldukça bırakma eğiliminde olduğunu bil; sigorta ve acil durum hazırlığını '
          'takvime bağla.',
          'Önlemlerini sadece “şimdiye kadar yaşanan en kötü”ye göre değil, daha kötüsünün olabileceğini varsayarak planla.',
          'Bir yatırımı ya da ürünü çok sevdiğinde risklerini olduğundan düşük görme eğiliminde olduğunu hatırla; fayda ve riski ayrı ayrı '
          'yaz.',
          '“Büyük faydası var, hiç maliyeti yok” cümlesini duyduğunda (kendinden bile) duygu sezgisinden şüphelen.',
          'Bir şirket hakkında çok olumlu bir haber okuduysan, riskleri hakkındaki görüşünün de yeni kanıt olmadan değişmiş olabileceğini '
          'kontrol et.',
          'Gündemi sarmış bir korku haberi gördüğünde, haberin kendisinin mi yoksa insanların tepkisinin mi haber olduğunu ayırt et.',
          'Bir riski yatıştırmaya çalışan uzmanları otomatik olarak “örtbasçı” sayma; kanıtlarına bak.',
          'Risk kıyaslarken “hangisi daha çok konuşuluyor?” değil, “hangisi daha çok can alıyor?” diye sor (ör. trafik vs terör).',
          'Bir risk ölçüsünü değerlendirirken hangi tanımın (kişi başı, yıl başı, ürün başı) seçildiğine ve neden seçildiğine dikkat et.',
          'Korkuyu akıl dışı bulsan bile ciddiye al; yazara göre korku gerçek bir acıdır ve yönetilmesi gerekir.',
          'Medyada az yer bulan sessiz riskleri (felç, diyabet, astım gibi) düzenli olarak gerçek istatistiklerle karşılaştır.'],
  'senaryolar': [{'durum': 'Bölgende büyük bir sel oldu. Komşuların hemen sel sigortası yaptırdı. Üç yıl sonra çoğu poliçeyi yenilemedi; '
                           '“artık öyle bir şey olmaz” diyorlar.',
                  'soru': 'Bölüme göre bu örüntüyü en iyi ne açıklar?',
                  'secenekler': ['Selin anısı soldukça kaygı ve titizlik de azalıyor',
                                 'Sel riskinin bölgede gerçekten ortadan kalkmış olması',
                                 'Sigorta şirketlerinin primleri bilerek artırması',
                                 'Komşuların selin tekrarlamayacağını hesaplamış olması'],
                  'dogru': 0,
                  'aciklama': 'Kunreuther’in gözlemi: felaketten sonra önlem alınır, anı soldukça endişe ve titizlik azalır. '
                              'Felaket–kaygı–gevşeklik döngüsü hafızanın dinamiğiyle açıklanır.'},
                 {'durum': 'Bir arkadaşın, havada asılı kalan teleferik kazası haberlerinden sonra kayak tatilini iptal ediyor ama her gün '
                           'emniyet kemeri takmadan araç kullanıyor.',
                  'soru': 'Bu tutarsızlığı bölümle en iyi hangisi açıklar?',
                  'secenekler': ['Kayak gerçekten trafikten çok daha tehlikeli bir etkinliktir',
                                 'Dramatik ve medyatik riskler, sessiz risklerden sık sanılır',
                                 'Emniyet kemeri kısa yolculuklarda koruma sağlamaz zaten',
                                 'Arkadaşın riskleri istatistiklere göre dikkatle tartıyor'],
                  'dogru': 1,
                  'aciklama': 'Ölüm nedenleri araştırmasındaki gibi, medyada çok yer bulan dramatik ölümler olduğundan sık, sessiz riskler '
                              'olduğundan nadir algılanır.'},
                 {'durum': 'Bir yatırımcı, çok heyecan duyduğu yeni bir teknoloji şirketinin sunumunu izledi. Sunum sadece faydaları '
                           'anlatıyordu ama yatırımcı artık şirketin risklerinin de “çok düşük” olduğunu düşünüyor.',
                  'soru': 'Slovic’in deneyine göre ne oldu?',
                  'secenekler': ['Sunum risklere dair gizli ama güçlü kanıtlar içeriyordu',
                                 'Yatırımcı riskleri analiz edip düşük buldu',
                                 'Fayda mesajı, kanıt olmadan risk algısını da düşürdü',
                                 'Teknoloji şirketlerinin riski genelde düşüktür'],
                  'dogru': 2,
                  'aciklama': 'Faydaları öven mesajı okuyanlar, yeni kanıt almadan risk inançlarını da değiştirdi. “Duygusal kuyruk '
                              'rasyonel köpeği sallar.”'},
                 {'durum': 'Bir belediye meclisinde hava kirliliğiyle ilgili riskin nasıl raporlanacağı tartışılıyor: bir grup “kişi '
                           'başına ölüm”, diğer grup “üretim birimi başına ölüm” ölçüsünü savunuyor.',
                  'soru': 'Slovic’in görüşüne göre bu tartışmada ne oluyor?',
                  'secenekler': ['Ölçü seçimi sonucu etkilediği için bir güç mücadelesi var',
                                 'Sadece biri doğru, nesnel ölçüdür; diğeri tamamen hatalıdır',
                                 'Hangi ölçünün seçildiği sonucu hiçbir biçimde etkilemez',
                                 'Bu tür teknik tartışmalar halkı hiç ilgilendirmez'],
                  'dogru': 0,
                  'aciklama': 'Slovic’e göre risk değerlendirmesi ölçü seçimine bağlıdır ve seçim istenen sonuca göre yapılabilir: “Riski '
                              'tanımlamak bir güç egzersizidir.”'},
                 {'durum': 'Bir gıda katkı maddesi hakkında çıkan tek bir haber sosyal medyada patladı; ünlüler paylaşım yaptı, haber '
                           'kanalları her gün konuyu işliyor. Maddeyi savunan bir toksikoloğa “kimden para aldın?” diye saldırılıyor ve '
                           'meclis acil yasak tartışıyor.',
                  'soru': 'Bu süreç bölümdeki hangi kavrama karşılık gelir?',
                  'secenekler': ['Çapalama ve yetersiz ayarlama',
                                 'Kullanılabilirlik çağlayanı',
                                 'Ortalamaya doğru gerileme',
                                 'Sıcak el (hot hand) yanılgısı'],
                  'dogru': 1,
                  'aciklama': 'Küçük bir haberle başlayıp kaygı, daha çok haber, yatıştırmaya çalışanların “örtbasçı” sayılması ve siyasi '
                              'müdahaleyle süren kendi kendini besleyen zincir, kullanılabilirlik çağlayanıdır.'},
                 {'durum': 'Kızın gece yarısı eve dönmedi ve telefonu kapalı. Kızının büyük ihtimalle arkadaşında olduğunu biliyorsun ama '
                           'aklına sürekli haberde gördüğün korkunç olaylar geliyor.',
                  'soru': 'Bölüme göre burada işleyen mekanizma nedir?',
                  'secenekler': ['Zihin olasılığı doğru hesaplayıp riski gerçekten yüksek buluyor',
                                 'Endişe, zarar olasılığından çok trajik hikâyeye bağlı',
                                 'Haberler gerçek riski doğru ve dengeli biçimde yansıtıyor',
                                 'Ebeveynler küçük riskleri her zaman yok sayar'],
                  'dogru': 1,
                  'aciklama': 'Slovic’e göre endişenin miktarı olasılığa yeterince duyarlı değildir: payı (trajik hikâye) hayal ederiz, '
                              'paydayı düşünmeyiz. Sunstein buna olasılık ihmali diyor.'},
                 {'durum': 'Bir arkadaşın, şirketinin yeni ürününün “müthiş faydaları olduğunu ve hiçbir dezavantajı bulunmadığını” '
                           'coşkuyla anlatıyor.',
                  'soru': 'Bölüm sonundaki cümleye göre ne düşünmelisin?',
                  'secenekler': ['Ürün gerçekten kusursuzdur, çünkü arkadaşın içeriden biliyor',
                                 'Coşkulu anlatım ürünün başarısız olacağını gösterir',
                                 'Duygu sezgisi devrede olabilir; maliyetleri ayrıca sor',
                                 'Faydaları abartıyorsa riskleri de kesin abartıyordur'],
                  'dogru': 2,
                  'aciklama': '“Büyük faydası olan ve hiç maliyeti olmayan bir yenilik hakkında coşkuyla konuşuyor. Duygu sezgisinden '
                              'şüpheleniyorum.” Gerçek dünyada fayda ve maliyet arasında ödünleşim vardır.'},
                 {'durum': 'Bir ülke, terör korkusu yüzünden güvenlik harcamalarını büyük ölçüde artırıp trafik güvenliği bütçesini '
                           'kısıyor. Oysa trafik kazaları her hafta terörden çok daha fazla can alıyor.',
                  'soru': 'Kahneman’ın sentezine göre bu durumda hangisi doğrudur?',
                  'secenekler': ['Korku akıl dışıysa politika yapıcılar onu tamamen yok saymalı',
                                 'Çağlayan öncelikleri çarpıtıyor; ama korku da yönetilmeli',
                                 'Terör korkusu doğru risk ölçüsünün en iyi göstergesidir',
                                 'Trafik ölümleri haber olmadığı için aslında önemsizdir'],
                  'dogru': 1,
                  'aciklama': 'Çağlayanlar öncelikleri çarpıtır (Sunstein); ama yazara göre korku acı verir ve politika yapıcılar halkı '
                              'sadece gerçek tehlikelerden değil korkudan da korumalıdır (Slovic).'}],
  'sorular': [{'soru': 'Kunreuther’e göre koruyucu önlemler genellikle neye göre tasarlanır?',
               'secenekler': ['Bilimsel olarak öngörülen en kötü senaryoya göre',
                              'Sigorta şirketlerinin istediği seviyeye göre',
                              'Komşu ülkelerin uyguladığı standartlara göre',
                              'Gerçekten yaşanmış en kötü felakete göre'],
               'dogru': 3,
               'aciklama': 'Önlemler genellikle gerçekten yaşanmış en kötü felakete yetecek biçimde tasarlanır; daha kötüsünün görüntüsü '
                           'kolay akla gelmez.',
               'zorluk': 1},
              {'soru': 'Firavunlar Mısır’ı örneği neyi gösterir?',
               'secenekler': ['Hazırlığın görülmüş en yüksek su seviyesine göre yapıldığını',
                              'Eski toplumların sel riskini hiç önemsemediğini',
                              'Nehir taşkınlarının her yıl neredeyse aynı seviyede kaldığını',
                              'Taşkın kayıtlarının güvenilmez biçimde ve eksik tutulduğunu'],
               'dogru': 0,
               'aciklama': 'Toplumlar en yüksek su seviyesini kaydedip selin onu aşmayacağını varsayarak hazırlanmıştır.',
               'zorluk': 2},
              {'soru': 'Slovic ve arkadaşlarının araştırmasında felç ve kazalar için hangisi doğrudur?',
               'secenekler': ['Kazalar felçten iki kat fazla ölüme yol açıyordu',
                              'İkisi gerçekte yaklaşık eşit sayıda ölüme yol açıyordu',
                              'Felç kazaların toplamının neredeyse iki katı ölümcüldü',
                              'Katılımcıların %80’i felç ölümünü kazalardan daha olası buldu'],
               'dogru': 2,
               'aciklama': 'Felç tüm kazaların toplamının neredeyse iki katı ölüme yol açıyordu, ama katılımcıların %80’i kaza ölümünü '
                           'daha olası buldu.',
               'zorluk': 2},
              {'soru': 'Astım, hortumlara göre kaç kat daha fazla ölüme yol açıyordu?',
               'secenekler': ['5 kat', '300 kat', '52 kat', '20 kat'],
               'dogru': 3,
               'aciklama': 'Hortumlar daha sık öldürücü sanıldı ama astım 20 kat daha fazla ölüme yol açıyordu.',
               'zorluk': 2},
              {'soru': 'Yıldırım çarpması ile botulizm hakkında bulgu nedir?',
               'secenekler': ['Botulizm yıldırımdan 52 kat daha sık, ama daha nadir sanıldı',
                              'Yıldırım 18 kat sık ve doğru biçimde tahmin edildi',
                              'İkisi gerçekte eşit sıklıktaydı ve eşit sanıldı',
                              'Yıldırım botulizmden 52 kat sık, ama daha nadir sanıldı'],
               'dogru': 3,
               'aciklama': 'Yıldırımla ölüm botulizmden 52 kat daha sık olduğu hâlde daha az olası sanıldı.',
               'zorluk': 3},
              {'soru': 'Kaza ölümleri ile diyabet ölümleri arasındaki gerçek oran neydi?',
               'secenekler': ['300’den fazlaya 1 (kaza lehine)', '1’e 1 (yaklaşık eşit)', '1’e 4 (diyabet lehine)', '18’e 1 (kaza lehine)'],
               'dogru': 2,
               'aciklama': 'Kaza ölümü diyabetten 300 kattan fazla olası sanıldı; gerçek oran 1’e 4’tü.',
               'zorluk': 3},
              {'soru': 'Kitaba göre medyanın haberleri neye doğru yanlıdır?',
               'secenekler': ['Yeniliğe ve dokunaklı hikâyelere',
                              'İstatistiğe ve sayısal kesinliğe',
                              'Uzun vadeli eğilimlere ve verilere',
                              'Uzman ve akademisyen görüşlerine'],
               'dogru': 0,
               'aciklama': 'Medyanın haberleri yeniliğe ve dokunaklılığa yanlıdır; medya hem halkı şekillendirir hem de ondan şekillenir.',
               'zorluk': 1},
              {'soru': 'Duygu sezgisinde hangi soru hangisinin yerine geçer?',
               'secenekler': ['“Ne hissediyorum?” sorusu “Ne düşünüyorum?” sorusunun',
                              '“Ne düşünüyorum?” sorusu “Ne hissediyorum?” sorusunun yerine',
                              '“Ne kadar sık?” sorusu “Ne kadar olası?” sorusunun',
                              '“Kim söyledi?” sorusu “Ne söyledi?” sorusunun'],
               'dogru': 0,
               'aciklama': 'Kolay soru (Bu konuda ne hissediyorum?) zor sorunun (Bu konuda ne düşünüyorum?) cevabı yerine kullanılır.',
               'zorluk': 2},
              {'soru': 'Damasio’nun gözlemine göre karar öncesi uygun duyguları gösteremeyen insanlarda ne görülür?',
               'secenekler': ['Daha rasyonel ve isabetli kararlar alma',
                              'Kararlarda daha hızlı uzlaşma',
                              'Riskleri daha doğru tahmin etme',
                              'İyi karar verme yeteneğinde bozulma'],
               'dogru': 3,
               'aciklama': 'Uygun duyguları göstermeyen insanların (ör. beyin hasarı nedeniyle) iyi karar verme yetenekleri de bozulur; '
                           '“sağlıklı korku” eksikliği felaket bir kusurdur.',
               'zorluk': 2},
              {'soru': 'Slovic’in teknoloji deneyinde sadece risklerin hafif olduğu söylenen katılımcılarda ne oldu?',
               'secenekler': ['Faydalar hakkında da daha olumlu düşünmeye başladılar',
                              'Faydaları eskisinden daha düşük değerlendirdiler',
                              'Risk ve fayda algıları hiç değişmeden kaldı',
                              'Teknolojiye karşı şüpheleri ve kaygıları belirgin biçimde arttı'],
               'dogru': 0,
               'aciklama': 'Düşük risk mesajı teknolojinin duygusal çekiciliğini artırdı ve fayda algısı da olumlu yönde değişti.',
               'zorluk': 2},
              {'soru': '“Duygusal kuyruk rasyonel köpeği sallar” sözü kime aittir?',
               'secenekler': ['Paul Slovic', 'Cass Sunstein', 'Jonathan Haidt', 'Antonio Damasio'],
               'dogru': 2,
               'aciklama': 'Kahneman bu sözü psikolog Jonathan Haidt’e atfediyor (başka bir bağlamda söylenmiş).',
               'zorluk': 1},
              {'soru': 'Slovic’e göre uzmanlar ile halk arasındaki farkın bir kısmı neyi yansıtır?',
               'secenekler': ['Halkın istatistik eğitimi eksikliğini',
                              'Gerçek bir değer çatışmasını',
                              'Uzmanların çıkar çatışmasını',
                              'Medyanın yanlış haberciliğini'],
               'dogru': 1,
               'aciklama': 'Uzmanlar hayat sayarken halk “iyi ve kötü ölümler”, gönüllü ve rastgele ölümler arasında meşru ayrımlar yapar; '
                           'bu bir değer çatışmasıdır.',
               'zorluk': 2},
              {'soru': 'Slovic’in “Bay ve Bayan Vatandaş” portresinde hangisi YER ALMAZ?',
               'secenekler': ['Akıldan çok duygularla yönlendirilmek',
                              'Önemsiz ayrıntılarla kolayca etkilenmek',
                              'Düşük ve ihmal edilebilir olasılıkları ayırt edememek',
                              'Sayılarla uzmanlardan daha iyi olmak'],
               'dogru': 3,
               'aciklama': 'Uzmanlar sayılar ve miktarlar konusunda açıkça üstündür; diğer üç özellik Slovic’in halk portresindedir.',
               'zorluk': 2},
              {'soru': 'Slovic zehirli madde salınımıyla ilgili ölüm riskini kaç farklı biçimde tanımlar?',
               'secenekler': ['Üç', 'Beş', 'Dokuz', 'On iki'],
               'dogru': 2,
               'aciklama': '“Milyon kişi başına ölüm”den “üretilen milyon dolarlık ürün başına ölüm”e uzanan dokuz yol.',
               'zorluk': 2},
              {'soru': 'Sunstein’a göre risk düzenlemesinin doğal ölçü birimleri nelerdir?',
               'secenekler': ['Kurtarılan hayat / yaşam yılı ve dolar maliyeti',
                              'Kamuoyu anketleri ve medyadaki ilgi düzeyi',
                              'Halkın korku düzeyi ve öfkesinin yoğunluğu',
                              'Uzmanların sayısı ve ortalama mesleki deneyim süresi'],
               'dogru': 0,
               'aciklama': 'Sunstein maliyet–fayda analizinde kurtarılan hayat sayısını (ya da yaşam yılını) ve ekonomiye dolar maliyetini '
                           'doğal birimler olarak görür.',
               'zorluk': 2},
              {'soru': 'Kuran ve Sunstein’ın ünlü cümlesi hangisidir?',
               'secenekler': ['“Bütün riskler eşittir ama terör diğerlerinden daha eşittir.”',
                              '“Bütün uzmanlar eşittir ama bazıları daha uzmandır.”',
                              '“Bütün sezgiler eşittir ama kullanılabilirlik daha eşittir.”',
                              '“Bütün haberler eşittir ama kötü haber daha eşittir.”'],
               'dogru': 2,
               'aciklama': 'Sosyal bağlamda “bütün sezgiler eşittir ama kullanılabilirlik diğerlerinden daha eşittir.”',
               'zorluk': 1},
              {'soru': 'Kullanılabilirlik çağlayanında “kullanılabilirlik girişimcileri” ne yapar?',
               'secenekler': ['Riskleri bağımsız ve bilimsel olarak ölçer',
                              'Sürekli endişe verici haber akışı sağlar',
                              'Halkı sakinleştirmek için açıklamalar yapar',
                              'Devletin risk bütçesini bağımsızca denetler'],
               'dogru': 1,
               'aciklama': 'Bireyler ya da kuruluşlar, endişe verici haberlerin sürekli akmasını sağlayarak döngüyü bilerek hızlandırır.',
               'zorluk': 1},
              {'soru': 'Love Canal olayının sonuçlarından biri hangisidir?',
               'secenekler': ['Alar’ın FDA tarafından yasaklanması',
                              'Elma sektörünün büyük zarar görmesi',
                              'Bölgedeki nükleer santrallerin kapatılması',
                              'CERCLA yasası ve Süperfon’un kurulması'],
               'dogru': 3,
               'aciklama': 'Zehirli alanların temizliğini zorunlu kılan CERCLA yasası bir Süperfon kurdu; pahalıydı ve paranın başka yerde '
                           'daha çok hayat kurtarabileceği tartışıldı.',
               'zorluk': 2},
              {'soru': 'Alar olayının halk sağlığına net etkisi yazara göre neydi?',
               'secenekler': ['Muhtemelen olumsuzdu; daha az sağlıklı elma yenildi',
                              'Elmalardaki kanser riskini ortadan kaldırarak çok olumlu oldu',
                              'Halk sağlığı üzerinde ölçülebilir hiçbir etkisi olmadı',
                              'Elma tüketimini artırdığı için genel olarak olumlu oldu'],
               'dogru': 0,
               'aciklama': 'Olay küçük bir soruna devasa bir aşırı tepkiydi; daha az iyi elma tüketildiği için net etki muhtemelen '
                           'olumsuzdu.',
               'zorluk': 2},
              {'soru': 'Sunstein’ın “olasılık ihmali” kavramı neyi tanımlar?',
               'secenekler': ['Olasılıkları her durumda sistematik olarak abartma eğilimini',
                              'Endişenin zarar olasılığına yeterince duyarlı olmamasını',
                              'Uzmanların olasılık hesaplarında yaptığı teknik hataları',
                              'Halkın resmi istatistiklere hiçbir zaman güvenmemesini'],
               'dogru': 1,
               'aciklama': 'Kaygının miktarı zarar olasılığına duyarsızdır; payı (trajik hikâye) düşünür, paydayı unuturuz.',
               'zorluk': 2},
              {'soru': 'Kahneman’a göre teröristler neden kullanılabilirlik çağlayanı yaratmada etkilidir?',
               'secenekler': ['Kayıpları her hafta trafik ölümlerinden fazla olduğu için',
                              'Medya terör haberlerini çoğunlukla yayımlamadığı için',
                              'Uzmanlar terör riskini hiçbir şekilde hesaplayamadığı için',
                              'Tekrarlanan dehşet görüntüleri Sistem 1’e konuştuğu için'],
               'dogru': 3,
               'aciklama': 'Kayıplar trafik ölümlerine kıyasla azdır; fark kullanılabilirliktedir. Tekrarlanan görüntüler herkesi diken '
                           'üstünde tutar; terörizm doğrudan Sistem 1’e konuşur.',
               'zorluk': 2},
              {'soru': 'Kahneman, Slovic–Sunstein tartışmasında hangi görüşü benimsiyor?',
               'secenekler': ['Sadece Sunstein’ı: kararlar tamamen uzmanlara bırakılmalı',
                              'Sadece Slovic’i: uzmanlar hiç dinlenmemeli',
                              'İkisine de katılıyor: korku da politika konusudur',
                              'İkisine de katılmıyor: risk politikası gereksizdir'],
               'dogru': 2,
               'aciklama': 'Yazar ikisini de makul buluyor; çağlayanlar öncelikleri çarpıtır, ama akıl dışı korkular da göz ardı '
                           'edilmemelidir çünkü korku acı verir.',
               'zorluk': 1}],
  'kartlar': [{'on': 'Kunreuther’in döngüsü', 'arka': 'Felaket → kaygı ve önlem (sigorta, kazan sabitleme) → anı solunca artan gevşeklik.'},
              {'on': 'En kötü yaşanan felaket',
               'arka': 'Önlemler genellikle gerçekten yaşanmış en kötü felakete göre tasarlanır (Mısır’da en yüksek su seviyesi).'},
              {'on': 'Slovic, Lichtenstein, Fischhoff',
               'arka': 'Halkın risk algısını inceleyen Eugene’deki ekip; ölüm nedenleri çiftleri araştırması.'},
              {'on': 'Felç vs kazalar', 'arka': 'Felç ≈ tüm kazaların 2 katı ölüm; ama katılımcıların %80’i kazayı daha olası buldu.'},
              {'on': 'Astım vs hortum', 'arka': 'Astım 20 kat daha ölümcül; hortum daha sık öldürücü sanıldı.'},
              {'on': 'Yıldırım vs botulizm', 'arka': 'Yıldırım 52 kat daha sık; daha az olası sanıldı.'},
              {'on': 'Hastalık vs kaza', 'arka': 'Hastalıktan ölüm 18 kat olası; ikisi yaklaşık eşit sanıldı.'},
              {'on': 'Kaza vs diyabet', 'arka': 'Kaza 300 kattan fazla olası sanıldı; gerçek oran 1:4 (diyabet lehine).'},
              {'on': 'Medya ve algı', 'arka': 'Haberler yeniliğe ve dokunaklılığa yanlı; kafamızdaki dünya gerçeğin kopyası değil.'},
              {'on': 'Duygu sezgisi (affect heuristic)',
               'arka': 'Duygulara danışarak yargı: “Seviyor muyum?” Kolay soru (“Ne hissediyorum?”) zor sorunun (“Ne düşünüyorum?”) yerine '
                       'geçer.'},
              {'on': 'Damasio',
               'arka': 'Duygusal değerlendirmeler kararda merkezi; uygun duyguyu gösteremeyenlerde karar yeteneği bozulur.'},
              {'on': 'Teknoloji deneyi',
               'arka': 'Fayda mesajı risk algısını, düşük risk mesajı fayda algısını değiştirdi; yeni kanıt yokken.'},
              {'on': 'Haidt’in sözü', 'arka': '“Duygusal kuyruk rasyonel köpeği sallar.”'},
              {'on': 'Halk vs uzman',
               'arka': 'Uzman hayat/yaşam yılı sayar; halk “iyi/kötü ölüm”, gönüllü/rastgele ölüm ayırır. Slovic: halkın kavrayışı daha '
                       'zengin.'},
              {'on': 'Slovic: risk nesnel değil',
               'arka': '“Gerçek risk” yoktur; zehirli salınım riskinin 9 tanımı. “Riski tanımlamak bir güç egzersizidir.”'},
              {'on': 'Sunstein’ın görüşü',
               'arka': 'Uzmanlar popülizme karşı set; maliyet–fayda (kurtarılan hayat, dolar maliyeti); risk nesnel ölçülebilir.'},
              {'on': 'Kullanılabilirlik çağlayanı',
               'arka': 'Küçük bir haberden kamu paniğine ve devlet müdahalesine uzanan kendi kendini besleyen zincir (Kuran ve Sunstein).'},
              {'on': 'Kullanılabilirlik girişimcileri', 'arka': 'Sürekli endişe verici haber akışı sağlayan bireyler/kuruluşlar.'},
              {'on': 'Love Canal (1979)',
               'arka': 'Gömülü atık, Lois Gibbs, ABC’nin “The Killing Ground”u, bebek tabutları; tahliye, CERCLA/Süperfon; sağlık zararı '
                       'kanıtlanmış görünmüyor.'},
              {'on': 'Alar (1989)',
               'arka': 'Elmaya püskürtülen kimyasal; devasa dozda kemirgen tümörü; Meryl Streep Kongre’de; FDA yasakladı; aşırı tepki.'},
              {'on': 'Olasılık ihmali (probability neglect)',
               'arka': 'Sunstein: kaygı olasılığa duyarsız; payı (trajik hikâye) görürüz, paydayı değil.'},
              {'on': 'Küçük riskler', 'arka': 'Ya tamamen yok sayılır ya da aşırı ağırlık verilir; arası yoktur.'},
              {'on': 'Terörizm',
               'arka': 'Kayıplar trafik ölümlerinden çok az (İsrail örneği) ama görüntüler sürekli tekrarlanır; doğrudan Sistem 1’e '
                       'konuşur.'},
              {'on': 'Kahneman’ın sentezi',
               'arka': 'Çağlayanlar öncelikleri çarpıtır; ama korku acı verir ve yönetilmelidir. Uzman bilgisi + halkın duyguları '
                       'birlikte.'},
              {'on': 'Konuşurken: duygu sezgisi',
               'arka': '“Büyük faydası olup hiç maliyeti olmayan bir yenilik hakkında coşkuyla konuşuyor. Duygu sezgisinden '
                       'şüpheleniyorum.”'},
              {'on': 'Konuşurken: çağlayan',
               'arka': '“Bu bir kullanılabilirlik çağlayanı: medya ve halkın şişirip ekranları doldurduğu bir olmayan olay.”'}],
  'gorsel_sorular': []},
 {'id': 'dk25',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Tom W’nin Uzmanlık Alanı',
  'alt': 'Temsililik sezgisi, taban oranı ihmali ve sezgiyi Bayes mantığıyla disipline etmek',
  'ozet': 'Tom W bulmacası, olasılık sorusu sorulduğunda insanların stereotipe benzerliği (temsililik) yargıladığını ve taban oranlarını '
          'ihmal ettiğini gösterir. Kahneman temsililiğin iki “günahını” anlatır: düşük taban oranlı olayları tahmin etmeye aşırı istek ve '
          'kanıtın kalitesine duyarsızlık. Çözüm Bayesçi disiplindir: makul bir taban oranına çapalan, kanıtın teşhis gücünü sorgula.',
  'dersler': [{'baslik': 'Bulmaca 1: hiçbir bilgi yokken taban oranı (base rate)',
               'metin': 'Tom W, eyaletinizdeki büyük üniversitede lisansüstü öğrencidir. Dokuz uzmanlık alanını (işletme, bilgisayar '
                        'bilimi, mühendislik, beşerî bilimler ve eğitim, hukuk, tıp, kütüphanecilik, fizik ve yaşam bilimleri, sosyal '
                        'bilimler ve sosyal hizmet) Tom’un o alanda okuma olasılığına göre sıralamanız istenir. Bu soru kolaydır: Tom, '
                        'torbadan çekilen tek bir bilye gibi rastgele seçilmiştir ve cevabın anahtarı alanların göreli kayıt büyüklüğüdür. '
                        'Bir bilyenin kırmızı mı yeşil mi olma olasılığını bilmek için torbada her renkten kaç bilye olduğunu bilmeniz '
                        'gerekir. Belirli bir türün oranına taban oranı denir; beşerî bilimler ve eğitimin taban oranı, tüm lisansüstü '
                        'öğrenciler içinde o alandaki öğrencilerin oranıdır. Başka bilgi yokken taban oranlarına göre gidersiniz ve Tom’un '
                        'bilgisayar biliminden ya da kütüphanecilikten çok beşerî bilimler ve eğitimde olduğunu tahmin edersiniz.',
               'noktalar': ['Tom W rastgele seçilmiş bir lisansüstü öğrenci',
                            'Taban oranı: bir türün tüm topluluktaki oranı',
                            'Bilgi yokken mantıklı hamle taban oranını kullanmak',
                            'En kalabalık alanlar: beşerî bilimler/eğitim, sosyal bilimler/sosyal hizmet'],
               'gorseller': []},
              {'baslik': 'Bulmaca 2: kişilik betimlemesi ve benzerlik sıralaması',
               'metin': 'Sonra taban oranıyla hiç ilgisi olmayan bir görev gelir. Tom’un lise son sınıfta, geçerliliği belirsiz psikolojik '
                        'testlere dayanarak bir psikolog tarafından yazılmış betimlemesi okunur: Zekâsı yüksek ama gerçek yaratıcılıktan '
                        'yoksun; düzen, açıklık ve her ayrıntının yerli yerinde olduğu derli toplu sistemlere ihtiyaç duyuyor. Yazıları '
                        'oldukça sıkıcı ve mekanik; ara sıra bayat kelime oyunları ve bilimkurgu türü hayal parıltılarıyla canlanıyor. '
                        'Yetkinlik dürtüsü güçlü. Başkalarına pek duygu ve sempati duymuyor, insanlarla etkileşimden hoşlanmıyor. '
                        'Benmerkezci, ama derin bir ahlak duygusu var. Bu kez alanları, betimlemenin her alandaki tipik öğrenciye ne kadar '
                        'benzediğine göre sıralarsınız. 1970’lerin başında ortalama sıralama şuydu: bilgisayar bilimi, mühendislik, '
                        'işletme, fizik ve yaşam bilimleri, kütüphanecilik, hukuk, tıp, beşerî bilimler ve eğitim, sosyal bilimler ve '
                        'sosyal hizmet. “Bayat kelime oyunları” inek (nerd) stereotipine, “derli toplu sistemler” mühendisliğe işaret '
                        'eder; “az sempati” sosyal hizmete uymaz. Yazara göre meslek stereotipleri yaklaşık kırk yılda pek değişmemiş.',
               'noktalar': ['Betimleme: geçerliliği belirsiz testlerle, lise son sınıfta yazıldı',
                            'Benzerlik sıralamasında ilk: bilgisayar bilimi, sonra mühendislik',
                            'Son sıralar: beşerî bilimler/eğitim ve sosyal bilimler/sosyal hizmet',
                            'Sıralama Sistem 2 ister; ama ipuçları Sistem 1 stereotiplerini çağırır',
                            'Stereotipler ~40 yılda pek değişmemiş'],
               'gorseller': []},
              {'baslik': '“Taban oranı karşıtı” karakter ve tahmin görevi',
               'metin': 'Tom W bilinçli olarak “taban oranı karşıtı” (anti-base-rate) bir karakter olarak tasarlanmıştı: küçük alanların '
                        '(bilgisayar bilimi, kütüphanecilik, mühendislik) stereotiplerine iyi, en kalabalık alanlara kötü uyuyordu. Kritik '
                        'üçüncü görev psikoloji lisansüstü öğrencilerine verildi: alanları Tom’un o alanda okuma olasılığına göre '
                        'sıralayın. Bu grup ilgili istatistikleri biliyordu: alanların taban oranlarını da, betimlemenin kaynağının pek '
                        'güvenilir olmadığını da. Yine de araştırmacılar onların sadece betimlemenin stereotiplere benzerliğine, yani '
                        'temsililiğe (representativeness) odaklanacağını, hem taban oranlarını hem de betimlemenin doğruluğuna dair '
                        'şüpheleri yok sayacağını bekliyordu.',
               'noktalar': ['Tom W küçük alanlara uyan, büyük alanlara uymayan bir karakter',
                            'Tahmin grubu: istatistik bilen psikoloji lisansüstü öğrencileri',
                            'Biliyorlardı: taban oranları ve kaynağın güvenilmezliği',
                            'Temsililik: stereotipe benzerlik'],
               'gorseller': []},
              {'baslik': 'Robyn Dawes’ın sinsi gülümsemesi ve 114 öğrenci',
               'metin': 'Eugene’de Kahneman bazen sabaha kadar ofiste kalırdı; Tom W betimlemesini de böyle bir gecenin sabah saatlerinde '
                        'bitirdi. İşe ilk gelen, hem usta bir istatistikçi hem de sezgisel yargının geçerliliğine şüpheyle bakan '
                        'meslektaşı Robyn Dawes’tı. Taban oranının önemini biri görecekse o olmalıydı. Kahneman soruyu verdi ve Tom’un '
                        'mesleğini tahmin etmesini istedi. Dawes sinsi bir gülümsemeyle, çekinerek “bilgisayar bilimci?” dedi. Yazara göre '
                        'bu mutlu bir andı: güçlüler bile düşmüştü. Dawes “taban oranı” lafı edilir edilmez hatasını anladı ama '
                        'kendiliğinden aklına gelmemişti. Sonra üç büyük üniversitede, hepsi birkaç istatistik dersi almış 114 psikoloji '
                        'lisansüstü öğrencisinden cevap topladılar. Olasılığa göre sıralamaları, stereotipe benzerlik sıralamalarından '
                        'farksızdı. İkame mükemmeldi: zor olasılık sorusu yerine kolay benzerlik sorusu cevaplanmıştı. Bu ciddi bir '
                        'hatadır, çünkü benzerlik ve olasılık yargıları aynı mantık kurallarına tabi değildir; benzerliğin taban '
                        'oranlarından etkilenmemesi kabul edilebilir, ama olasılık değerlendirmesinde taban oranlarını ve kanıt kalitesini '
                        'yok sayan kesinlikle hata yapar.',
               'noktalar': ['Dawes: istatistikçi ve sezgi şüphecisi; yine de “bilgisayar bilimci?”',
                            '“Taban oranı” denince hatasını hemen anladı',
                            '114 öğrenci, 3 üniversite: olasılık sıralaması = benzerlik sıralaması',
                            'Mükemmel ikame: olasılık yerine benzerlik',
                            'Benzerlik ve olasılık aynı mantık kurallarına tabi değil'],
               'gorseller': []},
              {'baslik': 'Olasılık nedir? Zihinsel saçma ve temsililik',
               'metin': '“Tom W’nin bilgisayar bilimi okuma olasılığı” basit bir kavram değildir; mantıkçılar ve istatistikçiler anlamında '
                        'anlaşamaz, bazıları anlamsız bile bulur. Pek çok uzmana göre olasılık öznel bir inanç derecesidir: güneşin bu '
                        'sabah doğduğundan eminizdir, Pasifik Okyanusu’nun bir anda donmasını imkânsız sayarız, yan komşunuzun bilgisayar '
                        'bilimci olması gibi pek çok olaya ise ara bir inanç derecesi veririz. Sıradan insanlar için olasılık; '
                        'belirsizlik, eğilim, akla yatkınlık ve sürprizle ilişkili bulanık bir kavramdır. Yazar yıllarca olasılık sorduğu '
                        'hâlde kimsenin “Olasılık derken neyi kastediyorsunuz?” diye sormadığını, “globability” gibi garip bir kavram '
                        'sorsa soracaklarını belirtiyor. Olasılık sorusu bir “zihinsel saçma” (mental shotgun) etkisi yaratır ve daha '
                        'kolay soruların cevaplarını çağırır; bunlardan biri dil anlamada rutin olan otomatik temsililik '
                        'değerlendirmesidir. “Elvis Presley’in ailesi onun dişçi olmasını istiyordu” (yanlış) cümlesi hafif komiktir, '
                        'çünkü Presley ile dişçi imgeleri arasındaki uyumsuzluk otomatik algılanır. “Kazanacak, kazanan biri olduğu belli” '
                        'ya da “Akademide ilerleyemez, çok dövmesi var” derken, bir adayın liderlik potansiyelini çenesinin şekline ya da '
                        'konuşmalarının gücüne göre yargılarken temsililiğe dayanırız.',
               'noktalar': ['Uzmanlar için olasılık = öznel inanç derecesi',
                            'Halk için olasılık bulanık: belirsizlik, akla yatkınlık, sürpriz',
                            'Olasılık sorusu zihinsel saçma gibi kolay soruları çağırır',
                            'Elvis-dişçi: uyumsuzluk otomatik algılanır',
                            'Temsililik örnekleri: “kazanan biri olduğu belli”, “çok dövmesi var”, çene şekli'],
               'gorseller': []},
              {'baslik': 'Moneyball ve temsililiğin erdemleri',
               'metin': 'Temsililikle tahmin yaygındır ama istatistiksel olarak en iyi yol değildir. Michael Lewis’in çok satan kitabı '
                        'Moneyball bu tahmin biçiminin verimsizliğini anlatır. Profesyonel beyzbol izcileri geleneksel olarak oyuncuların '
                        'başarısını kısmen fiziklerine ve görünüşlerine göre tahmin ederdi. Kitabın kahramanı Oakland A’s menajeri Billy '
                        'Beane, izcilerini geçersiz kılıp oyuncuları geçmiş performans istatistiklerine göre seçme kararı aldı. Seçilen '
                        'oyuncular ucuzdu, çünkü diğer takımlar onları “görünüşü uymuyor” diye reddetmişti; takım kısa sürede düşük '
                        'maliyetle mükemmel sonuçlar elde etti. Yine de temsililiğin erdemleri vardır: ürettiği sezgisel izlenimler çoğu '
                        'zaman rastgele tahminden daha isabetlidir. Arkadaşça davrananlar çoğu zaman gerçekten arkadaş canlısıdır; çok '
                        'uzun ve zayıf bir profesyonel sporcunun basketbol oynaması Amerikan futbolu oynamasından çok daha olasıdır; '
                        'doktoralı biri lise mezunundan daha olası New York Times abonesidir; genç erkeklerin agresif araç kullanması '
                        'yaşlı kadınlardan daha olasıdır. Stereotiplerde biraz gerçek payı vardır; ama yanlış olduklarında ya da taban '
                        'oranını ihmal ettirdiklerinde yanıltırlar ve tek başına bu sezgiye dayanmak istatistik mantığına karşı ağır '
                        'günahlarla birlikte gelir.',
               'noktalar': ['Moneyball: izciler fizik ve görünüşe bakıyordu',
                            'Billy Beane (Oakland A’s): geçmiş performans istatistikleri → ucuz, başarılı takım',
                            'Temsililik çoğu zaman şanstan iyidir (arkadaş canlısı, uzun basketbolcu…)',
                            'Stereotiplerde gerçek payı olabilir',
                            'Ama taban oranı ihmali ve yanlış stereotipler ciddi hata doğurur'],
               'gorseller': []},
              {'baslik': 'Birinci günah: düşük taban oranlı olayları tahmin etmeye aşırı istek',
               'metin': 'New York metrosunda New York Times okuyan bir yabancı görüyorsunuz. Hangisi daha iyi bahis: doktorası var mı, '
                        'yoksa üniversite diploması yok mu? Temsililik doktoraya oynamanızı söyler, ama bu akıllıca olmayabilir; metroda '
                        'doktoralılardan çok daha fazla diplomasız insan vardır. “Utangaç, şiir sever” diye tarif edilen bir kadın '
                        'öğrencinin Çin edebiyatı mı işletme mi okuduğunu tahmin etmeniz gerekiyorsa işletmeyi seçmelisiniz; Çin edebiyatı '
                        'okuyan her kadın utangaç ve şiir sever olsa bile, çok daha büyük işletme öğrencisi topluluğunda daha fazla '
                        'çekingen şiir sever bulunması neredeyse kesindir. İstatistik eğitimi olmayanlar da bazı koşullarda taban '
                        'oranlarını kullanabilir: Tom W’nin ilk sürümünde, hiçbir ayrıntı yokken herkes taban oranına gider. Ama kişilik '
                        'betimlenince taban oranına ilgi kaybolur.',
               'noktalar': ['Metrodaki NYT okuru: doktoralıdan çok diplomasız olma ihtimali var',
                            '“Utangaç şiir sever” → işletme daha iyi bahis (büyük grup)',
                            'Bilgi yokken taban oranı kullanılır',
                            'Kişisel betimleme gelince taban oranı unutulur'],
               'gorseller': []},
              {'baslik': 'İstatistikçi gibi düşün, kaşını çat: tembellik mi cehalet mi?',
               'metin': 'Kahneman ve Amos başta bireysel bilgi varken taban oranının her zaman ihmal edileceğine inanıyordu; bu sonuç '
                        'fazla güçlüydü. Taban oranının açıkça verildiği pek çok deneyde katılımcıların birçoğu ondan etkilenir, ama '
                        'bireysel vaka bilgisi neredeyse her zaman salt istatistikten daha fazla ağırlık alır. Norbert Schwarz ve '
                        'arkadaşları “bir istatistikçi gibi düşün” talimatının taban oranı kullanımını artırdığını, “bir klinisyen gibi '
                        'düşün” talimatının ters etki yaptığını gösterdi. Harvard lisans öğrencileriyle yapılan bir deney yazarı şaşırttı: '
                        'Sistem 2’nin daha çok devreye girmesi Tom W probleminde tahmin isabetini anlamlı biçimde artırdı. Öğrencilerin '
                        'yarısından görev sırasında yanaklarını şişirmeleri (duygusal olarak nötr bir ifade), diğer yarısından kaşlarını '
                        'çatmaları istendi. Kaş çatmak genellikle Sistem 2’nin uyanıklığını artırır, aşırı özgüveni ve sezgiye dayanmayı '
                        'azaltır. Yanak şişirenler orijinal sonuçları tekrarladı; kaş çatanlar taban oranlarına biraz duyarlılık gösterdi. '
                        'Yazara göre yanlış bir sezgisel yargıda iki sistem de suçludur: Sistem 1 yanlış sezgiyi önerir, Sistem 2 onaylar. '
                        'Sistem 2’nin başarısızlığının iki olası sebebi vardır: cehalet ya da tembellik. Kaş çatmak fark yarattığına göre '
                        'en azından Harvard öğrencileri için açıklama tembelliktir; Sistem 2’leri taban oranlarının önemli olduğunu '
                        '“bilir” ama bunu ancak özel çaba harcadığında uygular.',
               'noktalar': ['Açıkça verilen taban oranı etkili olur ama vaka bilgisi daha ağır basar',
                            '“İstatistikçi gibi düşün” → taban oranı kullanımı artar; “klinisyen gibi” → azalır',
                            'Harvard: kaş çatanlar taban oranına biraz duyarlı, yanak şişirenler değil',
                            'Sistem 1 önerir, Sistem 2 onaylar: ikisi de suçlu',
                            'Taban oranı ihmalinin açıklaması: cehalet değil tembellik'],
               'gorseller': []},
              {'baslik': 'İkinci günah: kanıtın kalitesine duyarsızlık',
               'metin': 'Temsililiğin ikinci günahı kanıtın kalitesine duyarsızlıktır. Sistem 1’in kuralını hatırlayın: WYSIATI. Tom W '
                        'örneğinde çağrışım makinenizi harekete geçiren şey, doğru olup olmadığı belli olmayan bir betimlemedir. Tom’un '
                        '“insanlara pek duygu ve sempati duymadığı” ifadesi muhtemelen sizi onun sosyal bilimler ya da sosyal hizmet '
                        'öğrencisi olmasının çok düşük ihtimal olduğuna ikna etti; oysa betimlemeye güvenilmemesi gerektiği açıkça '
                        'söylenmişti! İlke olarak değersiz bilginin hiç bilgi olmamasından farklı işlenmemesi gerektiğini anlarsınız, ama '
                        'WYSIATI bunu uygulamayı çok zorlaştırır. Kanıtı hemen reddetmeye karar vermezseniz (örneğin bir yalancıdan '
                        'geldiğini belirlemezseniz), Sistem 1 eldeki bilgiyi otomatik olarak doğruymuş gibi işler. Kanıtın kalitesinden '
                        'şüphe ettiğinizde yapabileceğiniz tek şey vardır: olasılık yargılarınızı taban oranına yakın tutun. Bu disiplin '
                        'kolay değildir; ciddi bir öz izleme ve öz denetim çabası ister. Tom W bulmacasının doğru cevabı da budur: önceki '
                        'inançlarınıza çok yakın kalın; kalabalık alanların başlangıçtaki yüksek olasılıklarını biraz düşürün, nadir '
                        'alanlarınkini (kütüphanecilik, bilgisayar bilimi) biraz yükseltin. Taban oranları tahminlerinize hâkim olmalıdır.',
               'noktalar': ['WYSIATI: eldeki bilgi doğruymuş gibi işlenir',
                            'Değersiz bilgi = bilgi yok; ama bunu uygulamak zordur',
                            'Kanıttan şüphedeysen olasılığı taban oranına yakın tut',
                            'Doğru Tom W cevabı: önceki inançlara çok yakın kal, küçük düzeltme yap'],
               'gorseller': []},
              {'baslik': 'Sezgiyi disipline etmek: olasılığın mantığı ve Bayes kuralı',
               'metin': 'Yarın yağmur yağma olasılığınız öznel inanç derecenizdir, ama aklınıza gelen her şeye inanmamalısınız; '
                        'inançlarınız olasılık mantığıyla sınırlanmalıdır. Yarın bir ara yağmur yağma ihtimalini %40 görüyorsanız, '
                        'yağmamasını %60 görmelisiniz ve yarın sabah yağmur yağma ihtimalinin %50 olduğuna inanamazsınız. X adayının '
                        'seçilme ihtimali %30, ilk kez kazanırsa yeniden seçilme ihtimali %80 ise, iki kez üst üste seçilme ihtimalinin '
                        '%24 olduğuna inanmalısınız. Tom W gibi durumların kurallarını Bayes istatistiği verir; adını 18. yüzyılda yaşamış '
                        'İngiliz papaz Thomas Bayes’ten alır. Bayes kuralı, önceki inançların (bu bölümde taban oranları) kanıtın teşhis '
                        'gücüyle, yani kanıtın hipotezi alternatife göre ne ölçüde desteklediğiyle nasıl birleştirileceğini belirler. '
                        'Lisansüstü öğrencilerin %3’ünün bilgisayar biliminde olduğuna ve Tom’un betimlemesinin o alandaki bir öğrenci '
                        'için diğer alanlara göre 4 kat daha olası olduğuna inanıyorsanız, Bayes kuralına göre Tom’un bilgisayar bilimci '
                        'olma olasılığı artık %11’dir. Taban oranı %80 olsaydı yeni inanç derecesi %94,1 olurdu.',
               'noktalar': ['%40 yağmur ⇒ %60 yağmamalı; yarın sabah için %50 olamaz',
                            '%30 seçilme × %80 yeniden seçilme = %24',
                            'Bayes kuralı: önceki inanç × kanıtın teşhis gücü',
                            'Taban oranı %3, kanıt 4 kat → %11',
                            'Taban oranı %80, kanıt 4 kat → %94,1'],
               'gorseller': []},
              {'baslik': 'Bayesçi düşünmenin iki anahtarı ve “Temsililik üzerine konuşurken”',
               'metin': 'Matematik ayrıntılar bu kitabın konusu değil; akılda tutulacak iki fikir var. Birincisi: eldeki vakaya dair kanıt '
                        'olsa bile taban oranları önemlidir; bu çoğu zaman sezgisel olarak açık değildir. İkincisi: kanıtın teşhis gücüne '
                        'dair sezgisel izlenimler çoğu zaman abartılıdır; WYSIATI ile çağrışımsal tutarlılığın birleşimi bize kendi '
                        'ördüğümüz hikâyelere inandırır. Disiplinli Bayesçi akıl yürütmenin anahtarları kısaca: bir sonucun olasılığına '
                        'dair yargını makul bir taban oranına çapala; kanıtının teşhis gücünü sorgula. İkisi de basittir, ama yazar '
                        'bunları nasıl uygulayacağının kendisine hiç öğretilmediğini ve bugün bile uygulamayı doğal bulmadığını fark '
                        'etmenin şok edici olduğunu söylüyor. Bölüm sonu cümleleri: çimler bakımlı, resepsiyonist yetkin görünüyor, '
                        'mobilyalar güzel; ama bu iyi yönetilen bir şirket olduğu anlamına gelmez, umarım yönetim kurulu temsililiğe göre '
                        'karar vermez. Bu girişim batamazmış gibi görünüyor ama sektördeki başarı taban oranı çok düşük; bu vakanın farklı '
                        'olduğunu nereden biliyoruz? Hep aynı hatayı yapıyorlar: zayıf kanıttan nadir olayları tahmin etmek; kanıt zayıfsa '
                        'taban oranlarına bağlı kalınmalı. Bu rapor çok ağır suçlamalar içeriyor ve sağlam kanıta dayanıyor olabilir, ama '
                        'ne kadar eminiz? Düşüncemizde bu belirsizliğe yer açmalıyız.',
               'noktalar': ['1) Kanıt varken de taban oranı önemlidir',
                            '2) Kanıtın teşhis gücü sezgisel olarak abartılır',
                            'Anahtar: makul bir taban oranına çapalan',
                            'Anahtar: kanıtın teşhis gücünü sorgula',
                            '“Girişim batamaz gibi ama sektörün başarı taban oranı çok düşük”'],
               'gorseller': []}],
  'puf': ['Bir girişime yatırım yapmadan önce önce sektördeki başarı taban oranını öğren; sonra “bu vaka neden farklı?” sorusunu kanıtla '
          'cevapla.',
          'Etkileyici bir ofis, bakımlı bahçe ya da iyi bir sunum gördüğünde bunun şirketin iyi yönetildiğine dair zayıf bir kanıt '
          'olduğunu hatırla.',
          'Kanıt zayıf ya da kaynağı şüpheliyse tahminini taban oranından fazla uzaklaştırma.',
          'Bir adayı ya da yöneticiyi “tam lider tipi” diye değerlendirdiğini fark edersen, aynı role uyan geçmiş başarı verilerine bak '
          '(Moneyball dersi).',
          'Karar verirken kendine “istatistikçi gibi düşün” talimatı ver; araştırmaya göre taban oranı kullanımını artırıyor.',
          'Önemli bir olasılık yargısında kasıtlı olarak yavaşla ve odaklan; taban oranı ihmalinin sebebi çoğu zaman tembelliktir, cehalet '
          'değil.',
          'Olasılık tahminlerinin birbiriyle tutarlı olup olmadığını kontrol et: bir şeye %40 diyorsan tersine %60 demelisin; ardışık '
          'olayları çarp.',
          'Çok ayrıntılı ve tutarlı bir hikâyeye inanmaya başladığında, kanıtın teşhis gücünü abartıyor olabileceğini düşün.',
          'Bir kişiyi tarif eden birkaç sıfattan meslek ya da davranış tahmini yaparken önce o grubun ne kadar büyük olduğunu sor.',
          'Ağır suçlamalar içeren bir rapor okuduğunda bile “ne kadar eminiz?” sorusunu sor ve belirsizliğe yer bırak.',
          'Nadir bir olayı (iflas, çok büyük getiri, dolandırıcılık) zayıf işaretlerden tahmin etmeye kalkışıyorsan dur ve taban oranına '
          'dön.',
          'Değersiz bir bilgiyi hiç bilgi yokmuş gibi ele al; okuduğun her şey Sistem 1’de otomatik olarak “doğru” etiketini alır.'],
  'senaryolar': [{'durum': 'Bir yatırım komitesi, kurucusu çok karizmatik, sunumu kusursuz bir girişimi değerlendiriyor. Bir üye “Bu '
                           'girişim batamaz” diyor. Sektörde ilk beş yılı atlatan girişim oranı ise çok düşük.',
                  'soru': 'Bölümdeki “konuşurken” cümlelerinden hangisi buraya uyar?',
                  'secenekler': ['“Kurucunun karizması başarının en güvenilir göstergesidir.”',
                                 '“Sunum kusursuzsa sektör istatistiklerine gerek kalmaz.”',
                                 '“Başarı taban oranı çok düşük; bu vaka neden farklı?”',
                                 '“Bu kadar parlak bir ekip kesinlikle başarısız olmaz.”'],
                  'dogru': 2,
                  'aciklama': 'Kitaptaki cümle: Bu girişim batamazmış gibi görünüyor ama sektördeki başarı taban oranı son derece düşük; '
                              'bu vakanın farklı olduğunu nereden biliyoruz?'},
                 {'durum': 'Metroda karşında finans gazetesi okuyan, takım elbiseli biri oturuyor. Arkadaşın “Kesin yatırım bankacısıdır” '
                           'diyor.',
                  'soru': 'Bölümün birinci günaha dair uyarısına göre ne düşünmelisin?',
                  'secenekler': ['Yatırım bankacıları azdır; başka meslekten olması daha olası',
                                 'Takım elbise ve finans gazetesi mesleği kesin olarak gösterir',
                                 'Metroda yatırım bankacısı bulunması imkânsızdır',
                                 'Görünüş asla hiçbir bilgi vermez, tamamen yok sayılmalı'],
                  'dogru': 0,
                  'aciklama': 'NYT okuru örneğindeki gibi: temsililik dar ve küçük gruba oynamamızı söyler, ama o kıyafette ve o gazeteyle '
                              'çok daha büyük gruplardan çok daha fazla insan vardır. Görünüş biraz bilgi verir ama taban oranı ağır '
                              'basmalıdır.'},
                 {'durum': 'Bir şirketi satın almak için tesisi gezen yönetim kurulu üyeleri, bakımlı bahçe, yetkin görünen resepsiyonist '
                           've şık mobilyalardan çok etkilendi.',
                  'soru': 'Kahneman’ın bölüm sonu cümlesine göre doğru tutum hangisi?',
                  'secenekler': ['Bu izlenimler şirketin iyi yönetildiğinin güçlü bir kanıtıdır',
                                 'Satın almadan önce mobilyaları değerletmek gerekir',
                                 'Görünüşü kötü olan şirketler daha iyi yönetilir',
                                 'Görünüş iyi yönetimi kanıtlamaz; temsililiğe kapılmayalım'],
                  'dogru': 3,
                  'aciklama': '“Çimler bakımlı, resepsiyonist yetkin, mobilyalar güzel; ama bu iyi yönetilen bir şirket olduğu anlamına '
                              'gelmez. Umarım yönetim kurulu temsililiğe göre karar vermez.”'},
                 {'durum': 'İşe alımda iki aday var. Biri mülakatta “tam bir satış yöneticisi tipi”: enerjik, kendinden emin. Diğeri sakin '
                           'ama önceki üç işinde satış hedeflerini düzenli olarak aşmış.',
                  'soru': 'Moneyball dersine göre hangi yaklaşım daha isabetli?',
                  'secenekler': ['Görünüşü ve enerjisi role en çok uyan adayı tercih etmek',
                                 'Geçmiş performans verisine daha çok ağırlık vermek',
                                 'Adaylar arasında yazı tura atarak karar vermek',
                                 'Sadece referans mektuplarına göre karar vermek'],
                  'dogru': 1,
                  'aciklama': 'Billy Beane izcilerin görünüşe dayalı tahminlerini geçersiz kılıp geçmiş performans istatistiklerine göre '
                              'oyuncu seçti ve düşük maliyetle mükemmel sonuç aldı.'},
                 {'durum': 'Bir analist, adı pek duyulmamış bir hisse için internette anonim bir kullanıcının yazdığı “şirket yakında '
                           'satın alınacak” iddiasını okudu ve şirketin satın alınma olasılığını %70 olarak tahmin etti. Benzer '
                           'şirketlerin yıllık satın alınma oranı ise %2 civarında.',
                  'soru': 'Bölümün ikinci günaha dair önerisine göre ne yapmalı?',
                  'secenekler': ['İddia ilginç ve ayrıntılı olduğu için tahmini %70’te tutmalı',
                                 'Taban oranını tamamen yok sayıp yalnızca söylentiye güvenmeli',
                                 'Kanıt şüpheli olduğu için tahmini taban oranına yakın tutmalı',
                                 'Olasılığı %100’e çıkarıp hemen yüklü bir alım yapmalı'],
                  'dogru': 2,
                  'aciklama': 'Kanıtın kalitesinden şüphe ettiğinizde olasılık yargılarınızı taban oranına yakın tutun. Değersiz bilgi hiç '
                              'bilgi yokmuş gibi ele alınmalıdır.'},
                 {'durum': 'Bir ekip arkadaşın, bir projenin bu çeyrekte bitme ihtimalini %60, bittiği takdirde müşterinin hemen onaylama '
                           'ihtimalini %50 görüyor; ama “bu çeyrek bitip onaylanma ihtimali %55” diyor.',
                  'soru': 'Olasılık mantığına göre doğru değer kaç olmalı?',
                  'secenekler': ['%55', '%30', '%50', '%110'],
                  'dogru': 1,
                  'aciklama': 'Ardışık olaylarda olasılıklar çarpılır: %60 × %50 = %30. Kitaptaki örnekte %30 seçilme × %80 yeniden '
                              'seçilme = %24’tü.'},
                 {'durum': 'Bir yönetici zor bir işe alım kararını gece yarısı, yorgun ve dalgın biçimde veriyor; adayın sadece '
                           '“profiline” bakıyor, pozisyondaki başarı oranlarını hiç düşünmüyor.',
                  'soru': 'Harvard deneyine göre bu hatanın en olası açıklaması nedir?',
                  'secenekler': ['Sistem 2’nin tembelliği; çaba harcamadığı için uygulamaması',
                                 'Yöneticinin taban oranı kavramını hiç bilmemesi',
                                 'Taban oranlarının işe alım kararlarında gerçekten önemsiz olması',
                                 'Adayın profilinin taban oranını geçersiz kılması'],
                  'dogru': 0,
                  'aciklama': 'Kaş çatanların taban oranına daha duyarlı olması, ihmalin cehaletten çok tembellikten kaynaklandığını '
                              'gösterir: Sistem 2 taban oranının önemli olduğunu bilir ama ancak çaba harcadığında uygular.'},
                 {'durum': 'Bir denetim raporu bir yöneticiyi çok ağır biçimde suçluyor. Ekipte herkes yöneticinin kesin suçlu olduğundan '
                           'söz ediyor.',
                  'soru': 'Bölüm sonundaki cümleye en uygun yaklaşım hangisi?',
                  'secenekler': ['Rapor ağır olduğuna göre kesin hükme varılmalı',
                                 'Karar yalnızca yöneticinin geçmiş performansına göre verilmeli',
                                 'Rapor ağır olduğu için tamamen yok sayılmalı',
                                 'Rapor sağlam olabilir ama belirsizliğe yer açılmalı'],
                  'dogru': 3,
                  'aciklama': '“Bu rapor kesinlikle ağır suçlamalar içeriyor ve sağlam kanıta dayanıyor olabilir, ama ne kadar eminiz? '
                              'Düşüncemizde bu belirsizliğe yer açmalıyız.”'}],
  'sorular': [{'soru': 'Taban oranı (base rate) nedir?',
               'secenekler': ['Bir türün tüm topluluk içindeki oranı',
                              'Bir kişinin kendi yargısına duyduğu güven düzeyi',
                              'Bir testin doğru sonuç verme yüzdesi',
                              'Bir alanın yıllara göre büyüme hızı'],
               'dogru': 0,
               'aciklama': 'Belirli bir türün oranı taban oranıdır; ör. tüm lisansüstü öğrenciler içinde beşerî bilimler ve eğitim '
                           'öğrencilerinin oranı.',
               'zorluk': 1},
              {'soru': 'Tom W betimlemesi nasıl yazılmıştı?',
               'secenekler': ['Üniversitede, geçerliliği yüksek testlerle',
                              'Mezuniyetten sonra, uzun ve yapılandırılmış bir mülakatla',
                              'Lise son sınıfta, geçerliliği belirsiz testlerle',
                              'Tom’un kendi eliyle yazdığı ayrıntılı bir öz geçmişle'],
               'dogru': 2,
               'aciklama': 'Betimleme Tom’un lise son sınıfında bir psikolog tarafından, geçerliliği belirsiz psikolojik testlere '
                           'dayanılarak yazılmıştı.',
               'zorluk': 2},
              {'soru': '1970’lerin başındaki benzerlik sıralamasında ilk sırada hangi alan vardı?',
               'secenekler': ['Mühendislik', 'İşletme', 'Kütüphanecilik', 'Bilgisayar bilimi'],
               'dogru': 3,
               'aciklama': 'Ortalama sıralama bilgisayar bilimiyle başlıyor, mühendislik ve işletmeyle devam ediyordu.',
               'zorluk': 1},
              {'soru': 'Benzerlik sıralamasında son sırada hangi alan vardı?',
               'secenekler': ['Fizik ve yaşam bilimleri',
                              'Kütüphanecilik bilimi',
                              'Beşerî bilimler ve eğitim',
                              'Sosyal bilimler/sosyal hizmet'],
               'dogru': 3,
               'aciklama': '“İnsanlara az sempati” ifadesi yüzünden sosyal bilimler ve sosyal hizmet en sona kaldı; beşerî bilimler ve '
                           'eğitim sondan ikinciydi.',
               'zorluk': 2},
              {'soru': 'Tom W neden “taban oranı karşıtı” bir karakter olarak tasarlanmıştı?',
               'secenekler': ['Küçük alanlara iyi, en kalabalık alanlara kötü uyduğu için',
                              'En kalabalık alanlara iyi, küçük alanlara ise kötü uyduğu için',
                              'Hiçbir alana uymayacak biçimde yazıldığı için',
                              'Her alana eşit derecede uyacak şekilde yazıldığı için'],
               'dogru': 0,
               'aciklama': 'Tom W bilgisayar bilimi, kütüphanecilik, mühendislik gibi küçük alanlara iyi, en kalabalık alanlara kötü '
                           'uyuyordu; böylece temsililik ile taban oranı çatıştı.',
               'zorluk': 2},
              {'soru': 'Robyn Dawes Tom W sorusuna ne cevap verdi?',
               'secenekler': ['“Beşerî bilimler okuyor?”',
                              '“Kütüphaneci olabilir mi?”',
                              '“Bilgisayar bilimci?”',
                              '“Taban oranına bakmak lazım.”'],
               'dogru': 2,
               'aciklama': 'Usta bir istatistikçi olan Dawes sinsi bir gülümsemeyle “bilgisayar bilimci?” dedi; “taban oranı” denince '
                           'hatasını hemen anladı.',
               'zorluk': 1},
              {'soru': '114 psikoloji lisansüstü öğrencisiyle yapılan çalışmanın sonucu neydi?',
               'secenekler': ['Taban oranlarını doğru ve tutarlı biçimde kullandılar',
                              'Sıralamaları tamamen rastgele ve birbiriyle tutarsız çıktı',
                              'Betimlemeyi güvenilmez bulup hesaba katmamayı tercih ettiler',
                              'Olasılık sıralamaları benzerlik sıralamalarından farksızdı'],
               'dogru': 3,
               'aciklama': 'İkame mükemmeldi: olasılık sıralamaları stereotipe benzerlik sıralamalarıyla aynıydı.',
               'zorluk': 2},
              {'soru': 'Kahneman neden benzerlik yerine olasılık yargısı yapılmasını “ciddi bir hata” sayar?',
               'secenekler': ['Çünkü benzerlik yargıları her zaman yanlıştır',
                              'Çünkü ikisi aynı mantık kurallarına tabi değildir',
                              'Çünkü olasılık yargısı benzerlikten çok daha uzun sürer',
                              'Çünkü benzerlik yalnızca görsel nesneler içindir'],
               'dogru': 1,
               'aciklama': 'Benzerliğin taban oranlarından etkilenmemesi kabul edilebilir; ama olasılıkta taban oranı ve kanıt kalitesini '
                           'yok saymak kesin hata üretir.',
               'zorluk': 2},
              {'soru': 'Yazara göre uzmanların çoğu için olasılık neyi ifade eder?',
               'secenekler': ['Öznel bir inanç derecesini',
                              'Nesnel bir fiziksel özelliği',
                              'Uzun vadeli bir frekansı',
                              'Bir tahminin kesinliğini'],
               'dogru': 0,
               'aciklama': 'Pek çok uzman için olasılık öznel bir inanç derecesidir.',
               'zorluk': 2},
              {'soru': '“Elvis Presley’in ailesi onun dişçi olmasını istiyordu” cümlesi neden hafif komiktir?',
               'secenekler': ['Çünkü cümle tarihsel olarak belgelenmiş, doğru bir bilgidir',
                              'Çünkü dişçilik komik bir meslek olarak görülür',
                              'Çünkü imgeler arasındaki uyumsuzluk otomatik algılanır',
                              'Çünkü Presley ailesiyle hiçbir konuda anlaşamazdı'],
               'dogru': 2,
               'aciklama': 'Sistem 1 Presley ile dişçi imgeleri arasındaki uyumsuzluğu, niyet etmeden otomatik olarak algılar; bu bir '
                           'temsililik değerlendirmesidir.',
               'zorluk': 1},
              {'soru': 'Moneyball’da Billy Beane oyuncuları neye göre seçti?',
               'secenekler': ['İzcilerin fiziksel görünüm değerlendirmesine',
                              'Diğer takımların transfer tercihlerine',
                              'Oyuncuların medyadaki popülerliğine',
                              'Geçmiş performans istatistiklerine'],
               'dogru': 3,
               'aciklama': 'Beane izcilerini geçersiz kılıp geçmiş performans istatistiklerine göre seçti; oyuncular ucuzdu, sonuçlar '
                           'mükemmeldi.',
               'zorluk': 1},
              {'soru': 'Temsililiğin birinci “günahı” nedir?',
               'secenekler': ['Kanıtın kalitesine karşı duyarsızlık',
                              'Nadir olayları tahmin etmeye aşırı istek',
                              'Örneklem büyüklüğüne aşırı duyarlılık',
                              'Çapalara gereğinden çok daha fazla ağırlık vermek'],
               'dogru': 1,
               'aciklama': 'Birinci günah, düşük taban oranlı (olası olmayan) olayları tahmin etmeye aşırı istektir; ikincisi kanıt '
                           'kalitesine duyarsızlıktır.',
               'zorluk': 1},
              {'soru': '“Utangaç ve şiir sever” bir kadın öğrenci için hangisi daha iyi bahistir?',
               'secenekler': ['İşletme, çünkü o grup çok daha kalabalık',
                              'Çin edebiyatı, çünkü betimleme ona daha çok uyuyor',
                              'İkisi eşit, çünkü bilgi yetersiz',
                              'Çin edebiyatı, çünkü işletmeciler utangaç olmaz'],
               'dogru': 0,
               'aciklama': 'Çin edebiyatı okuyan her kadın utangaç ve şiir sever olsa bile, çok daha büyük işletme grubunda daha fazla '
                           'çekingen şiir sever vardır.',
               'zorluk': 2},
              {'soru': 'Schwarz ve arkadaşlarına göre hangi talimat taban oranı kullanımını artırır?',
               'secenekler': ['“Bir klinisyen gibi düşün.”',
                              '“İlk izlenimine her zaman güven.”',
                              '“Bir istatistikçi gibi düşün.”',
                              '“Olabildiğince hızlı karar ver.”'],
               'dogru': 2,
               'aciklama': '“İstatistikçi gibi düşün” taban oranı kullanımını artırdı, “klinisyen gibi düşün” ters etki yaptı.',
               'zorluk': 1},
              {'soru': 'Harvard deneyinde hangi grup taban oranlarına biraz duyarlılık gösterdi?',
               'secenekler': ['Yanaklarını şişirenler', 'Gözlerini kapatanlar', 'Hafifçe gülümseyenler', 'Kaşlarını çatanlar'],
               'dogru': 3,
               'aciklama': 'Kaş çatmak Sistem 2’nin uyanıklığını artırır; kaş çatanlar taban oranlarına biraz duyarlılık gösterdi, yanak '
                           'şişirenler orijinal sonucu tekrarladı.',
               'zorluk': 2},
              {'soru': 'Harvard deneyine göre taban oranı ihmalinin en uygun açıklaması nedir?',
               'secenekler': ['Cehalet: taban oranı kavramını hiç bilmemek',
                              'Tembellik: bildiğini uygulamaya üşenmek',
                              'Duygusallık: betimlenen kişiyi sevmek',
                              'Bellek: taban oranını hatırlayamamak'],
               'dogru': 1,
               'aciklama': 'Kaş çatmak fark yarattığına göre Sistem 2 taban oranlarının önemini “bilir”; onu ancak özel çaba harcadığında '
                           'uygular.',
               'zorluk': 2},
              {'soru': 'Kanıtın kalitesinden şüphe ettiğinizde yazar ne öneriyor?',
               'secenekler': ['Olasılık yargısını taban oranına yakın tutmak',
                              'Şüpheli kanıta daha da fazla ağırlık vermek',
                              'Kanıtı tamamen yok sayıp rastgele bir tahmin yapmak',
                              'Başka bir kanıt bulana kadar karar vermemek'],
               'dogru': 0,
               'aciklama': 'Kanıt şüpheliyse olasılık yargıları taban oranına yakın kalmalı; bu kolay değil, ciddi öz denetim ister.',
               'zorluk': 1},
              {'soru': 'Tom W bulmacasının doğru cevabı yazara göre nedir?',
               'secenekler': ['Bilgisayar bilimini açık ara ve tartışmasız birinci sıraya koymak',
                              'Betimlemeyi tamamen yok sayıp rastgele sıralamak',
                              'Önceki inançlara çok yakın kalıp küçük düzeltme yapmak',
                              'Dokuz alanın hepsine eşit olasılık vermek'],
               'dogru': 2,
               'aciklama': 'Kalabalık alanların yüksek olasılıklarını biraz düşür, nadir alanlarınkini biraz yükselt; güvenilmez kanıt '
                           'yüzünden taban oranları hâkim olmalı.',
               'zorluk': 2},
              {'soru': 'Yarın bir ara yağmur yağma ihtimalini %40 görüyorsanız hangisine inanamazsınız?',
               'secenekler': ['Yağmur yağmamasının %60 olduğuna',
                              'Yarın sabah yağma ihtimalinin %10 olduğuna',
                              'Yarın sabah yağma ihtimalinin %20 civarında olduğuna',
                              'Yarın sabah yağma ihtimalinin %50 olduğuna'],
               'dogru': 3,
               'aciklama': 'Yarın sabah yağması, yarın bir ara yağmasının alt kümesidir; %40’tan büyük olamaz. %50 tutarsızdır.',
               'zorluk': 3},
              {'soru': 'Bir adayın seçilme ihtimali %30, seçilirse yeniden seçilme ihtimali %80 ise iki kez üst üste seçilme ihtimali '
                       'kaçtır?',
               'secenekler': ['%24', '%50', '%55', '%110'],
               'dogru': 0,
               'aciklama': '%30 × %80 = %24.',
               'zorluk': 2},
              {'soru': 'Taban oranı %3 ve betimleme bilgisayar bilimci için 4 kat daha olası ise Bayes kuralına göre olasılık kaçtır?',
               'secenekler': ['%7', '%11', '%12', '%25'],
               'dogru': 1,
               'aciklama': 'Kitaba göre yeni inanç derecesi %11 olur (aynı kanıtla taban oranı %80 olsaydı %94,1).',
               'zorluk': 3},
              {'soru': 'Kitaba göre disiplinli Bayesçi akıl yürütmenin iki anahtarı nedir?',
               'secenekler': ['Makul taban oranına çapalan ve teşhis gücünü sorgula',
                              'Hızlı karar ver ve her zaman ilk izlenimine güven',
                              'En çarpıcı kanıtı seç ve taban oranını tamamen unut',
                              'Uzmanlara danış ve her durumda çoğunluğun görüşüne uy'],
               'dogru': 0,
               'aciklama': 'Bir sonucun olasılığına dair yargını makul bir taban oranına çapala; kanıtının teşhis gücünü sorgula.',
               'zorluk': 1},
              {'soru': 'Bayes kuralı adını kimden alır?',
               'secenekler': ['19. yüzyıl Fransız matematikçi Pierre Bayes',
                              '17. yüzyıl Hollandalı filozof Jan Bayes',
                              '18. yüzyıl İngiliz papaz Thomas Bayes',
                              '20. yüzyıl Amerikalı istatistikçi John Bayes'],
               'dogru': 2,
               'aciklama': 'Bayesçi istatistik, kanıt ışığında fikir değiştirmenin mantığına ilk büyük katkıyı yapan 18. yüzyıl İngiliz '
                           'papazı Thomas Bayes’in adını taşır.',
               'zorluk': 1}],
  'kartlar': [{'on': 'Taban oranı (base rate)', 'arka': 'Bir türün tüm topluluk içindeki oranı; bilgi yokken tahminin başlangıç noktası.'},
              {'on': 'Temsililik (representativeness)', 'arka': 'Bir vakanın stereotipe benzerliğine göre olasılık yargısı vermek.'},
              {'on': 'Tom W betimlemesi',
               'arka': 'Zeki ama yaratıcı değil, düzen ve derli toplu sistem sever, bayat kelime oyunları, az sempati, derin ahlak '
                       'duygusu; geçerliliği belirsiz testlerle yazıldı.'},
              {'on': 'Benzerlik sıralaması (1970’ler)',
               'arka': 'Bilgisayar bilimi, mühendislik, işletme, fizik/yaşam bilimleri, kütüphanecilik, hukuk, tıp, beşerî '
                       'bilimler/eğitim, sosyal bilimler/sosyal hizmet.'},
              {'on': 'Taban oranı karşıtı karakter',
               'arka': 'Tom W küçük alanlara iyi, en kalabalık alanlara kötü uyacak şekilde tasarlandı.'},
              {'on': 'Robyn Dawes', 'arka': 'İstatistikçi ve sezgi şüphecisi; “bilgisayar bilimci?” dedi. “Güçlüler bile düştü.”'},
              {'on': '114 öğrenci sonucu', 'arka': 'Olasılık sıralaması = benzerlik sıralaması; mükemmel ikame.'},
              {'on': 'Olasılık nedir?',
               'arka': 'Uzmanlar için öznel inanç derecesi; halk için belirsizlik, eğilim, akla yatkınlık ve sürprizle ilişkili bulanık '
                       'bir kavram.'},
              {'on': 'Zihinsel saçma (mental shotgun)',
               'arka': 'Olasılık sorusu daha kolay soruların cevaplarını çağırır; biri otomatik temsililik değerlendirmesidir.'},
              {'on': 'Elvis–dişçi', 'arka': 'İmgeler arasındaki uyumsuzluk otomatik algılanır; temsililik dil anlamada rutindir.'},
              {'on': 'Moneyball',
               'arka': 'Billy Beane (Oakland A’s) görünüş yerine geçmiş performans istatistiğiyle seçti; ucuz oyuncu, mükemmel sonuç.'},
              {'on': 'Temsililiğin erdemi',
               'arka': 'Çoğu zaman şanstan iyidir: arkadaş canlısı insanlar, uzun-zayıf basketbolcu, doktoralı NYT okuru, agresif genç '
                       'sürücü.'},
              {'on': 'Birinci günah', 'arka': 'Düşük taban oranlı olayları tahmin etmeye aşırı istek (metrodaki NYT okuru doktoralı mı?).'},
              {'on': 'Utangaç şiir sever',
               'arka': 'Çin edebiyatı değil işletme daha iyi bahis: büyük grupta daha çok çekingen şiir sever vardır.'},
              {'on': 'İstatistikçi gibi düşün',
               'arka': 'Schwarz: bu talimat taban oranı kullanımını artırır; “klinisyen gibi düşün” azaltır.'},
              {'on': 'Harvard yanak/kaş deneyi',
               'arka': 'Kaş çatanlar taban oranına biraz duyarlı oldu; ihmalin sebebi cehalet değil tembellik.'},
              {'on': 'İkinci günah', 'arka': 'Kanıtın kalitesine duyarsızlık; WYSIATI yüzünden değersiz bilgi doğruymuş gibi işlenir.'},
              {'on': 'Şüpheli kanıtta kural', 'arka': 'Olasılık yargılarını taban oranına yakın tut.'},
              {'on': 'Tom W’nin doğru cevabı',
               'arka': 'Önceki inançlara çok yakın kal; kalabalık alanları biraz düşür, nadir alanları biraz yükselt.'},
              {'on': 'Olasılık mantığı', 'arka': '%40 yağmur ⇒ %60 yağmamalı; yarın sabah için %50 olamaz. %30 × %80 = %24.'},
              {'on': 'Bayes kuralı', 'arka': 'Önceki inanç (taban oranı) + kanıtın teşhis gücü. %3 ve 4 kat → %11; %80 ve 4 kat → %94,1.'},
              {'on': 'Bayesçi iki anahtar', 'arka': 'Makul bir taban oranına çapalan; kanıtın teşhis gücünü sorgula.'},
              {'on': 'Konuşurken: bakımlı ofis',
               'arka': '“Çimler bakımlı, resepsiyonist yetkin, mobilyalar güzel; ama bu iyi yönetildiği anlamına gelmez. Umarım kurul '
                       'temsililiğe göre karar vermez.”'},
              {'on': 'Konuşurken: girişim',
               'arka': '“Bu girişim batamaz gibi görünüyor ama sektörün başarı taban oranı çok düşük. Bu vakanın farklı olduğunu nereden '
                       'biliyoruz?”'},
              {'on': 'Konuşurken: zayıf kanıt',
               'arka': '“Hep aynı hata: zayıf kanıttan nadir olayları tahmin etmek. Kanıt zayıfsa taban oranına bağlı kalınmalı.”'},
              {'on': 'Konuşurken: ağır rapor',
               'arka': '“Rapor çok ağır ve sağlam kanıta dayanıyor olabilir ama ne kadar eminiz? Belirsizliğe yer açmalıyız.”'}],
  'gorsel_sorular': []},
 {'id': 'dk26',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Linda: Az Olan Çoktur',
  'alt': 'Birleşim yanılgısı, akla yatkınlık ile olasılığın karışması ve “az çoktur” örüntüsü',
  'ozet': 'Linda problemi, temsililiğin basit bir mantık kuralını bile yenebildiğini gösterir: “feminist banka veznedarı” “banka '
          'veznedarı”ndan daha olası sanılır. Kahneman birleşim yanılgısını, ayrıntılı senaryoların ikna edici ama daha az olası olmasını, '
          'Hsee’nin tabak takımı deneyini ve “kaç kişi?” diye sormanın hatayı neden azalttığını anlatıyor. Bölüm, Linda probleminin yol '
          'açtığı bilimsel tartışmayla kapanıyor.',
  'dersler': [{'baslik': 'Linda’nın betimlemesi ve sekiz senaryo',
               'metin': 'Kahneman ve Amos’un en bilinen ve en tartışmalı deneyi Linda adlı hayali bir kadınla ilgiliydi. Linda otuz bir '
                        'yaşında, bekâr, açık sözlü ve çok zeki. Felsefe okumuş. Öğrenciyken ayrımcılık ve sosyal adalet konularıyla '
                        'derinden ilgilenmiş, nükleer karşıtı gösterilere de katılmış. 1980’lerde bu betimlemeyi duyan izleyiciler hep '
                        'gülerdi, çünkü Linda’nın o dönem radikal, politik öğrencileriyle ünlü Berkeley’de okuduğunu hemen anlarlardı. Bir '
                        'deneyde katılımcılara Linda için sekiz olası senaryo verildi: ilkokul öğretmeni; kitapçıda çalışıyor ve yoga '
                        'yapıyor; feminist harekette aktif; psikiyatrik sosyal hizmet uzmanı; Kadın Seçmenler Birliği üyesi; banka '
                        'veznedarı; sigorta satıcısı; banka veznedarı ve feminist harekette aktif. Yazar problemin yaşını gösterdiğini '
                        'kabul ediyor: Kadın Seçmenler Birliği eskisi kadar öne çıkmıyor, feminist “hareket” ifadesi de kadınların '
                        'statüsündeki değişim yüzünden tuhaf kaçıyor. Yine de yargılarda neredeyse tam bir uzlaşma bugün de tahmin '
                        'edilebilir: Linda aktif bir feministe çok iyi, kitapçıda çalışıp yoga yapan birine oldukça iyi, banka veznedarına '
                        'ya da sigorta satıcısına ise çok kötü uyar.',
               'noktalar': ['Linda: 31, bekâr, açık sözlü, zeki, felsefe mezunu, sosyal adalet ve nükleer karşıtı',
                            '1980’lerde izleyiciler Berkeley’i düşünüp gülerdi',
                            'Sekiz senaryo; kritik olanlar: “banka veznedarı” ve “feminist banka veznedarı”',
                            'Feministe çok iyi, veznedara çok kötü uyuyor'],
               'gorseller': []},
              {'baslik': 'Venn diyagramı: ayrıntı eklemek olasılığı ancak düşürür',
               'metin': 'Kritik soru şudur: Linda banka veznedarına mı, yoksa feminist harekette aktif bir banka veznedarına mı daha çok '
                        'benziyor? Herkes onun “feminist veznedar” fikrine, veznedar stereotipinden daha iyi uyduğunu kabul eder; '
                        'stereotipik veznedar feminist aktivist değildir ve bu ayrıntıyı eklemek daha tutarlı bir hikâye yaratır. Asıl '
                        'püf, olasılık yargısında gelir, çünkü iki senaryo arasında mantıksal bir ilişki vardır. Venn diyagramlarıyla '
                        'düşünün: feminist banka veznedarları kümesi tamamen banka veznedarları kümesinin içindedir; her feminist banka '
                        'veznedarı bir banka veznedarıdır. Bu yüzden Linda’nın feminist veznedar olma olasılığı, veznedar olma '
                        'olasılığından düşük olmak zorundadır. Olası bir olayı daha ayrıntılı tanımladığınızda olasılığını ancak '
                        'düşürebilirsiniz. Problem böylece temsililik sezgisi ile olasılık mantığı arasında bir çatışma kurar.',
               'noktalar': ['Feminist veznedar, veznedar stereotipinden daha tutarlı bir hikâye',
                            'Feminist veznedarlar kümesi, veznedarlar kümesinin alt kümesidir',
                            'P(feminist veznedar) ≤ P(veznedar)',
                            'Ayrıntı eklemek olasılığı ancak düşürür',
                            'Temsililik ile mantık çatışması'],
               'gorseller': []},
              {'baslik': 'Gri metal masa: temsililik mantığı yendi',
               'metin': 'İlk deney gruplar arası (between-subjects) tasarımdı: her katılımcı kritik maddelerden sadece birini içeren yedi '
                        'sonuçluk bir liste gördü. Bazıları benzerliğe, bazıları olasılığa göre sıraladı; Tom W’de olduğu gibi iki '
                        'sıralama aynıydı ve “feminist veznedar” ikisinde de “veznedar”dan yukarıdaydı. Sonra denek içi (within-subject) '
                        'tasarıma geçtiler: “banka veznedarı” altıncı, “feminist banka veznedarı” son sırada olan listeyi kullandılar. '
                        'Katılımcıların iki sonuç arasındaki ilişkiyi fark edip mantığa uygun sıralayacağından o kadar emindiler ki özel '
                        'bir deney yapmaya bile gerek görmediler. Laboratuvarda başka bir deney yürüten asistan, katılımcılara ödeme '
                        'almadan hemen önce, çıkış yaparken yeni Linda anketini doldurttu. Asistanın masasındaki tepside on kadar anket '
                        'birikmişti ki Kahneman göz attı ve hepsinin “feminist veznedar”ı daha olası sıraladığını gördü. O kadar şaşırdı '
                        'ki gri metal masanın rengine ve herkesin nerede durduğuna dair bir “flaş bellek” anısı hâlâ duruyor. Hemen Amos’u '
                        'arayıp heyecanla haber verdi: mantığı temsililikle karşı karşıya getirmişlerdi ve temsililik kazanmıştı!',
               'noktalar': ['Gruplar arası: benzerlik sıralaması = olasılık sıralaması',
                            'Denek içi: veznedar 6., feminist veznedar 8. sırada',
                            'Özel deney gereksiz sanıldı; anket çıkışta dolduruldu',
                            '~10 anketin hepsi “feminist veznedar”ı daha olası buldu',
                            'Gri metal masa: flaş bellek anısı'],
               'gorseller': []},
              {'baslik': '%89, %85 ve “Ne olmuş yani?”',
               'metin': 'Bu kitabın diliyle bir Sistem 2 başarısızlığı gözlemlemişlerdi: iki sonuç aynı sıralamada olduğu için '
                        'katılımcıların mantık kuralının ilgisini fark etme fırsatı vardı, ama bu fırsatı kullanmadılar. Deneyi '
                        'genişlettiklerinde örneklemdeki lisans öğrencilerinin %89’unun olasılık mantığını ihlal ettiğini buldular. '
                        'İstatistik bilgisi yüksek katılımcıların daha iyi yapacağından emin olarak anketi Stanford İşletme Yüksek Okulu '
                        'karar bilimi doktora öğrencilerine uyguladılar; hepsi ileri düzey olasılık, istatistik ve karar teorisi dersleri '
                        'almıştı. Yine şaşırdılar: bunların %85’i de “feminist veznedar”ı daha olası sıraladı. Sonradan “giderek '
                        'çaresizleşen” diye tanımladıkları girişimlerle büyük gruplara sadece iki seçenekli yalın soruyu sordular: “Linda '
                        'bir banka veznedarıdır” mı, “Linda bir banka veznedarıdır ve feminist harekette aktiftir” mi daha olası? Birkaç '
                        'büyük üniversitede lisans öğrencilerinin yaklaşık %85-90’ı mantığa aykırı biçimde ikincisini seçti. Günahkârların '
                        'utancı yok gibiydi: Kahneman büyük lisans sınıfına biraz öfkeyle “Temel bir mantık kuralını çiğnediğinizin '
                        'farkında mısınız?” diye sorduğunda arka sıradan biri “Ne olmuş yani?” diye bağırdı; aynı hatayı yapan bir '
                        'lisansüstü öğrenci de “Sadece fikrimi sorduğunuzu sandım” dedi.',
               'noktalar': ['Lisans öğrencilerinin %89’u mantığı ihlal etti',
                            'Stanford karar bilimi doktora öğrencilerinin %85’i de',
                            'İki seçenekli yalın sürümde %85-90 yanlış',
                            '“Ne olmuş yani?” ve “Sadece fikrimi sorduğunuzu sandım”',
                            'Fırsat vardı ama Sistem 2 kullanmadı'],
               'gorseller': []},
              {'baslik': 'Birleşim yanılgısı (conjunction fallacy) ve Gould’un homunkulusu',
               'metin': '“Yanılgı” (fallacy) kelimesi genel olarak insanların açıkça ilgili bir mantık kuralını uygulamadığı durumlar için '
                        'kullanılır. Kahneman ve Amos birleşim yanılgısı kavramını tanıttı: doğrudan bir karşılaştırmada iki olayın '
                        'birleşimini (burada veznedar ve feminist) olaylardan birinden (veznedar) daha olası yargılamak. Müller-Lyer '
                        'illüzyonunda olduğu gibi yanılgı, ne olduğunu fark ettiğinizde bile çekiciliğini korur. Doğa bilimci Stephen Jay '
                        'Gould, Linda problemiyle kendi mücadelesini anlatmıştır: doğru cevabı elbette biliyordu, ama yazdığına göre '
                        '“kafamdaki küçük bir homunkulus zıplayıp bana bağırmaya devam ediyor: ‘Ama o sadece veznedar olamaz; betimlemeyi '
                        'oku.’” Bu küçük homunkulus, elbette Gould’un ısrarla konuşan Sistem 1’idir; Gould bunu yazdığında iki sistem '
                        'terminolojisi henüz yoktu.',
               'noktalar': ['Yanılgı: açıkça ilgili mantık kuralını uygulamamak',
                            'Birleşim yanılgısı: A ve B’yi tek başına A’dan olası bulmak',
                            'Müller-Lyer gibi: bilinse de çekiciliğini korur',
                            'Gould’un homunkulusu = Sistem 1’in ısrarlı sesi'],
               'gorseller': []},
              {'baslik': '%64’e karşı %15: açık karşılaştırma Sistem 2’yi uyandırır',
               'metin': 'Linda’nın kısa sürümünde doğru cevabın çoğunluk olduğu tek bir çalışma vardı: Stanford ve Berkeley’deki sosyal '
                        'bilimler lisansüstü öğrencilerinin %64’ü “feminist veznedar”ı “veznedar”dan daha az olası doğru biçimde '
                        'değerlendirdi. Sekiz sonuçlu orijinal sürümde benzer bir grubun yalnızca %15’i bu seçimi yapmıştı. Fark '
                        'öğreticidir: uzun sürümde iki kritik sonucu araya giren bir madde (sigorta satıcısı) ayırıyordu ve okuyucular her '
                        'sonucu karşılaştırmadan bağımsız değerlendirdi. Kısa sürüm ise açık bir karşılaştırma gerektiriyordu; bu Sistem '
                        '2’yi harekete geçirdi ve istatistik bilgisi yüksek öğrencilerin çoğunun yanılgıdan kaçınmasını sağladı. Ne yazık '
                        'ki bu bilgili grubun yanlış seçen azımsanmayacak kısmının (%36) akıl yürütmesi incelenmedi. Tom W ve Linda '
                        'problemlerindeki olasılık yargıları tam olarak temsililik (stereotipe benzerlik) yargılarına karşılık geliyordu. '
                        'Temsililik, birlikte üretilmesi muhtemel yakın ilişkili temel değerlendirmeler kümesine aittir. En temsili '
                        'sonuçlar kişilik betimlemesiyle birleşerek en tutarlı hikâyeleri üretir; en tutarlı hikâyeler en olası olanlar '
                        'değildir ama akla yatkındır ve tutarlılık, akla yatkınlık ve olasılık kavramları dikkatsizler tarafından kolayca '
                        'karıştırılır.',
               'noktalar': ['Kısa sürüm: Stanford/Berkeley sosyal bilim lisansüstü %64 doğru',
                            'Sekiz sonuçlu sürüm: benzer grupta sadece %15 doğru',
                            'Araya giren madde (sigorta satıcısı) karşılaştırmayı engelledi',
                            'Açık karşılaştırma Sistem 2’yi harekete geçirir',
                            'Tutarlılık, akla yatkınlık ve olasılık kolayca karıştırılır'],
               'gorseller': []},
              {'baslik': 'Senaryo tuzağı: ayrıntı ikna eder ama gerçekleşme ihtimalini düşürür',
               'metin': 'Akla yatkınlığın eleştirisiz biçimde olasılık yerine konması, senaryolar tahmin aracı olarak kullanıldığında '
                        'zararlı sonuçlar doğurur. İki senaryo farklı gruplara verildi ve olasılıklarını değerlendirmeleri istendi: '
                        '“Gelecek yıl Kuzey Amerika’nın bir yerinde 1.000’den fazla kişinin boğulduğu büyük bir sel” ve “Gelecek yıl bir '
                        'ara Kaliforniya’da, 1.000’den fazla kişinin boğulduğu bir sele yol açan deprem.” Kaliforniya depremi senaryosu '
                        'daha akla yatkındır ama olasılığı kesinlikle daha düşüktür. Beklendiği gibi daha zengin, daha ayrıntılı senaryo '
                        'mantığa aykırı biçimde daha olası bulundu. Bu, tahminciler ve müşterileri için bir tuzaktır: senaryolara ayrıntı '
                        'eklemek onları daha ikna edici ama gerçekleşme açısından daha az olası yapar. Öte yandan “Mark’ın saçı var / '
                        'Mark’ın sarı saçı var” ya da “Jane öğretmen / Jane öğretmen ve işe yürüyerek gidiyor” sorularının mantıksal '
                        'yapısı Linda ile aynıdır ama yanılgı doğurmaz; çünkü ayrıntılı seçenek sadece daha ayrıntılıdır, daha akla yatkın '
                        'ya da daha iyi bir hikâye değildir. Rakip bir sezgi yoksa mantık kazanır.',
               'noktalar': ['Kuzey Amerika seli vs Kaliforniya depremi kaynaklı sel (1.000+ boğulan)',
                            'Ayrıntılı senaryo daha olası bulundu (mantığa aykırı)',
                            'Ayrıntı: daha ikna edici, daha az olası',
                            'Mark’ın saçı / sarı saçı; Jane öğretmen / yürüyen öğretmen: yanılgı yok',
                            'Rakip sezgi yoksa mantık kazanır'],
               'gorseller': []},
              {'baslik': 'Hsee’nin tabak takımları: az olan çoktur (less is more)',
               'metin': 'Chicago Üniversitesi’nden Christopher Hsee, katılımcılardan normalde 30-60 dolar arasında satılan tabak '
                        'takımlarına bir mağazanın tasfiye satışında fiyat biçmelerini istedi. A takımı 40 parçaydı: 8 yemek tabağı, 8 '
                        'çorba/salata kâsesi, 8 tatlı tabağı (hepsi sağlam), 8 fincan (2’si kırık) ve 8 fincan tabağı (7’si kırık). B '
                        'takımı 24 parçaydı: 8 yemek tabağı, 8 kâse, 8 tatlı tabağı, hepsi sağlam. Bir grup iki takımı yan yana gördü '
                        '(birlikte değerlendirme, joint evaluation; denek içi); diğer iki grup sadece birini gördü (tekil değerlendirme, '
                        'single evaluation; gruplar arası). A takımı B’nin bütün parçalarını ve yedi sağlam parça daha içerdiği için daha '
                        'değerli olmalıdır; nitekim birlikte değerlendirmede katılımcılar A’ya biraz daha fazla ödemeye razıydı: 32 dolara '
                        'karşı 30 dolar. Tekil değerlendirmede sonuç tersine döndü: B, A’dan çok daha yüksek fiyatlandı: 33 dolara karşı '
                        '23 dolar. Sebebi şu: takımlar normlar ve prototiplerle temsil edilir; A’daki parçaların ortalama değeri çok daha '
                        'düşüktür, çünkü kimse kırık tabağa para vermek istemez. Ortalama değerlendirmeye hâkim olursa B’nin daha değerli '
                        'bulunması şaşırtıcı değildir. Hsee bu örüntüye “az olan çoktur” dedi: A’dan 16 parça (7’si sağlam) çıkarmak '
                        'değerini artırır.',
               'noktalar': ['A: 40 parça (fincanların 2’si, fincan tabaklarının 7’si kırık); B: 24 sağlam parça',
                            'Birlikte değerlendirme: A 32$, B 30$ (mantıklı)',
                            'Tekil değerlendirme: B 33$, A 23$ (az olan çoktur)',
                            'Sistem 1 takımı ortalama/prototip ile temsil eder',
                            'A’dan 16 parça (7’si sağlam) çıkarmak değeri artırır'],
               'gorseller': []},
              {'baslik': 'Beyzbol kartları, toplamsal değişkenler ve Linda ile ortak yapı',
               'metin': 'Hsee’nin bulgusunu deneysel ekonomist John List gerçek bir beyzbol kartı piyasasında tekrarladı. On yüksek '
                        'değerli karttan oluşan setleri ve bunlara üç mütevazı değerli kart eklenmiş özdeş setleri açık artırmaya çıkardı. '
                        'Tabak deneyindeki gibi büyük setler birlikte değerlendirmede daha değerli, tekil değerlendirmede daha değersiz '
                        'bulundu. Ekonomi teorisi açısından bu rahatsız edicidir: bir tabak takımının ya da kart koleksiyonunun ekonomik '
                        'değeri toplam benzeri (sum-like) bir değişkendir; sete pozitif değerli bir parça eklemek değeri ancak '
                        'artırabilir. Linda problemi ile tabak problemi tamamen aynı yapıdadır; olasılık da ekonomik değer gibi toplam '
                        'benzeri bir değişkendir: P(Linda veznedar) = P(Linda feminist veznedar) + P(Linda feminist olmayan veznedar). '
                        'Tekil değerlendirmelerde Linda probleminin de “az olan çoktur” örüntüsü üretmesinin sebebi budur: Sistem 1 '
                        'toplamak yerine ortalama alır; feminist olmayan veznedarlar kümeden çıkarılınca öznel olasılık artar. Ama '
                        'değişkenin toplam benzeri doğası olasılıkta paraya göre daha az belirgindir. Bu yüzden birlikte değerlendirme '
                        'hatayı Hsee’nin deneyinde ortadan kaldırır, Linda deneyinde kaldırmaz.',
               'noktalar': ['John List: 10 değerli kart vs +3 mütevazı kart; aynı tersine dönüş',
                            'Değer toplam benzeri bir değişkendir; olasılık da öyle',
                            'P(veznedar) = P(feminist veznedar) + P(feminist olmayan veznedar)',
                            'Sistem 1 toplamak yerine ortalama alır',
                            'Birlikte değerlendirme tabakta hatayı giderir, Linda’da gidermez'],
               'gorseller': []},
              {'baslik': 'Borg ve Wimbledon; yeşil-kırmızı zar',
               'metin': 'Birlikte değerlendirmeye rağmen ayakta kalan tek birleşim hatası Linda değildi. Bir çalışmada katılımcılardan bir '
                        'sonraki Wimbledon turnuvası için dört olası sonucu en olasıdan en az olasıya sıralamaları istendi; çalışma '
                        'yapıldığında dönemin hâkim tenisçisi Björn Borg’du. Seçenekler: A) Borg maçı kazanacak. B) Borg ilk seti '
                        'kaybedecek. C) Borg ilk seti kaybedip maçı kazanacak. D) Borg ilk seti kazanıp maçı kaybedecek. Kritik maddeler B '
                        've C’dir; B daha kapsayıcı olaydır ve olasılığı, kapsadığı bir olayınkinden yüksek olmalıdır. Mantığa aykırı ama '
                        'temsililiğe ve akla yatkınlığa uygun biçimde katılımcıların %72’si B’ye C’den düşük olasılık verdi. Yanılgının '
                        '“olasılık” kelimesinin yanlış anlaşılmasından kaynaklandığı itirazına karşı, olayların kelimelerle anlatılmadığı '
                        've “olasılık” teriminin hiç geçmediği bir problem kurdular: dört yüzü yeşil, iki yüzü kırmızı olan normal bir zar '
                        '20 kez atılacak. Katılımcılar üç yeşil (Y) / kırmızı (K) dizisinden birini seçecek, seçtikleri dizi çıkarsa '
                        '(varsayımsal olarak) 25 dolar kazanacaklardı: KYKKK, YKYKKK, YKKKKK. Zarda yeşil yüz kırmızının iki katı olduğu '
                        'için ilk dizi pek temsili değildir (Linda’nın veznedar olması gibi). İkinci dizi altı atış içerir ve iki Y ile '
                        'zara daha iyi uyar; ama ilk dizinin başına bir Y eklenerek kurulmuştur, bu yüzden ancak daha az olası olabilir '
                        '(feminist veznedarın sözsüz karşılığı). Katılımcıların neredeyse üçte ikisi ikinci diziye oynamayı tercih etti. '
                        'Ancak iki seçeneğin gerekçeleri sunulduğunda büyük çoğunluk doğru gerekçeyi (ilk diziyi destekleyeni) daha ikna '
                        'edici buldu.',
               'noktalar': ['Borg: B (ilk seti kaybeder) C’yi (ilk seti kaybedip kazanır) kapsar',
                            '%72, B’ye C’den düşük olasılık verdi',
                            'Zar: 4 yeşil, 2 kırmızı yüz; 20 atış; 25$ ödül',
                            'YKYKKK = KYKKK’nın başına Y eklenmiş hâli; daha az olası',
                            '~2/3 ikinci diziyi seçti; gerekçeler görülünce çoğunluk doğruyu buldu'],
               'gorseller': []},
              {'baslik': 'Atılım: “Yüzde kaç?” yerine “100 kişiden kaçı?”',
               'metin': 'Sonraki problem bir atılımdı, çünkü sonunda birleşim yanılgısının çok azaldığı bir koşul buldular. İki grup aynı '
                        'problemin biraz farklı iki sürümünü gördü: Britanya Kolumbiyası’nda her yaştan ve meslekten yetişkin erkeklerden '
                        'oluşan bir örneklemde sağlık araştırması yapıldı. Soldaki sürüm “Araştırmaya katılan erkeklerin yüzde kaçı bir ya '
                        'da daha fazla kalp krizi geçirmiştir?” ve “yüzde kaçı hem 55 yaşın üzerindedir hem de kalp krizi geçirmiştir?” '
                        'diye sordu. Sağdaki sürüm aynı şeyi “100 katılımcının kaçı…?” diye sordu. Hata oranı soldaki sürümü görenlerde '
                        '%65, sağdakini görenlerde sadece %25’ti. Olası açıklama: 100 kişiye atıf zihinde mekânsal bir temsil canlandırır. '
                        'Bir odadaki kalabalığa “Adı A’dan L’ye kadar harflerle başlayanlar ön sol köşeye toplansın” dendiğini, sonra daha '
                        'da gruplara ayrıldıklarını düşünün; kapsama ilişkisi artık açıktır, adı C ile başlayanlar ön sol köşedeki '
                        'kalabalığın alt kümesidir. Sağlık sorusunda kalp krizi geçirenler odanın bir köşesine toplanır ve bazıları 55 '
                        'yaşından gençtir. Herkes bu canlı imgeyi paylaşmayabilir, ama sonraki pek çok deney “sıklık temsili” (frequency '
                        'representation) denen bu biçimin bir grubun diğerinin tamamen içinde olduğunu görmeyi kolaylaştırdığını gösterdi. '
                        '“Kaç kişi?” diye sorulan soru bireyleri düşündürür, “yüzde kaç?” diye sorulan aynı soru düşündürmez.',
               'noktalar': ['Sağlık araştırması: Britanya Kolumbiyası’ndaki yetişkin erkekler',
                            '“Yüzde kaç?” sürümü: %65 hata',
                            '“100 katılımcının kaçı?” sürümü: %25 hata',
                            'Sıklık temsili kapsama ilişkisini görünür kılar (oda köşesi imgesi)',
                            '“Kaç kişi?” bireyleri düşündürür'],
               'gorseller': ['r012']},
              {'baslik': 'Tembel Sistem 2, tartışmanın normları ve “Az çoktur üzerine konuşurken”',
               'metin': 'Bu çalışmalardan çıkan bir sonuç, Sistem 2’nin pek de uyanık olmadığıdır. Katılımcılar Venn diyagramlarının '
                        'mantığını “biliyordu” ama bütün bilgi önlerindeyken bile güvenilir biçimde uygulamadılar. Tabak deneyinde ve “kaç '
                        'kişi?” biçiminde saçmalık kolayca fark edildi, ama orijinal Linda probleminde binlerce kişi fark etmedi; birleşim '
                        'akla yatkın göründü ve Sistem 2’nin onayı için bu yetti. Yazara göre bir sonraki tatilleri buna bağlı olsaydı, '
                        'sınırsız süre verilseydi ve emin olana kadar cevap vermemeleri söylenseydi çoğu katılımcı yanılgıdan kaçınırdı; '
                        'ama öyle değildi, kısa sürede “sadece fikirleri soruluyormuş” gibi cevapladılar. Tabak ve Linda aynı yapıda ama '
                        'farklı sonuç verir: tabakta gruplar arası koşulda sezgi, birlikte değerlendirmede mantık hâkimdir; Linda’da sezgi '
                        'çoğu zaman birlikte değerlendirmede bile mantığı yener. Kahneman ve Amos bu bariz mantık ihlallerinin şüphecileri '
                        'ikna edeceğini sandılar; yanıldılar. Linda problemi eleştirmenler için bir mıknatıs oldu; bazıları “olasılık” '
                        'kelimesinin “akla yatkınlık” gibi anlaşılmasının makul olduğunu öne sürdü ve tek bir yanılsama '
                        'zayıflatılabiliyorsa diğerlerinin de zayıflatılabileceği iddia edildi. Gruplar arası deneylerden gelen kanıtlar '
                        'çürütülmedi, sadece ele alınmadı. Sonuç: çalışmalarının halk arasında görünürlüğü arttı, alandaki akademisyenler '
                        'gözünde güvenilirliklerinde ise küçük bir çentik oluştu. Yazar mahkemeleri örnek veriyor: avukatlar bir davayı '
                        'yıkmak için en güçlü argümanlara şüphe düşürür, bir tanığı itibarsızlaştırmak için ifadenin en zayıf kısmına '
                        'odaklanır; siyasette de zayıf noktaya odaklanmak normaldir. Bilimsel tartışmada uygun bulmasa da bunu hayatın bir '
                        'gerçeği olarak kabul etmiş. Israrlı Linda eleştirmeni Ralph Hertwig’e neden sadece birleşim yanılgısına '
                        'odaklandıklarını sorduğunda Hertwig gülümseyip “Daha ilginçti” demiş. Bölüm sonu cümleleri: çok karmaşık bir '
                        'senaryo kurup ona “yüksek olasılıklı” dediler, oysa sadece akla yatkın bir hikâye; pahalı ürüne ucuz bir hediye '
                        'ekleyip bütün teklifi daha az çekici yaptılar, az olan çoktur; doğrudan karşılaştırma çoğu durumda insanları daha '
                        'dikkatli ve mantıklı yapar, ama her zaman değil.',
               'noktalar': ['Sistem 2 pek uyanık değil; akla yatkınlık onayı için yeter',
                            'Tabakta birlikte değerlendirme mantığı getirir; Linda’da çoğu zaman getirmez',
                            'Linda eleştirmenler için mıknatıs oldu; gruplar arası kanıtlar ele alınmadı',
                            'Hertwig: “Daha ilginçti”',
                            '“Karmaşık senaryo olası değil, sadece akla yatkın”',
                            '“Pahalı ürüne ucuz hediye eklemek teklifi zayıflattı”'],
               'gorseller': []}],
  'puf': ['Bir yatırım tezinde her yeni “ve” adımını gördüğünde (şu olacak VE şu olacak VE şu olacak) toplam olasılığın düştüğünü hatırla; '
          'adımların olasılıklarını çarp.',
          'Danışmanın ya da analistin sunduğu çok ayrıntılı, tutarlı senaryoya “ikna edici mi?” değil “olası mı?” sorusuyla bak.',
          'Olasılıkları yüzde yerine “100 kişiden/vakadan kaçı?” diye düşün; kapsama ilişkilerini görmek kolaylaşır.',
          'Bir paketi satarken iyi ürüne düşük kaliteli bir “hediye” eklemek, tekil değerlendirmede bütün teklifin değerini düşürebilir.',
          'Tek başına sunulacak bir ürün veya özgeçmişte zayıf maddeleri çıkar; ortalama izlenimi düşürürler (az olan çoktur).',
          'Seçenekleri yan yana karşılaştırmak genellikle daha mantıklı karar verdirir; önemli kararlarda alternatifleri tek tek değil '
          'birlikte değerlendir.',
          'Ama yan yana karşılaştırmanın da yetmediği durumlar olduğunu bil; akla yatkın hikâye mantığı yine yenebilir.',
          'Kafandaki “ama hikâyeye çok uyuyor” sesini Gould’un homunkulusu olarak tanı ve küme mantığını kontrol et.',
          'Bir şirket hakkında “önce şu olur, sonra bu olur, sonunda hisse ikiye katlanır” anlatısı ne kadar ayrıntılıysa o kadar temkinli '
          'ol.',
          'Önemli bir olasılık kararında yavaşla ve kendine “bu bir alt küme mi?” diye sor; Sistem 2 tembeldir, onu bilinçli çağır.',
          'Bir tartışmada karşı taraf sadece en zayıf örneğine saldırıyorsa, bunun bütün kanıtı çürütmediğini hatırla.',
          'Senaryo planlamasında daha az ayrıntılı, daha geniş kategorileri de ayrıca değerlendir; geniş olay her zaman daha olasıdır.'],
  'senaryolar': [{'durum': 'Bir strateji danışmanı “Gelecek yıl faizler düşecek, bunun üzerine konut talebi patlayacak ve inşaat hisseleri '
                           'iki katına çıkacak” senaryosunu çok ikna edici bir sunumla anlatıyor ve buna “yüksek olasılıklı” diyor.',
                  'soru': 'Bölümün bakış açısına göre en doğru değerlendirme hangisi?',
                  'secenekler': ['Ayrıntı arttıkça senaryo daha olası ve güvenilir hâle gelir',
                                 'Her halka olasılığı düşürür; senaryo akla yatkın ama olası değil',
                                 'Sunum ikna ediciyse olasılık da kesinlikle yüksektir',
                                 'Senaryodaki adımların sırası olasılığı hiç etkilemez, hepsi eşittir'],
                  'dogru': 1,
                  'aciklama': 'Ayrıntı eklemek senaryoyu daha ikna edici ama daha az olası yapar. Bölüm sonundaki cümle: Çok karmaşık bir '
                              'senaryo kurup ona yüksek olasılıklı dediler; değil, sadece akla yatkın bir hikâye.'},
                 {'durum': 'Bir e-ticaret şirketi 2.000 TL’lik kaliteli bir kahve makinesine, kampanya olarak ucuz plastik bir kupa seti '
                           'ekleyerek satıyor. Satışlar beklenmedik biçimde düşüyor.',
                  'soru': 'Bölümdeki hangi kavram bu sonucu açıklar?',
                  'secenekler': ['Az olan çoktur: ucuz ek, ortalama izlenimi düşürür',
                                 'Çapalama: kupa seti, ürünün fiyat algısını aşağı çapalar',
                                 'Kullanılabilirlik: kupa seti akla kolay gelir',
                                 'Ortalamaya gerileme: satışlar zaten düşecekti'],
                  'dogru': 0,
                  'aciklama': 'Bölüm sonundaki cümle: Pahalı ürüne ucuz bir hediye ekleyip bütün teklifi daha az çekici yaptılar. Tekil '
                              'değerlendirmede Sistem 1 toplamak yerine ortalama alır.'},
                 {'durum': 'Bir arkadaşın, futbolda favori takım hakkında “Maçı kazanır” ile “İlk yarıyı geride kapatıp maçı kazanır” '
                           'seçeneklerinden ikincisinin daha olası olduğunu söylüyor, çünkü “bu takımın karakteri bu.”',
                  'soru': 'Bu düşünce bölümdeki hangi örnekle aynı yapıdadır?',
                  'secenekler': ['Borg’un ilk seti kaybedip maçı kazanması',
                                 'Hsee’nin tekil değerlendirmedeki tabak takımları',
                                 'Kaliforniya depremi ve sel senaryosu',
                                 'Gandhi’nin ölüm yaşı ve çapalama'],
                  'dogru': 0,
                  'aciklama': 'Wimbledon örneğinde %72, “ilk seti kaybeder” olayına “ilk seti kaybedip maçı kazanır” olayından daha düşük '
                              'olasılık verdi. İkinci olay birinciyi kapsamak bir yana, onun alt kümesidir; daha olası olamaz.'},
                 {'durum': 'Bir sigorta şirketi müşterilere iki farklı broşür test ediyor: biri “poliçe sahiplerinin %8’i yılda en az bir '
                           'hasar bildirir” diyor, diğeri “her 100 poliçe sahibinden 8’i yılda en az bir hasar bildirir.”',
                  'soru': 'Bölümdeki bulgulara göre hangi biçim kapsama ilişkilerini anlamayı kolaylaştırır?',
                  'secenekler': ['Yüzde biçimi, çünkü daha bilimsel görünür',
                                 'İkisi tamamen eşdeğerdir, algı farkı yoktur',
                                 'Sıklık biçimi; “100 kişiden 8’i” bireyleri düşündürür',
                                 'Yüzde biçimi, çünkü hem daha kısa hem de daha akılda kalıcıdır'],
                  'dogru': 2,
                  'aciklama': 'Sağlık araştırması deneyinde “yüzde kaç?” sürümünde hata %65, “100 katılımcıdan kaçı?” sürümünde %25’ti. '
                              'Sıklık temsili bireyleri ve alt grupları görünür kılar.'},
                 {'durum': 'Bir işe alım uzmanı adaya dair betimlemeyi okuyor: “Detaycı, sayılarla arası iyi, düzenli.” Sonra adayın '
                           '“muhasebeci” olma ihtimalini “muhasebeci ve hafta sonları satranç kulübünde gönüllü” olma ihtimalinden düşük '
                           'buluyor.',
                  'soru': 'Uzmanın hatası nedir?',
                  'secenekler': ['Taban oranını fazla önemsemek',
                                 'Çapalamaya karşı fazla direnmek',
                                 'Birleşim yanılgısı yapmak',
                                 'Örneklem büyüklüğünü abartmak'],
                  'dogru': 2,
                  'aciklama': 'İki özelliğin birleşimini tek bir özellikten daha olası bulmak birleşim yanılgısıdır; her “muhasebeci ve '
                              'satranç gönüllüsü” zaten muhasebecidir.'},
                 {'durum': 'Özgeçmişini güncelleyen bir arkadaşın, iki prestijli iş deneyiminin altına lisede yaptığı kısa süreli, ilgisiz '
                           'üç işi de eklemek istiyor: “Ne kadar çok o kadar iyi.”',
                  'soru': 'Hsee’nin bulgusuna göre özgeçmiş tek başına değerlendirildiğinde ne olabilir?',
                  'secenekler': ['Toplam deneyim arttığı için kesinlikle daha güçlü görünür',
                                 'Zayıf maddeler ortalama izlenimi düşürüp değeri azaltabilir',
                                 'Okuyan kişi sadece en iyi maddeye bakıp diğerlerini atlar',
                                 'Ek maddelerin hiçbir etkisi olmaz, sonuç her durumda aynı kalır'],
                  'dogru': 1,
                  'aciklama': 'Tekil değerlendirmede Sistem 1 setleri ortalama ve prototiple temsil eder; kırık tabaklar gibi zayıf '
                              'parçalar bütünün değerini düşürür (az olan çoktur).'},
                 {'durum': 'Bir yatırım komitesinde iki fon yöneticisinin performansı ayrı toplantılarda değil, aynı tabloda yan yana '
                           'sunuluyor.',
                  'soru': 'Bölüme göre bu düzenleme hakkında en doğru ifade hangisi?',
                  'secenekler': ['Yan yana görmek mantıklı kararı her zaman ve kesinlikle garanti eder',
                                 'Yan yana görmenin karar kalitesine hiçbir etkisi yoktur',
                                 'Doğrudan karşılaştırma genellikle yardımcı olur ama her zaman değil',
                                 'Ayrı ayrı sunmak her zaman daha mantıklı kararlar verdirir'],
                  'dogru': 2,
                  'aciklama': 'Bölüm sonu cümlesi: Çoğu durumda doğrudan karşılaştırma insanları daha dikkatli ve mantıklı yapar, ama her '
                              'zaman değil; bazen doğru cevap gözünüzün önündeyken bile sezgi mantığı yener.'},
                 {'durum': 'Bir arkadaşın Linda problemini çözdükten sonra doğru cevabı öğreniyor ama “Yine de içimden bir ses ‘sadece '
                           'veznedar olamaz’ diyor” diye itiraf ediyor.',
                  'soru': 'Bölüme göre bu durum neyi gösterir?',
                  'secenekler': ['Arkadaşının mantık kurallarını anlamadığını',
                                 'Sezginin bu tür problemlerde daha güvenilir olduğunu',
                                 'Linda probleminin gerçekte yanlış kurulduğunu',
                                 'Yanılgının, bilinse bile çekiciliğini koruduğunu'],
                  'dogru': 3,
                  'aciklama': 'Müller-Lyer illüzyonu gibi birleşim yanılgısı da fark edildiğinde bile çekiciliğini korur. Gould’un '
                              '“homunkulusu” bunu anlatır; o ses Sistem 1’dir.'}],
  'sorular': [{'soru': 'Kitaptaki tanıma göre birleşim yanılgısı nedir?',
               'secenekler': ['Doğrudan karşılaştırmada A ve B’yi tek başına A’dan olası bulmak',
                              'Bir olayı kendisine çok benzeyen başka bir olayla sürekli karıştırmak',
                              'Küçük örneklemden büyük bir kitle hakkında genelleme yapmak',
                              'Bir olayın olasılığını ilk duyulan sayıya göre belirlemek'],
               'dogru': 0,
               'aciklama': 'Birleşim yanılgısı, doğrudan bir karşılaştırmada iki olayın birleşimini olaylardan birinden daha olası '
                           'yargılamaktır.',
               'zorluk': 1},
              {'soru': '1980’lerde Linda betimlemesini duyan izleyiciler neden gülerdi?',
               'secenekler': ['Linda’nın banka veznedarı olmasını komik buldukları için',
                              'Betimleme çok uzun ve ayrıntılı olduğu için',
                              'Linda’nın Berkeley’de okuduğunu hemen çıkardıkları için',
                              'Kahneman betimlemeyi espriyle anlattığı için'],
               'dogru': 2,
               'aciklama': 'Berkeley o dönem radikal, politik öğrencileriyle ünlüydü; izleyiciler Linda’nın orada okuduğunu hemen '
                           'anlıyordu.',
               'zorluk': 2},
              {'soru': 'Linda listesinde “banka veznedarı” ve “feminist banka veznedarı” hangi sıralardaydı?',
               'secenekler': ['İlk iki sırada', 'Ortada, 4. ve 5. sırada', '3. ve 5. sırada', '6. ve son (8.) sırada'],
               'dogru': 3,
               'aciklama': 'Denek içi sürümde “banka veznedarı” altıncı, “feminist banka veznedarı” son maddeydi.',
               'zorluk': 2},
              {'soru': 'Genişletilmiş deneyde lisans öğrencilerinin yüzde kaçı olasılık mantığını ihlal etti?',
               'secenekler': ['%64', '%72', '%85', '%89'],
               'dogru': 3,
               'aciklama': 'Lisans öğrencilerinin %89’u ihlal etti; Stanford karar bilimi doktora öğrencilerinde oran %85’ti.',
               'zorluk': 2},
              {'soru': 'Stanford İşletme Yüksek Okulu karar bilimi doktora öğrencilerinde sonuç ne oldu?',
               'secenekler': ['%85’i “feminist veznedar”ı daha olası sıraladı',
                              'Neredeyse tamamı mantığa uygun doğru cevap verdi',
                              'Yarısı doğru, yarısı yanlış cevap verdi',
                              'Soruyu anlamsız bulup cevaplamadılar'],
               'dogru': 0,
               'aciklama': 'İleri düzey olasılık ve istatistik dersleri almış olmalarına rağmen %85’i yanılgıya düştü.',
               'zorluk': 2},
              {'soru': 'Kahneman’ın “Temel bir mantık kuralını çiğnediğinizin farkında mısınız?” sorusuna arka sıradan gelen cevap neydi?',
               'secenekler': ['“Soruyu yanlış anladık.”', '“Betimleme yanıltıcıydı.”', '“Bu bir hileydi.”', '“Ne olmuş yani?”'],
               'dogru': 3,
               'aciklama': 'Arka sıradan biri “Ne olmuş yani?” diye bağırdı; bir lisansüstü öğrenci ise “Sadece fikrimi sorduğunuzu '
                           'sandım” dedi.',
               'zorluk': 1},
              {'soru': 'Stephen Jay Gould’un “homunkulusu” kitabın diliyle neyi temsil eder?',
               'secenekler': ['Sistem 2’nin dikkatli denetimini',
                              'Sistem 1’in ısrarlı sezgisini',
                              'Bilinçaltındaki bastırılmış anıları',
                              'İstatistik eğitiminin etkisini'],
               'dogru': 1,
               'aciklama': '“Ama o sadece veznedar olamaz; betimlemeyi oku” diye bağıran homunkulus Gould’un Sistem 1’idir.',
               'zorluk': 1},
              {'soru': 'Kısa (iki seçenekli) sürümde doğru cevabın çoğunluk olduğu tek çalışmada oran neydi?',
               'secenekler': ['%15', '%36', '%64', '%85'],
               'dogru': 2,
               'aciklama': 'Stanford ve Berkeley’deki sosyal bilimler lisansüstü öğrencilerinin %64’ü doğru cevap verdi; sekiz sonuçlu '
                           'sürümde benzer grupta oran %15’ti.',
               'zorluk': 2},
              {'soru': 'Uzun (sekiz seçenekli) sürümde doğru oranın düşük olmasının sebebi neydi?',
               'secenekler': ['Araya giren madde yüzünden sonuçların ayrı ayrı yargılanması',
                              'Katılımcılara daha az süre verilmesi',
                              'Betimlemenin daha uzun ve ayrıntılı yazılması',
                              'Bu gruptaki katılımcıların istatistik bilgisinin çok daha az olması'],
               'dogru': 0,
               'aciklama': 'Araya giren “sigorta satıcısı” maddesi iki kritik sonucu ayırdı; okuyucular karşılaştırmadan bağımsız '
                           'değerlendirdi. Kısa sürüm açık karşılaştırmayla Sistem 2’yi harekete geçirdi.',
               'zorluk': 2},
              {'soru': '“Kuzey Amerika’da büyük sel” ve “Kaliforniya depreminin yol açtığı sel” senaryolarında ne oldu?',
               'secenekler': ['Kuzey Amerika seli doğru biçimde daha olası bulundu',
                              'İki senaryo neredeyse tamamen eşit olasılıkta değerlendirildi',
                              'Daha ayrıntılı Kaliforniya senaryosu daha olası bulundu',
                              'Katılımcılar iki senaryoyu da imkânsız buldu'],
               'dogru': 2,
               'aciklama': 'Daha zengin, ayrıntılı senaryo mantığa aykırı biçimde daha yüksek olasılık aldı; ayrıntı ikna eder ama '
                           'olasılığı düşürür.',
               'zorluk': 2},
              {'soru': '“Mark’ın saçı var / Mark’ın sarı saçı var” sorusu neden yanılgı doğurmaz?',
               'secenekler': ['Çünkü mantıksal yapısı Linda probleminin yapısından tamamen farklıdır',
                              'Çünkü katılımcılar sarı saçı nadir bulur',
                              'Çünkü ayrıntılı seçenek daha akla yatkın bir hikâye değildir',
                              'Çünkü soru yalnızca uzmanlara sorulmuştur'],
               'dogru': 2,
               'aciklama': 'Mantıksal yapı aynıdır; ama ayrıntılı seçenek sadece daha ayrıntılıdır, daha tutarlı ya da daha iyi bir hikâye '
                           'değildir. Rakip sezgi yoksa mantık kazanır.',
               'zorluk': 3},
              {'soru': 'Hsee’nin deneyinde tekil değerlendirmede takımlar kaça fiyatlandı?',
               'secenekler': ['A 32$, B 30$', 'İkisi de 30$ civarı', 'A 40$, B 24$', 'B 33$, A 23$'],
               'dogru': 3,
               'aciklama': 'Tekil değerlendirmede B (24 sağlam parça) 33$, A (40 parça, bazıları kırık) 23$ fiyatlandı; birlikte '
                           'değerlendirmede A 32$, B 30$’dı.',
               'zorluk': 2},
              {'soru': 'Tabak takımı A’da kaç fincan tabağı kırıktı?',
               'secenekler': ['2 tanesi', '5 tanesi', '7 tanesi', '8’inin hepsi'],
               'dogru': 2,
               'aciklama': 'A takımında 8 fincanın 2’si, 8 fincan tabağının 7’si kırıktı.',
               'zorluk': 3},
              {'soru': 'Hsee’nin “az olan çoktur” örüntüsünün sebebi nedir?',
               'secenekler': ['Sistem 1’in takımları ortalama ve prototiple temsil etmesi',
                              'Katılımcıların parça sayısını yanlış saymaları',
                              'Kırık parçaların tamir masrafının hesaplanması',
                              'Katılımcıların mağazanın tasfiye satışına güvensizlik duyması'],
               'dogru': 0,
               'aciklama': 'Takımlar normlar ve prototiplerle temsil edilir; kırık parçalar ortalama değeri düşürür. Ortalama hâkim olunca '
                           'küçük set daha değerli görünür.',
               'zorluk': 2},
              {'soru': 'John List’in beyzbol kartı açık artırmasında büyük setler tekil değerlendirmede nasıl değerlendirildi?',
               'secenekler': ['Küçük setlerden daha değerli',
                              'Küçük setlerden daha değersiz',
                              'Küçük setlerle tam olarak eşit',
                              'Hiç teklif almadı'],
               'dogru': 1,
               'aciklama': 'Tabak deneyindeki gibi: birlikte değerlendirmede büyük setler daha değerli, tekil değerlendirmede daha '
                           'değersiz bulundu.',
               'zorluk': 2},
              {'soru': 'Kitaba göre olasılık ve ekonomik değer hangi ortak özelliğe sahiptir?',
               'secenekler': ['İkisi de ortalama benzeri değişkendir',
                              'İkisi de yalnızca sezgiyle ölçülür',
                              'İkisi de toplam benzeri değişkendir',
                              'İkisi de çapalamadan etkilenmez'],
               'dogru': 2,
               'aciklama': 'P(veznedar) = P(feminist veznedar) + P(feminist olmayan veznedar). Sistem 1 ise toplamak yerine ortalama alır.',
               'zorluk': 2},
              {'soru': 'Birlikte değerlendirme hangi deneyde hatayı ortadan kaldırdı?',
               'secenekler': ['Linda (veznedar) deneyinde',
                              'Yeşil-kırmızı zar deneyinde',
                              'Borg (Wimbledon) deneyinde',
                              'Hsee’nin tabak deneyinde'],
               'dogru': 3,
               'aciklama': 'Değişkenin toplam benzeri doğası parada daha belirgindir; bu yüzden birlikte değerlendirme tabakta hatayı '
                           'giderir, Linda’da gidermez.',
               'zorluk': 2},
              {'soru': 'Borg çalışmasında katılımcıların yüzde kaçı “ilk seti kaybeder” olayına “ilk seti kaybedip maçı kazanır” olayından '
                       'düşük olasılık verdi?',
               'secenekler': ['%25', '%64', '%72', '%89'],
               'dogru': 2,
               'aciklama': '%72 mantığa aykırı biçimde daha kapsayıcı olan B’ye C’den düşük olasılık verdi.',
               'zorluk': 2},
              {'soru': 'Zar deneyinde zarın özellikleri neydi?',
               'secenekler': ['4 yeşil, 2 kırmızı yüz; 20 atış',
                              '3 yeşil, 3 kırmızı yüz; 10 atış',
                              '2 yeşil, 4 kırmızı yüz; 20 atış',
                              '5 yeşil, 1 kırmızı yüz; 100 atış'],
               'dogru': 0,
               'aciklama': 'Dört yüzü yeşil, iki yüzü kırmızı normal bir zar 20 kez atılacaktı; doğru diziyi seçene 25$ (varsayımsal) ödül '
                           'vardı.',
               'zorluk': 2},
              {'soru': 'Zar deneyinde katılımcıların neredeyse üçte ikisi hangi diziye oynamayı tercih etti?',
               'secenekler': ['KYKKK', 'YKYKKK', 'YKKKKK', 'Hiçbirine'],
               'dogru': 1,
               'aciklama': 'YKYKKK zara daha iyi uyduğu için (iki Y) tercih edildi; oysa KYKKK’nın başına Y eklenerek kurulduğu için daha '
                           'az olasıdır.',
               'zorluk': 3},
              {'soru': 'Sağlık araştırması probleminde “yüzde kaç?” ve “100 katılımcının kaçı?” sürümlerinde hata oranları neydi?',
               'secenekler': ['%85 ve %64', '%25 ve %65', 'İkisinde de %50', '%65 ve %25'],
               'dogru': 3,
               'aciklama': 'Yüzde soran sürümde hata %65, sıklık soran sürümde %25’ti.',
               'zorluk': 2},
              {'soru': 'Ralph Hertwig, eleştirmenlerin neden sadece birleşim yanılgısına odaklandığını nasıl açıkladı?',
               'secenekler': ['“Daha ilginçti.”', '“Kanıtı en zayıf olan oydu.”', '“Diğer bulguları bilmiyorduk.”', '“Sizin önerinizdi.”'],
               'dogru': 0,
               'aciklama': 'Hertwig gülümseyip “Daha ilginçti” dedi ve Linda probleminin o kadar ilgi çektiğini, şikâyete hakları '
                           'olmadığını ekledi.',
               'zorluk': 1},
              {'soru': 'Yazara göre Linda tartışmasının net etkisi ne oldu?',
               'secenekler': ['Akademideki güvenilirlikleri büyük ölçüde ve kalıcı olarak arttı',
                              'Halkta görünürlük arttı, akademide güven biraz azaldı',
                              'Heuristik yaklaşım alanda tamamen terk edilip unutuldu',
                              'Gruplar arası deneyler kesin olarak çürütüldü'],
               'dogru': 1,
               'aciklama': 'Çalışmalarının halk arasında görünürlüğü arttı; alandaki akademisyenler gözünde ise güvenilirliklerinde küçük '
                           'bir çentik oluştu.',
               'zorluk': 2}],
  'kartlar': [{'on': 'Linda’nın betimlemesi',
               'arka': '31 yaşında, bekâr, açık sözlü, çok zeki; felsefe okumuş; ayrımcılık ve sosyal adaletle ilgilenmiş, nükleer karşıtı '
                       'gösterilere katılmış.'},
              {'on': 'Venn mantığı',
               'arka': 'Feminist veznedarlar ⊂ veznedarlar. P(feminist veznedar) ≤ P(veznedar). Ayrıntı olasılığı ancak düşürür.'},
              {'on': 'Birleşim yanılgısı (conjunction fallacy)',
               'arka': 'Doğrudan karşılaştırmada iki olayın birleşimini tek bir olaydan daha olası bulmak.'},
              {'on': 'Gri metal masa',
               'arka': 'Çıkışta doldurulan ~10 anketin hepsi “feminist veznedar”ı daha olası buldu: “Temsililik mantığı yendi!”'},
              {'on': '%89 ve %85',
               'arka': 'Lisans öğrencilerinin %89’u, Stanford karar bilimi doktora öğrencilerinin %85’i mantığı ihlal etti.'},
              {'on': 'Yalın iki seçenekli sürüm', 'arka': 'Birkaç büyük üniversitede lisans öğrencilerinin ~%85-90’ı yine yanlış seçti.'},
              {'on': '“Ne olmuş yani?”',
               'arka': 'Kahneman’ın sitemine arka sıradan gelen cevap; bir başkası: “Sadece fikrimi sorduğunuzu sandım.”'},
              {'on': 'Gould’un homunkulusu',
               'arka': '“Ama o sadece veznedar olamaz; betimlemeyi oku!” Bilinse de çekiciliğini koruyan Sistem 1 sesi.'},
              {'on': '%64 vs %15',
               'arka': 'Kısa sürümde Stanford/Berkeley sosyal bilim lisansüstü öğrencilerinin %64’ü doğru; sekiz maddeli sürümde %15.'},
              {'on': 'Neden kısa sürüm daha iyi?',
               'arka': 'Açık karşılaştırma Sistem 2’yi harekete geçirir; uzun sürümde araya giren madde (sigorta satıcısı) karşılaştırmayı '
                       'engeller.'},
              {'on': 'Tutarlılık ≠ olasılık',
               'arka': 'En tutarlı hikâyeler akla yatkındır ama en olası değildir; dikkatsizler kavramları karıştırır.'},
              {'on': 'Sel senaryoları',
               'arka': 'Kaliforniya depremi kaynaklı sel, Kuzey Amerika’da selden daha olası bulundu; ayrıntı ikna eder ama olasılığı '
                       'düşürür.'},
              {'on': 'Mark ve Jane',
               'arka': '“Saçı var / sarı saçı var”, “öğretmen / yürüyen öğretmen”: aynı yapı ama yanılgı yok; rakip sezgi yoksa mantık '
                       'kazanır.'},
              {'on': 'Hsee’nin tabakları',
               'arka': 'Birlikte: A 32$, B 30$. Tekil: B 33$, A 23$. A’dan 16 parça (7’si sağlam) çıkarmak değeri artırır.'},
              {'on': 'Birlikte vs tekil değerlendirme',
               'arka': 'Joint (denek içi): seçenekler yan yana. Single (gruplar arası): her kişi tek seçenek görür.'},
              {'on': 'John List',
               'arka': '10 değerli kart vs +3 mütevazı kart: birlikte değerlendirmede büyük set daha değerli, tekilde daha değersiz.'},
              {'on': 'Toplam benzeri değişken',
               'arka': 'Değer ve olasılık toplanır; Sistem 1 ise ortalama alır. P(veznedar) = P(feminist v.) + P(feminist olmayan v.).'},
              {'on': 'Borg örneği', 'arka': '%72, “ilk seti kaybeder”e “ilk seti kaybedip kazanır”dan düşük olasılık verdi.'},
              {'on': 'Yeşil-kırmızı zar',
               'arka': '4 yeşil, 2 kırmızı yüz; 20 atış. KYKKK, YKYKKK, YKKKKK. ~2/3 YKYKKK’yı seçti; gerekçe görülünce çoğunluk KYKKK’yı '
                       'haklı buldu.'},
              {'on': 'Sıklık temsili (frequency representation)',
               'arka': '“100 kişiden kaçı?” diye sormak bireyleri düşündürür, kapsama ilişkisini görünür kılar. Hata %65 → %25.'},
              {'on': 'Oda köşesi imgesi',
               'arka': 'A-L harfleriyle başlayanlar ön sol köşeye; C ile başlayanlar onların alt kümesi. Kapsama somutlaşır.'},
              {'on': 'Tembel Sistem 2',
               'arka': 'Tatil cevaba bağlı olsaydı çoğu yanılgıdan kaçınırdı; ama “sadece fikirleri soruluyormuş” gibi cevapladılar.'},
              {'on': 'Tartışmanın normları',
               'arka': 'Avukatlar davayı yıkmak için en güçlü argümana, tanığı çürütmek için en zayıf kısma saldırır; sosyal bilimde de '
                       'siyasi tarz yaygın.'},
              {'on': 'Hertwig', 'arka': 'Israrlı Linda eleştirmeni: “Daha ilginçti.”'},
              {'on': 'Konuşurken: karmaşık senaryo',
               'arka': '“Çok karmaşık bir senaryo kurup ona yüksek olasılıklı dediler. Değil; sadece akla yatkın bir hikâye.”'},
              {'on': 'Konuşurken: ucuz hediye',
               'arka': '“Pahalı ürüne ucuz bir hediye eklediler ve teklifi daha az çekici yaptılar. Burada az olan çoktur.”'},
              {'on': 'Konuşurken: doğrudan karşılaştırma',
               'arka': '“Çoğu durumda doğrudan karşılaştırma insanları daha dikkatli ve mantıklı yapar. Ama her zaman değil.”'}],
  'gorsel_sorular': [{'gorsel': 'r012',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Kitaptaki deneyde bu iki sürümden hangisi birleşim yanılgısını çok daha az üretti?',
                      'secenekler': ['Soldaki sürüm', 'Sağdaki sürüm', 'İkisi eşit oranda', 'İkisinde de hiç hata olmadı'],
                      'dogru': 1,
                      'aciklama': 'Sağdaki “100 katılımcının kaçı?” sürümünde hata %25, soldaki “yüzde kaçı?” sürümünde %65’ti. Sıklık '
                                  'temsili kapsama ilişkisini görünür kılar.'},
                     {'gorsel': 'r012',
                      'kirp': [0, 0, 0.5, 1],
                      'soru': 'Bu sürümü gören grupta birleşim hatası oranı kitapta kaç olarak verilir?',
                      'secenekler': ['%25', '%45', '%65', '%89'],
                      'dogru': 2,
                      'aciklama': 'Yüzde soran soldaki sürümde hata oranı %65’ti; aynı soruyu “100 katılımcıdan kaçı?” diye soran sürümde '
                                  '%25.'},
                     {'gorsel': 'r012',
                      'kirp': [0.5, 0, 1, 1],
                      'soru': 'Kahneman’a göre bu soru biçimi hatayı neden azaltır?',
                      'secenekler': ['Soruyu matematik bilenlere özel yaptığı için',
                                     'Kalp krizi konusunu daha az duygusal ve korkutucu yaptığı için',
                                     'Katılımcılara daha uzun düşünme süresi verdiği için',
                                     'Bireyleri ve alt grupları zihinde canlandırdığı için'],
                      'dogru': 3,
                      'aciklama': '“Kaç kişi?” sorusu bireyleri düşündürür ve mekânsal bir temsil canlandırır; 55 yaş üstü kalp krizi '
                                  'geçirenlerin, kalp krizi geçirenlerin alt kümesi olduğu açıkça görülür.'}]},
 {'id': 'dk27',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Sebepler İstatistiği Yener',
  'alt': 'Taksi problemi, istatistiksel ve nedensel taban oranları, stereotipler ve psikoloji öğretmenin zorluğu',
  'ozet': 'Matematiksel olarak aynı bilgi, nedensel bir hikâyeye oturduğunda kullanılır, salt istatistik olarak sunulduğunda ihmal edilir. '
          'Kahneman taksi problemi ve Ajzen’in sınav deneyiyle iki tür taban oranını ayırıyor; stereotiplerin bilişsel rolünü ve toplumsal '
          'normla çatışmasını tartışıyor. Nisbett ve Borgida’nın deneyi ise insanların genelden özele çıkarım yapmayıp özelden genele '
          'hemen atladığını gösteriyor.',
  'dersler': [{'baslik': 'Taksi problemi: taban oranı ve kusurlu tanık',
               'metin': 'Gece bir taksi çarpıp kaçmıştır. Şehirde Yeşil ve Mavi olmak üzere iki taksi şirketi çalışır. Veriler: şehirdeki '
                        'taksilerin %85’i Yeşil, %15’i Mavi. Bir tanık taksiyi Mavi olarak tanımladı. Mahkeme tanığın güvenilirliğini o '
                        'gecenin koşullarında test etti ve tanığın iki rengi %80 oranında doğru, %20 oranında yanlış tanıdığı sonucuna '
                        'vardı. Kazaya karışan taksinin Yeşil değil Mavi olma olasılığı nedir? Bu standart bir Bayesçi çıkarım '
                        'problemidir: bir taban oranı ve kusurlu güvenilirlikte bir tanık ifadesi. Tanık olmasaydı suçlu taksinin Mavi '
                        'olma olasılığı, o sonucun taban oranı olan %15 olurdu. İki şirket eşit büyüklükte olsaydı taban oranı bilgi '
                        'vermezdi ve yalnızca tanığın güvenilirliğine bakardınız. Kitaba göre bu iki versiyon matematiksel olarak ayırt '
                        'edilemez ve Bayesçi tahmin %41’dir; yani tanığın %80’lik güvenilirliğine rağmen taksinin Yeşil olma ihtimali hâlâ '
                        'daha yüksektir. İlk versiyonu okuyan insanlar taban oranını nasıl kullanacaklarını bilmez ve çoğu zaman onu yok '
                        'sayar.',
               'noktalar': ['Taksilerin %85’i Yeşil, %15’i Mavi',
                            'Tanık “Mavi” dedi; güvenilirliği %80',
                            'Tanık olmasa olasılık = taban oranı = %15',
                            'Bayesçi cevap: %41 Mavi',
                            'İstatistiksel taban oranı çoğu zaman yok sayılır'],
               'gorseller': []},
              {'baslik': 'Nedensel versiyon: “Yeşil şoförler deli gibi sürüyor”',
               'metin': 'Aynı hikâyenin sadece taban oranının sunuluşu değiştirilmiş bir versiyonu: İki şirket aynı sayıda taksi '
                        'işletiyor, ama kazaların %85’ine Yeşil taksiler karışıyor. Tanık bilgisi aynı. İki versiyon matematiksel olarak '
                        'ayırt edilemez ama psikolojik olarak çok farklıdır. İkinci versiyonu görenler taban oranına ciddi ağırlık verir '
                        've ortalama yargıları Bayesçi çözümden pek uzak değildir. Neden? İlk versiyonda Mavi taksilerin taban oranı, '
                        'şehirdeki taksiler hakkında istatistiksel bir gerçektir; nedensel hikâye arayan zihin çiğneyecek bir şey bulamaz: '
                        'şehirdeki Yeşil ve Mavi taksi sayısı bu şoförün çarpıp kaçmasına nasıl sebep olabilir ki? İkinci versiyonda ise '
                        'Yeşil taksi şoförleri Mavilerden 5 kattan fazla kazaya sebep olmaktadır. Sonuç anında çıkar: Yeşil şoförler bir '
                        'grup pervasız deli olmalı! Böylece Yeşil pervasızlığına dair bir stereotip oluşturursunuz ve onu şirketin '
                        'bilinmeyen şoförlerine uygularsınız. Pervasızlık tek tek şoförler hakkında nedensel olarak ilgili bir gerçek '
                        'olduğu için stereotip kolayca nedensel bir hikâyeye oturur. Artık uzlaştırılması gereken iki nedensel hikâye '
                        'vardır: çarpıp kaçma, pervasız bir Yeşil şoförü çağrıştırır; tanık ifadesi ise taksinin Mavi olduğunu güçlü '
                        'biçimde düşündürür. İki hikâyenin renk hakkındaki çıkarımları çelişir ve yaklaşık birbirini götürür; iki rengin '
                        'şansı aşağı yukarı eşittir. Bayesçi tahmin %41’dir; bu, Yeşil taksilerin taban oranının tanığın güvenilirliğinden '
                        'biraz daha uç olmasını yansıtır.',
               'noktalar': ['Eşit sayıda taksi ama kazaların %85’i Yeşil',
                            'Matematiksel olarak aynı, psikolojik olarak farklı',
                            'Yeşil şoförler 5 kattan fazla kazaya sebep oluyor → “pervasız” stereotipi',
                            'İki nedensel hikâye birbirini yaklaşık götürür',
                            'Bu versiyonda yargılar Bayesçi çözüme (%41) yakın'],
               'gorseller': []},
              {'baslik': 'İki tür taban oranı: istatistiksel ve nedensel',
               'metin': 'Taksi örneği iki tür taban oranını gösterir. İstatistiksel taban oranları, bir vakanın ait olduğu topluluk '
                        'hakkındaki gerçeklerdir ama tekil vakayla doğrudan ilgili görünmezler. Nedensel taban oranları ise tekil vakanın '
                        'nasıl ortaya çıktığına dair görüşünüzü değiştirir. İki tür bilgi farklı işlenir. İstatistiksel taban oranlarına, '
                        'eldeki vakaya dair özel bilgi varken genellikle olması gerekenden az ağırlık verilir, bazen tamamen ihmal '
                        'edilirler. Nedensel taban oranları ise tekil vaka hakkında bilgi gibi ele alınır ve vakaya özgü diğer bilgilerle '
                        'kolayca birleştirilir.',
               'noktalar': ['İstatistiksel taban oranı: topluluk hakkında gerçek',
                            'Nedensel taban oranı: vakanın nasıl oluştuğuna dair görüşü değiştirir',
                            'İstatistiksel olan az ağırlıklandırılır veya ihmal edilir',
                            'Nedensel olan vakaya özgü bilgiyle kolayca birleşir'],
               'gorseller': []},
              {'baslik': 'Stereotipler: kategorilerin normları',
               'metin': 'Taksi probleminin nedensel versiyonu bir stereotip biçimindeydi: Yeşil şoförler tehlikelidir. Stereotipler, bir '
                        'grup hakkında olup (en azından geçici olarak) her üyesi hakkında gerçek gibi kabul edilen ifadelerdir. İki örnek: '
                        '“Bu şehir içi okulun mezunlarının çoğu üniversiteye gider.” “Fransa’da bisiklete ilgi yaygındır.” Bu ifadeler '
                        'grubun tek tek üyelerinde bir eğilim kuruyormuş gibi yorumlanır ve nedensel bir hikâyeye oturur: o okulda hayatın '
                        'bazı faydalı özellikleri yüzünden birçok mezun üniversiteye istekli ve yeteneklidir; Fransız kültüründe birçok '
                        'Fransız’ın bisiklete ilgi duymasına yol açan güçler vardır. Belirli bir mezunun üniversiteye gitme ihtimalini '
                        'düşünürken ya da yeni tanıştığınız bir Fransız’la Tour de France’tan söz etmeyi düşünürken bu gerçekler aklınıza '
                        'gelir. Kültürümüzde stereotipleme kötü bir kelimedir ama yazar onu tarafsız anlamda kullanıyor. Sistem 1’in temel '
                        'özelliklerinden biri kategorileri normlar ve prototipik örneklerle temsil etmesidir: atları, buzdolaplarını, New '
                        'York polislerini böyle düşünürüz; hafızamızda her kategorinin bir ya da birkaç “normal” üyesinin temsili vardır. '
                        'Kategoriler sosyal olduğunda bu temsillere stereotip denir. Bazı stereotipler zararlı biçimde yanlıştır ve '
                        'düşmanca stereotipleme korkunç sonuçlar doğurabilir; ama psikolojik gerçekten kaçılamaz: doğru ya da yanlış '
                        'stereotipler kategorileri düşünme biçimimizdir.',
               'noktalar': ['Stereotip: grup hakkında, her üyeye uygulanan ifade',
                            'Örnekler: şehir içi okul mezunları, Fransa’da bisiklet ilgisi',
                            'Yazar “stereotip”i tarafsız anlamda kullanıyor',
                            'Sistem 1 kategorileri normlar ve prototiplerle temsil eder',
                            'Bazı stereotipler zararlı biçimde yanlıştır'],
               'gorseller': []},
              {'baslik': 'İroni: stereotip doğruluğu artırabilir ama toplumsal norm ona karşıdır',
               'metin': 'Yazar ironiye dikkat çekiyor. Taksi probleminde taban oranı bilgisini ihmal etmek bilişsel bir kusurdur, Bayesçi '
                        'akıl yürütmenin başarısızlığıdır; nedensel taban oranlarına dayanmak ise istenen şeydir. Yeşil şoförleri '
                        'stereotiplemek yargının doğruluğunu artırır. Ama işe alım ya da profilleme gibi başka bağlamlarda stereotiplemeye '
                        'karşı güçlü, yasalara da yerleşmiş bir toplumsal norm vardır ve yazara göre olması gereken de budur. Hassas '
                        'sosyal bağlamlarda grubun istatistiğinden birey hakkında muhtemelen hatalı sonuçlar çıkarmak istemeyiz; taban '
                        'oranlarının birey hakkında varsayılan gerçekler olarak değil, grup hakkında istatistiksel gerçekler olarak ele '
                        'alınmasını ahlaken istenir buluruz. Yani nedensel taban oranlarını reddederiz. Stereotiplemeye ve profillemeye '
                        'karşı toplumsal norm daha uygar ve eşit bir toplum yaratmakta çok faydalı olmuştur. Ama geçerli stereotipleri '
                        'ihmal etmenin kaçınılmaz olarak optimal olmayan yargılara yol açtığını hatırlamakta fayda var. Stereotiplemeye '
                        'direnmek takdire değer bir ahlaki tutumdur, fakat direnmenin bedelsiz olduğu fikri yanlıştır. Bu bedeller daha '
                        'iyi bir toplum için ödenmeye değer; ama bedellerin varlığını inkâr etmek, ruhu tatmin etse ve politik olarak '
                        'doğru olsa da bilimsel olarak savunulamaz. Politik olarak yüklü tartışmalarda duygu sezgisine dayanmak yaygındır: '
                        'savunduğumuz pozisyonların hiç bedeli, karşı çıktıklarımızın hiç faydası yoktur. Yazara göre bundan daha iyisini '
                        'yapabilmeliyiz.',
               'noktalar': ['Taksi probleminde nedensel taban oranı doğruluğu artırır',
                            'İşe alım ve profillemede stereotiplemeye karşı norm var; olması gereken bu',
                            'Taban oranları grup hakkında istatistik olarak ele alınmalı',
                            'Direnmek değerli ama bedelsiz değil; bedeli inkâr etmek bilimsel değil',
                            'Politik tartışmada duygu sezgisi: bizim görüşün bedeli yok sanılır'],
               'gorseller': []},
              {'baslik': 'Ajzen’in Yale sınavı: nedensel ve nedensel olmayan taban oranları',
               'metin': 'Nedensel taban oranı kavramını Kahneman ve Amos icat etmedi; psikolog Icek Ajzen’den ödünç aldılar. Ajzen '
                        'katılımcılara Yale’de sınava girmiş bazı öğrencileri anlatan kısa vinyetler gösterdi ve her öğrencinin sınavı '
                        'geçme olasılığını sordu. Nedensel taban oranı manipülasyonu basitti: bir gruba öğrencilerin %75’inin geçtiği bir '
                        'sınıftan, diğer gruba sadece %25’inin geçtiği bir sınıftan geldikleri söylendi. Bu güçlü bir manipülasyondur, '
                        'çünkü yalnızca %25’in geçtiği bir sınavın son derece zor olduğu çıkarımı anında yapılır ve sınavın zorluğu her '
                        'öğrencinin sonucunu belirleyen nedensel etkenlerden biridir. Beklendiği gibi katılımcılar nedensel taban '
                        'oranlarına çok duyarlıydı. Ajzen nedensel olmayan bir taban oranını da ustaca önerdi: öğrencilerin, sınavı geçen '
                        'ya da kalanlar seçilerek oluşturulmuş bir örneklemden alındığını söyledi; örneğin “Araştırmacı esas olarak '
                        'başarısızlığın nedenleriyle ilgileniyordu ve %75’inin sınavda kaldığı bir örneklem oluşturdu.” Bu taban oranı, '
                        'vakaların çekildiği küme hakkında salt istatistiksel bir gerçektir. Açıkça verilen bu oranların yargıya bir '
                        'miktar etkisi oldu ama istatistiksel olarak eşdeğer nedensel taban oranlarından çok daha az. Sistem 1 öğelerin '
                        'nedensel olarak bağlı olduğu hikâyelerle başa çıkabilir, istatistiksel akıl yürütmede ise zayıftır.',
               'noktalar': ['Kavram Icek Ajzen’den',
                            'Nedensel: sınıfın %75’i ya da %25’i geçti → “sınav zordu” çıkarımı',
                            'Katılımcılar nedensel taban oranına çok duyarlı',
                            'Nedensel olmayan: “örneklem %75 kalanlardan oluşturuldu”',
                            'Nedensel olmayan oranın etkisi çok daha az'],
               'gorseller': []},
              {'baslik': 'Yardım deneyi: 15 kişiden yalnızca 4’ü hemen yardım etti',
               'metin': 'Bir sonraki çalışma yazarın tüm zamanların favorilerinden biri ve durumun daha karmaşık olduğunu gösteriyor. '
                        'Sosyal psikolog Richard Nisbett ve öğrencisi Eugene Borgida, Michigan Üniversitesi’nde öğrencilere birkaç yıl '
                        'önce New York Üniversitesi’nde yapılmış ünlü “yardım deneyini” anlattılar. O deneyde katılımcılar ayrı kabinlere '
                        'alındı ve interkomdan kişisel hayatları ve sorunları hakkında sırayla yaklaşık iki dakika konuşmaları istendi; '
                        'bir anda tek mikrofon açıktı. Her grupta altı katılımcı vardı ve biri gizli işbirlikçiydi. İşbirlikçi ilk '
                        'konuştu: New York’a uyum sorunlarını anlattı ve utanarak, özellikle stresliyken nöbet geçirmeye yatkın olduğunu '
                        'itiraf etti. Sonra herkes konuştu. Mikrofon tekrar ona geçince ajite ve tutarsız hâle geldi, nöbetin geldiğini '
                        'söyleyip yardım istedi; boğulma sesleriyle “öleceğim” diyerek sustu. Bu noktada sıradaki katılımcının mikrofonu '
                        'otomatik açıldı ve muhtemelen ölmekte olan kişiden bir daha ses gelmedi. Katılımcıların bildiği kadarıyla biri '
                        'nöbet geçiriyor ve yardım istiyordu, ama yardım edebilecek başkaları da vardı. Sonuçlar: on beş katılımcının '
                        'sadece dördü çağrıya hemen karşılık verdi. Altısı kabininden hiç çıkmadı, beşi ise “nöbet geçiren” kişi '
                        'boğulduktan çok sonra çıktı. Deney, başkalarının da aynı yardım çağrısını duyduğunu bilen bireylerin kendilerini '
                        'sorumluluktan kurtulmuş hissettiğini gösterir (sorumluluğun dağılması).',
               'noktalar': ['Nisbett ve Borgida, Michigan; NYU’daki yardım deneyini anlattılar',
                            '6 kişilik grup, biri işbirlikçi; interkomda nöbet senaryosu',
                            '15 katılımcının 4’ü hemen yardım etti',
                            '6’sı kabinden hiç çıkmadı; 5’i çok sonra çıktı',
                            'Başkaları da duyunca sorumluluk hissi azalır'],
               'gorseller': []},
              {'baslik': '“Ve bu sen de demek”: dersin hedefi',
               'metin': 'Sonuçlar sizi şaşırttı mı? Büyük ihtimalle. Çoğumuz kendimizi böyle bir durumda yardıma koşacak dürüst insanlar '
                        'olarak görür ve diğer dürüst insanlardan da aynısını bekleriz. Deneyin amacı bu beklentinin yanlış olduğunu '
                        'göstermekti: normal, dürüst insanlar bile nöbetle uğraşmanın tatsızlığını başkalarının üstleneceğini '
                        'beklediklerinde yardıma koşmaz; yazarın deyişiyle “bu sen de demek.” Bir psikoloji hocasının öğrencilerinin şu '
                        'cümleyi benimsemesini umduğunu söylüyor: “Yardım deneyinin yöntemini okuduğumda yabancıya hemen yardım edeceğimi '
                        'düşündüm; nöbet geçiren biriyle yalnız kalsam muhtemelen ederdim de. Muhtemelen yanılıyordum. Başkalarının da '
                        'yardım edebileceği bir durumda öne çıkmayabilirim. Başkalarının varlığı kişisel sorumluluk hissimi sandığımdan '
                        'fazla azaltır.” Hoca, düşük taban oranının Yale sınavındaki gibi nedensel görülmesini ister: şaşırtıcı derecede '
                        'yüksek başarısızlık oranı çok zor bir sınava işaret ettiği gibi, burada da sorumluluğun dağılması gibi güçlü bir '
                        'durumsal özelliğin normal ve dürüst insanları şaşırtıcı derecede yardımsız davranmaya ittiği sonucu '
                        'çıkarılmalıdır.',
               'noktalar': ['Çoğumuz yardıma koşacağımızı sanırız',
                            'Normal, dürüst insanlar da başkaları varken yardım etmeyebilir',
                            'Hedef: “Ben de öne çıkmayabilirim” diyebilmek',
                            'Düşük taban oranı durumsal bir sebebe (sorumluluğun dağılması) işaret eder'],
               'gorseller': []},
              {'baslik': 'Öğrenciler hiçbir şey öğrenmedi: “sessizce kendilerini muaf tutmak”',
               'metin': 'İnsan doğası hakkında fikir değiştirmek zor iştir, kendin hakkında kötüye doğru fikir değiştirmek daha da zordur. '
                        'Öğrenciler yardım deneyinin ayrıntılarını sınavda yazabilir, “resmî” yorumu bile tekrarlayabilirdi; ama insan '
                        'doğasına dair inançları gerçekten değişmiş miydi? Nisbett ve Borgida bunu bulmak için öğrencilere NYU çalışmasına '
                        'katıldığı iddia edilen iki kişiyle yapılmış kısa görüşme videoları gösterdi. Görüşmeler kısa ve sıradandı; '
                        'görüşülenler hoş, normal, dürüst insanlar gibi görünüyordu; hobilerini, boş zamanlarını ve tamamen alışılmış '
                        'gelecek planlarını anlattılar. Öğrenciler her videodan sonra o kişinin nöbet geçirene ne kadar çabuk yardıma '
                        'gittiğini tahmin etti. Bayesçi mantıkla önce videoyu görmeden ne tahmin edeceğinizi sormalısınız; cevap taban '
                        'oranıdır: 15 katılımcıdan sadece 4’ü ilk çağrıda koştu, yani belirsiz bir katılımcının hemen yardım etmiş olma '
                        'olasılığı %27’dir. Videolar bilinçli olarak bilgisiz tasarlanmıştı; Bayesçi çözüm taban oranında kalmaktır. İlk '
                        'gruba sadece deneyin yöntemi anlatıldı; beklendiği gibi her iki kişinin de hemen yardıma koşacağını tahmin '
                        'ettiler. İkinci grup hem yöntemi hem sonuçları biliyordu. Cevap net: hiçbir şey öğrenmemişlerdi. Tahminleri ilk '
                        'grubunkinden ayırt edilemezdi; taban oranını bildikleri hâlde videodaki kişilerin hızla yardım ettiğine inanmaya '
                        'devam ettiler. Nisbett ve Borgida, hafif sosyal baskının insanları beklenenden çok daha acı verici elektrik '
                        'şoklarını kabul etmeye ittiği başka bir çalışmayı öğretirken de benzer sonuçlar buldu. Kendi deyişleriyle '
                        'öğrenciler, kendilerini (ve arkadaşlarını, tanıdıklarını) şaşırtıcı deneylerin sonuçlarından “sessizce muaf '
                        'tutuyor.”',
               'noktalar': ['Videolar: hoş, normal, bilgi vermeyen iki görüşme',
                            'Taban oranı: 4/15 = %27 hemen yardım',
                            'Sonuçları bilen ve bilmeyen grupların tahminleri aynıydı',
                            'Elektrik şoku çalışmasında da benzer sonuç',
                            'Öğrenciler kendilerini “sessizce muaf tutar”'],
               'gorseller': []},
              {'baslik': 'Özelden genele atlamak: bireysel sürprizin gücü',
               'metin': 'Psikoloji hocaları umutsuzluğa kapılmamalı; Nisbett ve Borgida yardım deneyinin anlamını kavratmanın bir yolunu '
                        'buldular. Yeni bir öğrenci grubuna deneyin yöntemini anlattılar ama grup sonuçlarını söylemediler. İki videoyu '
                        'gösterip sadece bu iki kişinin yabancıya yardım etmediğini söylediler ve genel sonuçları tahmin etmelerini '
                        'istediler. Sonuç çarpıcıydı: öğrencilerin tahminleri son derece isabetliydi. Psikoloji öğretmek için öğrenciyi '
                        'şaşırtmanız gerekir; ama hangi sürpriz? Şaşırtıcı bir istatistik sunulduğunda öğrenciler hiçbir şey öğrenmedi; '
                        'bireysel vakalarla, yardım etmeyen iki hoş insanla şaşırtıldıklarında ise hemen genelleme yapıp yardım etmenin '
                        'sandıklarından zor olduğu sonucuna vardılar. Nisbett ve Borgida bunu akılda kalıcı bir cümleyle özetler: '
                        '“Katılımcıların genelden özeli çıkarmaya isteksizliği, ancak özelden geneli çıkarmaya istekli olmalarıyla '
                        'eşleşiyordu.” Yazara göre bu derin bir sonuçtur. İnsan davranışına dair şaşırtıcı istatistikler öğretilen '
                        'insanlar arkadaşlarına anlatacak kadar etkilenebilir, ama bu dünyayı anlayışlarının değiştiği anlamına gelmez. '
                        'Psikoloji öğrenmenin testi yeni bir bilgi edinmeniz değil, karşılaştığınız durumları anlayışınızın değişip '
                        'değişmediğidir. İstatistiklerle düşünmemiz ile bireysel vakalarla düşünmemiz arasında derin bir uçurum vardır. '
                        'Nedensel yorumu olan istatistik sonuçları nedensel olmayan bilgiden daha güçlü etki yapar; ama ikna edici '
                        'nedensel istatistikler bile uzun süredir taşınan ya da kişisel deneyime dayanan inançları değiştirmez. Şaşırtıcı '
                        'bireysel vakalar ise güçlüdür, çünkü uyumsuzluğun çözülüp nedensel bir hikâyeye yerleştirilmesi gerekir. Kitapta '
                        'okura doğrudan sorular sorulmasının sebebi de budur: kendi davranışınızda sürpriz bulmak, genel olarak insanlar '
                        'hakkında şaşırtıcı gerçekler duymaktan daha öğreticidir.',
               'noktalar': ['Yeni grup: yöntem + “bu ikisi yardım etmedi” → genel sonucu isabetle tahmin ettiler',
                            'İstatistiksel sürpriz öğretmedi, bireysel sürpriz öğretti',
                            '“Genelden özele isteksiz, özelden genele istekli”',
                            'Öğrenmenin testi: durumları anlayışın değişti mi?',
                            'Kendi davranışında sürpriz bulmak en öğretici yol'],
               'gorseller': []},
              {'baslik': '“Sebepler ve istatistik üzerine konuşurken”',
               'metin': 'Bölüm iki örnek cümleyle bitiyor. Birincisi bir sunum ya da eğitim stratejisi: “Sadece istatistiklerden gerçekten '
                        'bir şey öğreneceklerini varsayamayız. Sistem 1’lerini etkilemek için onlara bir iki temsilî bireysel vaka '
                        'gösterelim.” İkincisi nedensel taban oranlarının tehlikeli yüzüne işaret eder: “Bu istatistiksel bilginin göz '
                        'ardı edilmesinden endişelenmeye gerek yok. Tam tersine, hemen bir stereotipi beslemek için kullanılacak.” Yani '
                        'bir grup hakkında nedensel yorumlanabilecek bir istatistik paylaştığınızda, insanlar onu tek tek bireylere '
                        'uygulanacak bir özellik gibi alabilir.',
               'noktalar': ['İstatistik tek başına öğretmez; temsilî bireysel vaka göster',
                            'Nedensel yorumlanabilen istatistik hemen stereotipe dönüşebilir',
                            'Mesaj tasarlarken bu iki etkiyi hesaba kat'],
               'gorseller': []}],
  'puf': ['Bir ekibe ya da müşteriye önemli bir risk anlatırken sadece istatistik verme; bir iki gerçek ve temsilî vaka hikâyesi ekle.',
          'Bir grup hakkında istatistik paylaşırken, bunun bireylere yönelik bir stereotipe dönüşebileceğini düşün ve çerçeveyi buna göre '
          'kur.',
          'Bir olasılık hesabında taban oranı “sadece istatistik” gibi göründüğünde, onu bilinçli olarak hesaba kat; zihnin nedensel '
          'olmayan bilgiyi ihmal etme eğiliminde.',
          'Tanık, analist ya da uzman ifadesi %80 güvenilir olsa bile, taban oranı çok tek yanlıysa sonuç yine de taban oranının tarafında '
          'olabilir; ikisini birlikte tart.',
          'İşe alım ve değerlendirmede grup istatistiklerini bireye uygulamaktan kaçın; bu hem yasal hem ahlaki bir normdur ve yazar da '
          'bunu destekliyor.',
          'Bir pozisyonu savunurken “hiç bedeli yok” diye düşündüğünü fark edersen duygu sezgisinden şüphelen; bedelleri dürüstçe yaz.',
          'Bir başarısızlık oranı çok yüksekse önce durumsal bir sebep (zor sınav, kötü koşul) olup olmadığını sor.',
          'Kalabalık bir ortamda acil bir durum görürsen “başkası yardım eder” düşüncesini yakala; sorumluluğun dağıldığını bilerek öne '
          'çık.',
          'Bir psikoloji ya da davranış finansı bulgusunu öğrendiğinde “ben istisnayım” deme; kendini sessizce muaf tutma eğilimini '
          'sorgula.',
          'Bir şeyi gerçekten öğrenip öğrenmediğini, yeni durumlarda farklı davranıp davranmadığına bakarak ölç.',
          'Kendi davranışlarında seni şaşırtan anları not et; yazara göre kendi sürprizlerin genel istatistiklerden daha öğreticidir.',
          'Birkaç çarpıcı bireysel vakadan hemen genel bir sonuca atladığını fark ettiğinde dur; bu güçlü ama yanıltıcı olabilir.'],
  'senaryolar': [{'durum': 'Bir yatırım bankasında uyum birimi, işlemlerin %2’sinin şüpheli çıktığını biliyor. Yeni bir yazılım şüpheli '
                           'işlemleri %80 doğrulukla işaretliyor. Bir işlem işaretlendi ve ekip “%80 ihtimalle şüpheli” diyor.',
                  'soru': 'Taksi probleminden çıkan derse göre doğru düşünce hangisi?',
                  'secenekler': ['İşaretlenen işlem %80 ihtimalle kesinlikle şüpheli kabul edilmelidir',
                                 'Yazılım işaretlediyse taban oranının önemi kalmamıştır',
                                 'Çok düşük taban oranı hesaba katılmalı; olasılık çok daha düşük',
                                 'Taban oranı yalnızca nedensel yorumlanırsa kullanılmalıdır'],
                  'dogru': 2,
                  'aciklama': 'Taksi problemindeki gibi kusurlu bir tanık (burada yazılım) ile taban oranı birleştirilmelidir. Taban oranı '
                              'çok tek yanlıysa, %80’lik güvenilirliğe rağmen sonuç taban oranının tarafında kalabilir.'},
                 {'durum': 'Bir sigorta şirketi iki farklı sunumu test ediyor: A) “Poliçe sahiplerimizin %15’i genç sürücü.” B) “Kazaların '
                           '%85’i genç sürücülerden kaynaklanıyor.” Müşteriler B sunumunu çok daha güçlü biçimde dikkate alıyor.',
                  'soru': 'Bu fark bölümdeki hangi ayrımla açıklanır?',
                  'secenekler': ['Nedensel taban oranı, istatistiksel olandan daha çok kullanılır',
                                 'A sunumu daha az sayı içerdiği için hiç anlaşılmaz',
                                 'B sunumu güçlü bir çapalama etkisi yarattığı için çok daha akılda kalır',
                                 'Müşteriler genç sürücülere karşı önceden önyargılıdır'],
                  'dogru': 0,
                  'aciklama': 'B sunumu, Yeşil şoförlerin kazaların %85’ine karıştığı versiyon gibi nedensel bir hikâye kurar (“bu grup '
                              'pervasız”). Nedensel taban oranları vakaya özgü bilgiyle kolayca birleşir.'},
                 {'durum': 'Bir şirket, çalışanlarına iş güvenliği eğitimi veriyor. Eğitmen sadece “Kazaların %70’i dikkatsizlikten '
                           'kaynaklanır” istatistiğini gösteriyor; çalışanlar başını sallıyor ama davranışları değişmiyor.',
                  'soru': 'Bölümün “konuşurken” cümlesine göre ne önerilir?',
                  'secenekler': ['İstatistiği daha büyük puntoyla ve renkli biçimde tekrar göstermek',
                                 'Eğitimi tamamen iptal edip herkese yazılı kurallar dağıtmak',
                                 'Daha fazla ve daha ayrıntılı istatistik tablosu eklemek',
                                 'Sistem 1’i etkileyecek bir iki gerçek vaka hikâyesi anlatmak'],
                  'dogru': 3,
                  'aciklama': '“Sadece istatistiklerden gerçekten bir şey öğreneceklerini varsayamayız. Sistem 1’lerini etkilemek için bir '
                              'iki temsilî bireysel vaka gösterelim.”'},
                 {'durum': 'Bir sınıfta öğretmen, sınavı geçenlerin yalnızca %25 olduğunu açıklıyor. Velilerden biri hemen “Demek ki sınav '
                           'çok zordu” diyor.',
                  'soru': 'Bu çıkarım Ajzen’in deneyine göre hangi tür taban oranına örnektir?',
                  'secenekler': ['İstatistiksel taban oranı; bu yüzden velilerce tamamen göz ardı edilir',
                                 'Nedensel taban oranı; sonucun sebebine dair çıkarım doğurur',
                                 'Örnekleme taban oranı; sadece araştırmacıyı ilgilendirir',
                                 'Rastgele taban oranı; sonuç hakkında hiçbir bilgi taşımaz'],
                  'dogru': 1,
                  'aciklama': 'Sınıfın %25’inin geçmesi “sınav zordu” çıkarımına yol açar; sınavın zorluğu her öğrencinin sonucunu '
                              'etkileyen nedensel bir etkendir. Ajzen’in katılımcıları bu tür taban oranlarına çok duyarlıydı.'},
                 {'durum': 'Bir araştırmacı, “iflas eden şirketlerin nedenlerini incelemek için %75’i iflas etmiş şirketlerden oluşan bir '
                           'örneklem kurduk” diyor. Okuyucular bu örneklemden rastgele seçilen bir şirketin iflas etmiş olma olasılığını '
                           'tahmin ediyor.',
                  'soru': 'Ajzen’in bulgusuna göre okuyucular bu taban oranını nasıl kullanır?',
                  'secenekler': ['Nedensel bir taban oranı gibi tam olarak kullanırlar',
                                 'Biraz kullanırlar ama nedensel eşdeğerinden çok daha az',
                                 'Hiçbir okuyucu bu bilgiyi fark etmez bile',
                                 'Bilgiyi tersine çevirip şirketlerin sağlam olduğunu düşünürler'],
                  'dogru': 1,
                  'aciklama': 'Örneklemin nasıl kurulduğuna dair bilgi salt istatistikseldir. Ajzen’in deneyinde bu tür oranların bir '
                              'miktar etkisi oldu ama istatistiksel olarak eşdeğer nedensel taban oranlarından çok daha az.'},
                 {'durum': 'Bir AVM’de biri yere yığılıyor; etrafta onlarca kişi var ve herkes birbirine bakıyor. Sen de “Nasılsa biri '
                           'ambulans çağırmıştır” diye düşünüyorsun.',
                  'soru': 'Bölümdeki yardım deneyine göre en doğru davranış hangisi?',
                  'secenekler': ['Kalabalıkta biri mutlaka ilgilendiği için beklemek',
                                 'Başkalarının ne yapacağını izleyip onları taklit etmek',
                                 'Uzaklaşıp yetkililerin işine karışmamak',
                                 'Sorumluluğun dağıldığını bilip bizzat harekete geçmek'],
                  'dogru': 3,
                  'aciklama': 'Yardım deneyi, başkalarının da duyduğunu bilen insanların sorumluluk hissinin azaldığını gösterir; 15 '
                              'kişiden sadece 4’ü hemen yardım etti. Bunu bilmek, öne çıkmak için bir sebeptir.'},
                 {'durum': 'Davranışsal finans kursu alan bir arkadaşın, yatırımcıların çoğunun kayıptaki hisseleri fazla uzun tuttuğunu '
                           'öğreniyor ve “Evet, insanlar böyle, ama ben öyle yapmam” diyor. Portföyünde aylardır kayıpta tuttuğu üç hisse '
                           'var.',
                  'soru': 'Nisbett ve Borgida’nın bulgusuna göre bu ne gösteriyor?',
                  'secenekler': ['Arkadaşının kuralı gerçekten içselleştirdiğini',
                                 'İstatistiğin yanlış olduğunu',
                                 'Kendini sonuçtan sessizce muaf tuttuğunu',
                                 'Kayıptaki hisselerin mutlaka yükseleceğini'],
                  'dogru': 2,
                  'aciklama': 'Öğrenciler şaşırtıcı istatistikleri öğrenip tekrar edebilir ama kendilerini “sessizce muaf tutar.” '
                              'Öğrenmenin testi bilgiyi söyleyebilmek değil, kendi durumunu farklı görmektir.'},
                 {'durum': 'Bir yönetici, ekibine şunu söylüyor: “Geçen ay iki çalışanımız hiç uyarı almadan ayrıldı ve ikisi de aynı '
                           'sorunu yaşadığını söyledi.” Ekip bundan hemen şirket çapında genel bir sorun olduğu sonucunu çıkarıyor.',
                  'soru': 'Bu tepki Nisbett ve Borgida’nın hangi gözlemine uyar?',
                  'secenekler': ['İnsanlar özelden genele hemen atlamaya isteklidir',
                                 'İnsanlar genelden özele kolayca çıkarım yapar',
                                 'İnsanlar bireysel vakalardan hiç etkilenmez',
                                 'İnsanlar her zaman istatistiği bireysel vakaya tercih eder'],
                  'dogru': 0,
                  'aciklama': '“Katılımcıların genelden özeli çıkarmaya isteksizliği, ancak özelden geneli çıkarmaya istekli olmalarıyla '
                              'eşleşiyordu.” Bireysel vakalar güçlüdür; ama iki vakadan genelleme yapmanın riskini de unutma.'}],
  'sorular': [{'soru': 'Taksi probleminin ilk versiyonunda şehirdeki taksilerin dağılımı neydi?',
               'secenekler': ['Yarı yarıya: %50 Yeşil, %50 Mavi', '%85 Mavi, %15 Yeşil', '%85 Yeşil, %15 Mavi', '%80 Yeşil, %20 Mavi'],
               'dogru': 2,
               'aciklama': 'Taksilerin %85’i Yeşil, %15’i Mavi idi; tanık taksiyi Mavi olarak tanımladı.',
               'zorluk': 1},
              {'soru': 'Tanığın güvenilirliği nasıl belirlenmişti?',
               'secenekler': ['Her iki rengi %80 doğru, %20 yanlış tanıyordu',
                              'Mavi taksileri %85 doğru, Yeşilleri %15 hatayla tanıyordu',
                              'Gece görüşü testlerde %50 doğru çıkmıştı',
                              'Yeşil taksileri her zaman doğru tanıyordu'],
               'dogru': 0,
               'aciklama': 'Mahkeme, o gecenin koşullarında tanığın iki rengi %80 doğru, %20 yanlış tanıdığını tespit etti.',
               'zorluk': 1},
              {'soru': 'Tanık hiç olmasaydı taksinin Mavi olma olasılığı ne olurdu?',
               'secenekler': ['%50', '%80', '%41', '%15'],
               'dogru': 3,
               'aciklama': 'Tanık yoksa olasılık, Mavi taksilerin taban oranı olan %15’tir.',
               'zorluk': 1},
              {'soru': 'Kitaba göre taksi probleminin Bayesçi cevabı (taksinin Mavi olma olasılığı) kaçtır?',
               'secenekler': ['%15', '%41', '%59', '%80'],
               'dogru': 1,
               'aciklama': 'Bayesçi tahmin %41’dir; Yeşil taksilerin taban oranı tanığın güvenilirliğinden biraz daha uç olduğu için.',
               'zorluk': 2},
              {'soru': 'Taksi probleminin nedensel versiyonunda taban oranı nasıl sunuldu?',
               'secenekler': ['Eşit sayıda taksi var ama kazaların %85’i Yeşil',
                              'Şehirdeki taksilerin %85’i Yeşil, %15’i Mavi',
                              'Mavi şoförlerin %85’i ehliyetini yeni almış',
                              'Tanıkların %85’i Yeşil taksileri daha kolay fark ediyor'],
               'dogru': 0,
               'aciklama': 'İki şirket aynı sayıda taksi işletiyor ama kazaların %85’ine Yeşil taksiler karışıyor; bu “pervasız Yeşil '
                           'şoför” stereotipini doğurur.',
               'zorluk': 2},
              {'soru': 'Nedensel versiyonda insanların yargısı nasıl değişti?',
               'secenekler': ['Taban oranını eskisinden de fazla, tamamen yok saydılar',
                              'Taban oranını bırakıp sadece tanığın ifadesine güvendiler',
                              'Taban oranını dikkate alıp Bayesçi cevaba yaklaştılar',
                              'Taksinin Yeşil olma olasılığını kesin olarak %100 verdiler'],
               'dogru': 2,
               'aciklama': 'İkinci versiyonu görenler taban oranına ciddi ağırlık verdi; ortalama yargıları Bayesçi çözümden pek uzak '
                           'değildi.',
               'zorluk': 2},
              {'soru': 'Nedensel versiyonda Yeşil şoförler Mavilere göre kaç kattan fazla kazaya sebep oluyordu?',
               'secenekler': ['2 kat', '3 kat', '5 kat', '10 kat'],
               'dogru': 2,
               'aciklama': 'Kitaba göre Yeşil taksi şoförleri Mavilerden 5 kattan fazla kazaya sebep oluyordu (85’e 15).',
               'zorluk': 2},
              {'soru': 'Kitaba göre istatistiksel taban oranları nasıl işlenir?',
               'secenekler': ['Vakaya özgü bilgiyle kolayca ve eksiksiz birleştirilir',
                              'Yalnızca konunun uzmanları tarafından fark edilir',
                              'Her zaman nedensel bilgiden daha fazla ağırlık alır',
                              'Özel bilgi varken az ağırlık alır, bazen ihmal edilir'],
               'dogru': 3,
               'aciklama': 'İstatistiksel taban oranları vakaya özgü bilgi varken genellikle az ağırlıklandırılır, bazen tamamen ihmal '
                           'edilir.',
               'zorluk': 2},
              {'soru': 'Nedensel taban oranları nasıl ele alınır?',
               'secenekler': ['Vakaya dair bilgi gibi görülüp kolayca birleştirilir',
                              'Vakaya özgü bilgi varken neredeyse tamamen ihmal edilir',
                              'Yalnızca uzmanların matematiksel hesaplarında kullanılır',
                              'İstatistiksel taban oranlarından daha az etkili olur'],
               'dogru': 0,
               'aciklama': 'Nedensel taban oranları tekil vaka hakkında bilgi gibi görülür ve vakaya özgü diğer bilgilerle kolayca '
                           'birleştirilir.',
               'zorluk': 1},
              {'soru': 'Kahneman stereotip kavramını nasıl kullanıyor?',
               'secenekler': ['Her zaman olumsuz ve suçlayıcı bir anlamda',
                              'Yalnızca etnik ve dinî gruplar için kullanılan bir terim',
                              'Tarafsız anlamda: sosyal kategorilerin normları',
                              'Sadece kanıtlanmış yanlış inançları anlatmak için'],
               'dogru': 2,
               'aciklama': 'Yazar terimi tarafsız kullanır: Sistem 1 kategorileri normlar ve prototiplerle temsil eder; sosyal kategoriler '
                           'söz konusu olduğunda bunlara stereotip denir.',
               'zorluk': 2},
              {'soru': 'Kitapta kategorilerin “normal üye” temsiline örnek olarak hangileri verilir?',
               'secenekler': ['Kediler, spor arabalar ve hastane doktorları',
                              'Çam ağaçları, evler ve itfaiyeciler',
                              'Kuşlar, telefonlar ve öğretmenler',
                              'Atlar, buzdolapları ve New York polisleri'],
               'dogru': 3,
               'aciklama': 'Atları, buzdolaplarını ve New York polislerini hafızamızdaki “normal” üyelerle düşünürüz.',
               'zorluk': 2},
              {'soru': 'Yazara göre işe alım ve profillemede stereotiplemeye karşı norm hakkında hangisi doğrudur?',
               'secenekler': ['Gereksizdir, çünkü stereotipler yargının doğruluğunu her zaman artırır',
                              'Olması gereken budur; ama bedelsiz olduğunu söylemek yanlıştır',
                              'Bilimsel olarak tamamen savunulabilir ve hiçbir bedeli yoktur',
                              'Sadece yasalar istediği için uygulanır, ahlaki değeri yoktur'],
               'dogru': 1,
               'aciklama': 'Norm daha uygar ve eşit bir toplum yaratmıştır ve olması gereken budur; ama geçerli stereotipleri ihmal '
                           'etmenin bir bedeli vardır ve bunu inkâr etmek bilimsel olarak savunulamaz.',
               'zorluk': 3},
              {'soru': 'Nedensel taban oranı kavramını Kahneman ve Amos kimden ödünç aldı?',
               'secenekler': ['Icek Ajzen', 'Richard Nisbett', 'Eugene Borgida', 'Paul Slovic'],
               'dogru': 0,
               'aciklama': 'Kavram psikolog Icek Ajzen’e aittir.',
               'zorluk': 1},
              {'soru': 'Ajzen’in deneyinde nedensel taban oranı nasıl verildi?',
               'secenekler': ['Sınıfın %75’inin ya da %25’inin geçtiği söylenerek',
                              'Öğrencilerin zekâ testi puanları tek tek açıklanarak',
                              'Öğretmenlerin önceki yıllardaki not dağılımı gösterilerek',
                              'Örneklemin başarısızlar seçilerek kurulduğu söylenerek'],
               'dogru': 0,
               'aciklama': 'Sınıfın %75’inin ya da %25’inin geçtiği söylendi; %25 “sınav çok zordu” çıkarımını doğurur. Örneklemin '
                           'seçilerek kurulması ise nedensel olmayan versiyondu.',
               'zorluk': 2},
              {'soru': 'NYU’daki yardım deneyinde her grupta kaç kişi vardı?',
               'secenekler': ['Dört, biri işbirlikçi', 'On beş, üçü işbirlikçi', 'Altı, biri işbirlikçi', 'İki, biri işbirlikçi'],
               'dogru': 2,
               'aciklama': 'Her grupta altı katılımcı vardı ve biri gizli işbirlikçiydi (nöbet geçiren kişiyi oynuyordu).',
               'zorluk': 2},
              {'soru': 'Yardım deneyinde 15 katılımcının kaçı çağrıya hemen karşılık verdi?',
               'secenekler': ['2', '11', '6', '4'],
               'dogru': 3,
               'aciklama': 'Sadece 4 kişi hemen karşılık verdi; 6’sı kabinden hiç çıkmadı, 5’i çok sonra çıktı.',
               'zorluk': 1},
              {'soru': 'Yardım deneyinin gösterdiği temel psikolojik etki nedir?',
               'secenekler': ['Başkaları da duyduğunda sorumluluk hissinin azalması',
                              'Bilinmeyen kişilere karşı duyulan doğal ve köklü güvensizlik',
                              'Nöbet geçirenlere karşı tıbbi bilgi eksikliği',
                              'İnterkom teknolojisine duyulan güvensizlik'],
               'dogru': 0,
               'aciklama': 'Bireyler başkalarının da aynı yardım çağrısını duyduğunu bildiklerinde kendilerini sorumluluktan kurtulmuş '
                           'hisseder.',
               'zorluk': 1},
              {'soru': 'Nisbett-Borgida çalışmasında bir katılımcının hemen yardım etmiş olma taban oranı yüzde kaçtı?',
               'secenekler': ['%15', '%27', '%41', '%40'],
               'dogru': 1,
               'aciklama': '15 katılımcıdan 4’ü ilk çağrıda koştu: yaklaşık %27.',
               'zorluk': 2},
              {'soru': 'Deneyin sonuçlarını bilen öğrencilerin videodaki iki kişiye dair tahminleri nasıldı?',
               'secenekler': ['Taban oranına uygun biçimde oldukça düşük',
                              'Tamamen rastgele ve birbiriyle tutarsız',
                              'Sonuçları bilmeyenlerinkinden ayırt edilemez',
                              'İki kişinin de hiç yardım etmediği yönünde birleşti'],
               'dogru': 2,
               'aciklama': 'Hiçbir şey öğrenmemişlerdi: tahminleri sonuçları bilmeyen grubunkiyle aynıydı; videodaki kişilerin hızla '
                           'yardım ettiğine inandılar.',
               'zorluk': 2},
              {'soru': 'Nisbett ve Borgida öğrencilere yardım deneyinin anlamını nasıl kavratabildi?',
               'secenekler': ['Sonuçları çok daha ayrıntılı istatistik tablolarıyla anlatarak',
                              'Deneyin tüm ayrıntılarını tekrar tekrar ezberleterek',
                              'Öğrencileri benzer bir deneye bizzat katılmaya zorlayarak',
                              'İki kişinin yardım etmediğini söyleyip geneli tahmin ettirerek'],
               'dogru': 3,
               'aciklama': 'Yöntemi anlatıp grup sonuçlarını söylemediler; iki videodaki kişinin yardım etmediğini söylediler. '
                           'Öğrencilerin genel sonuç tahminleri son derece isabetliydi.',
               'zorluk': 2},
              {'soru': 'Nisbett ve Borgida’nın akılda kalıcı özet cümlesi hangisidir?',
               'secenekler': ['“Genelden özele isteksizlik, ancak özelden genele isteklilikle eşleşir.”',
                              '“İnsanlar istatistiği bireysel vakalara her zaman ve her koşulda tercih eder.”',
                              '“Sürpriz ne kadar büyükse öğrenme o kadar az ve yüzeysel olur.”',
                              '“Psikoloji öğretmek ne yapılırsa yapılsın tamamen imkânsızdır.”'],
               'dogru': 0,
               'aciklama': '“Katılımcıların genelden özeli çıkarmaya isteksizliği, ancak özelden geneli çıkarmaya istekli olmalarıyla '
                           'eşleşiyordu.”',
               'zorluk': 1},
              {'soru': 'Yazara göre psikoloji öğrenmenin gerçek testi nedir?',
               'secenekler': ['Deneylerin bütün ayrıntılarını sınavda eksiksiz yazabilmek',
                              'Şaşırtıcı bulguları arkadaşlara anlatabilmek',
                              'Karşılaşılan durumları anlayışın değişip değişmediği',
                              'İstatistik formüllerini ezberleyebilmek'],
               'dogru': 2,
               'aciklama': 'Test yeni bir bilgi öğrenmek değil, karşılaştığınız durumları anlayışınızın değişip değişmediğidir.',
               'zorluk': 1},
              {'soru': 'Hangisi uzun süredir taşınan ya da kişisel deneyime dayanan inançları değiştirmekte yazara göre YETERSİZ kalır?',
               'secenekler': ['Şaşırtıcı ve beklenmedik bireysel vakalar',
                              'Uyumsuzluğu çözen nedensel hikâyeler',
                              'Kendi davranışında bulunan sürprizler',
                              'İkna edici nedensel istatistikler bile'],
               'dogru': 3,
               'aciklama': 'Nedensel istatistikler nedensel olmayanlardan güçlüdür; ama ikna edici olanlar bile uzun süreli ya da kişisel '
                           'deneyime dayalı inançları değiştirmez.',
               'zorluk': 3}],
  'kartlar': [{'on': 'Taksi problemi verileri', 'arka': '%85 Yeşil, %15 Mavi; tanık “Mavi” dedi; tanık %80 doğru, %20 yanlış.'},
              {'on': 'Taksi probleminin Bayesçi cevabı',
               'arka': '%41 Mavi; taban oranı (%85 Yeşil) tanığın güvenilirliğinden (%80) biraz daha uç.'},
              {'on': 'Tanık olmasaydı', 'arka': 'Olasılık = Mavi taksilerin taban oranı = %15.'},
              {'on': 'Nedensel taksi versiyonu',
               'arka': 'Eşit sayıda taksi, ama kazaların %85’i Yeşil → “Yeşil şoförler pervasız” stereotipi; yargılar Bayesçi çözüme '
                       'yaklaşır.'},
              {'on': 'İki hikâye birbirini götürür',
               'arka': 'Çarpıp kaçma → pervasız Yeşil şoför; tanık → Mavi. Çelişen çıkarımlar şansı yaklaşık eşitler.'},
              {'on': 'İstatistiksel taban oranı',
               'arka': 'Topluluk hakkında gerçek; vakaya özgü bilgi varken az ağırlıklandırılır ya da ihmal edilir.'},
              {'on': 'Nedensel taban oranı',
               'arka': 'Vakanın nasıl oluştuğuna dair görüşü değiştirir; tekil vaka bilgisi gibi işlenip kolayca birleştirilir.'},
              {'on': 'Stereotip (yazarın tarafsız anlamı)',
               'arka': 'Grup hakkında olup her üyesine uygulanan ifade; sosyal kategorilerin normları ve prototipleri.'},
              {'on': 'Stereotip örnekleri',
               'arka': '“Bu şehir içi okulun mezunlarının çoğu üniversiteye gider.” “Fransa’da bisiklete ilgi yaygındır.”'},
              {'on': 'Kategorilerin normları', 'arka': 'Atları, buzdolaplarını, New York polislerini “normal” üyelerle düşünürüz.'},
              {'on': 'İroni',
               'arka': 'Taksi probleminde stereotip doğruluğu artırır; işe alım ve profillemede ise ona karşı (yazara göre haklı) bir norm '
                       'vardır.'},
              {'on': 'Direnmenin bedeli',
               'arka': 'Geçerli stereotipleri ihmal etmek optimal olmayan yargı doğurur; bedel ödenmeye değer ama inkârı bilimsel değil.'},
              {'on': 'Politik tartışmada duygu sezgisi',
               'arka': 'Savunduğumuz pozisyonun bedeli yok, karşı çıktığımızın faydası yok sanılır.'},
              {'on': 'Ajzen’in Yale sınavı (nedensel)',
               'arka': 'Sınıfın %75’i ya da %25’i geçti → “sınav zordu” çıkarımı; katılımcılar çok duyarlı.'},
              {'on': 'Ajzen (nedensel olmayan)', 'arka': '“Araştırmacı %75’inin kaldığı bir örneklem kurdu” → etkisi çok daha az.'},
              {'on': 'Yardım deneyi (NYU)',
               'arka': '6 kişilik grup, biri işbirlikçi; interkomda nöbet. 15 kişiden 4’ü hemen, 5’i çok sonra yardım etti, 6’sı hiç '
                       'çıkmadı.'},
              {'on': 'Sorumluluğun dağılması',
               'arka': 'Başkaları da çağrıyı duyduğunda bireyler kendini sorumluluktan kurtulmuş hisseder.'},
              {'on': '“Ve bu sen de demek”',
               'arka': 'Normal, dürüst insanlar da başkaları varken yardıma koşmayabilir; ders bunu kendine uygulamaktır.'},
              {'on': 'Nisbett ve Borgida’nın videoları',
               'arka': 'Sonuçları bilen ve bilmeyen öğrencilerin tahminleri aynıydı; taban oranı %27 olsa da “hemen yardım etti” dediler.'},
              {'on': 'Sessizce muaf tutmak',
               'arka': 'Öğrenciler kendilerini ve tanıdıklarını şaşırtıcı deney sonuçlarından sessizce muaf tutar (elektrik şoku '
                       'çalışmasında da).'},
              {'on': 'İşe yarayan öğretim',
               'arka': 'Yöntem + “bu iki kişi yardım etmedi” → öğrenciler genel sonucu son derece isabetli tahmin etti.'},
              {'on': 'Nisbett-Borgida cümlesi',
               'arka': '“Genelden özeli çıkarmaya isteksizlik, ancak özelden geneli çıkarmaya isteklilikle eşleşiyordu.”'},
              {'on': 'Öğrenmenin testi', 'arka': 'Yeni bilgi edinmek değil, karşılaşılan durumları anlayışın değişmesi.'},
              {'on': 'Bireysel sürprizin gücü',
               'arka': 'Şaşırtıcı bireysel vakalar uyumsuzluğu çözmeye ve nedensel hikâye kurmaya zorlar; istatistikten daha öğreticidir.'},
              {'on': 'Konuşurken: vaka göster',
               'arka': '“Sadece istatistikten öğreneceklerini varsayamayız. Sistem 1’lerini etkilemek için bir iki temsilî vaka '
                       'gösterelim.”'},
              {'on': 'Konuşurken: stereotipi besler',
               'arka': '“Bu istatistiğin göz ardı edileceğinden korkma; tersine, hemen bir stereotipi beslemek için kullanılacak.”'}],
  'gorsel_sorular': []},
 {'id': 'dk28',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Ortalamaya Gerileme',
  'alt': 'Övgü, ceza ve şans: uç sonuçların neden ortalamaya döndüğü ve zihnimizin buna neden sebep uydurduğu',
  'ozet': 'Uç bir performansın ardından daha sıradan bir performans gelmesi çoğu zaman övgünün ya da cezanın değil, şansın eseridir. '
          'Kahneman uçuş eğitmenleri, golf turnuvası ve Galton’un keşfiyle ortalamaya gerilemeyi anlatıyor: iki ölçüm arasındaki '
          'korelasyon mükemmel değilse gerileme kaçınılmazdır. Gerilemenin bir açıklaması vardır ama sebebi yoktur; zihnimiz ise ısrarla '
          'sebep arar.',
  'dersler': [{'baslik': 'Uçuş eğitmeninin itirazı: övgü kötüleştirir, bağırmak iyileştirir mi?',
               'metin': 'Kahneman, İsrail Hava Kuvvetleri’nde uçuş eğitmenlerine etkili eğitim psikolojisini anlatırken önemli bir ilkeyi '
                        'savunuyordu: iyileşen performansı ödüllendirmek, hataları cezalandırmaktan daha iyi çalışır; bu, güvercinler, '
                        'sıçanlar, insanlar ve başka hayvanlarla yapılmış pek çok araştırmayla desteklenir. Coşkulu konuşmasının ardından '
                        'gruptaki en deneyimli eğitmenlerden biri söz aldı: ödül kuşlar için iyi olabilir ama pilot adayları için değil. '
                        'Bir manevrayı temiz yapan adayı övdüğünde bir sonraki denemede genellikle daha kötü yaptığını, kötü yapanın '
                        'kulaklığına bağırdığında ise genellikle bir sonrakinde daha iyi yaptığını söyledi: “Bana ödülün işe yarayıp '
                        'cezanın yaramadığını söylemeyin, çünkü durum tam tersi.” Yazar için bu, yıllardır öğrettiği bir istatistik '
                        'ilkesini yeni bir ışıkta gördüğü sevinçli bir aydınlanma anıydı. Eğitmen haklıydı ama tamamen yanılıyordu da. '
                        'Gözlemi doğruydu: övdüğü performansların ardından çoğu zaman hayal kırıklığı, cezalandırdıklarının ardından '
                        'iyileşme geliyordu. Ama ödül ve cezanın etkinliğine dair çıkarımı tamamen yanlıştı. Gözlemlediği şey, performans '
                        'kalitesindeki rastgele dalgalanmalardan kaynaklanan ortalamaya gerilemeydi. Doğal olarak sadece ortalamanın çok '
                        'üstünde performans göstereni övüyordu; o aday o denemede muhtemelen şanslıydı ve övülse de övülmese de '
                        'kötüleşmesi olasıydı. Benzer şekilde sadece alışılmadık derecede kötü performansta bağırıyordu ve aday ne '
                        'yapılırsa yapılsın muhtemelen iyileşecekti. Eğitmen, rastgele bir sürecin kaçınılmaz dalgalanmalarına nedensel '
                        'bir yorum yüklemişti.',
               'noktalar': ['İlke: iyileşmeyi ödüllendirmek hatayı cezalandırmaktan iyidir',
                            'Eğitmen: övgüden sonra kötüleşme, bağırmadan sonra iyileşme görüyordu',
                            'Gözlem doğru, çıkarım yanlış',
                            'Sadece uç performanslar övülüp cezalandırılıyordu',
                            'Rastgele dalgalanmaya nedensel yorum yüklendi'],
               'gorseller': []},
              {'baslik': 'Tebeşirle hedef, iki bozuk para ve hayatın sapkın geri bildirimi',
               'metin': 'Bu itiraz bir cevap gerektiriyordu ama tahmin cebiri dersi pek coşkuyla karşılanmayacaktı. Kahneman bunun yerine '
                        'yere tebeşirle bir hedef çizdi. Odadaki her subaydan sırtını hedefe dönüp, bakmadan art arda iki bozuk parayı '
                        'hedefe atmasını istedi. Hedefe uzaklıkları ölçüp her yarışmacının iki sonucunu tahtaya yazdılar. Sonra sonuçları '
                        'ilk atıştaki en iyiden en kötüye doğru yeniden sıraladılar. İlk seferde en iyi yapanların çoğunun (hepsinin '
                        'değil) ikinci atışta kötüleştiği, kötü yapanların genellikle iyileştiği açıkça görülüyordu. Yazar eğitmenlere, '
                        'tahtadaki tablonun akrobatik manevraların ardışık denemeleri hakkında duydukları şeyle örtüştüğünü gösterdi: kötü '
                        'performansın ardından genellikle iyileşme, iyi performansın ardından kötüleşme geliyordu; ne övgünün ne cezanın '
                        'yardımı olmadan. Yazarın o gün keşfettiği şey, uçuş eğitmenlerinin talihsiz bir olasılık ilişkisine sıkışmış '
                        'olmasıydı: performans kötü olduğunda cezalandırdıkları için, ceza aslında etkisiz olsa bile, ardından gelen '
                        'iyileşmeyle çoğunlukla “ödüllendiriliyorlardı.” Üstelik bu çıkmazda yalnız değillerdi. Kahneman insanlık durumuna '
                        'dair önemli bir gerçeğe rastlamıştı: hayatın bize sunduğu geri bildirim sapkındır. İnsanlar bizi memnun ettiğinde '
                        'onlara iyi, etmediğinde kötü davranmaya eğilimli olduğumuz için, istatistiksel olarak iyi davrandığımız için '
                        'cezalandırılır, kötü davrandığımız için ödüllendiriliriz.',
               'noktalar': ['Sırtını dönüp bakmadan iki bozuk para atmak',
                            'İlk atışta en iyiler çoğunlukla kötüleşti',
                            'İlk atışta en kötüler genellikle iyileşti',
                            'Övgü ya da ceza olmadan aynı örüntü',
                            'Hayatın geri bildirimi sapkındır',
                            'İyi davranınca istatistiksel olarak cezalandırılır, kötü davranınca ödüllendiriliriz'],
               'gorseller': []},
              {'baslik': 'Yetenek ve şans: golf turnuvası',
               'metin': 'Edge dergisinin editörü John Brockman bilim insanlarından “en sevdikleri denklemi” istediğinde Kahneman şunları '
                        'önerdi: başarı = yetenek + şans; büyük başarı = biraz daha fazla yetenek + çok fazla şans. Bu sıradan fikir, üst '
                        'düzey bir golf turnuvasının ilk iki gününe uygulandığında şaşırtıcı sonuçlar doğurur. Basitlik için iki günde de '
                        'ortalama skorun par 72 olduğunu varsayın. İlk gün 66 ile bitiren çok iyi bir oyuncuya odaklanın. İlk çıkarım: bu '
                        'oyuncu ortalama katılımcıdan daha yeteneklidir. Formül, eşit derecede haklı ikinci bir çıkarım da önerir: o gün '
                        'ortalamanın üstünde şanslıydı. Aynı şekilde 5 üstü par (77) skor yapan bir oyuncunun hem oldukça zayıf olduğunu '
                        'hem de kötü bir gün geçirdiğini düşünmek için sebebiniz vardır. Bu çıkarımlar kesin değildir; 77 yapan oyuncu '
                        'aslında çok yetenekli olup korkunç bir gün geçirmiş olabilir. Ama şu çıkarımlar makuldür ve yanlış olduğundan '
                        'daha sık doğru çıkar: ilk gün ortalamanın üstü skor = ortalama üstü yetenek + ilk gün şanslı; ortalamanın altı '
                        'skor = ortalama altı yetenek + ilk gün şanssız.',
               'noktalar': ['Başarı = yetenek + şans',
                            'Büyük başarı = biraz daha fazla yetenek + çok fazla şans',
                            'Ortalama par 72; ilk gün 66 → yetenekli VE şanslı',
                            '77 (5 üstü par) → zayıf VE kötü gün',
                            'Çıkarımlar kesin değil ama çoğunlukla doğru'],
               'gorseller': []},
              {'baslik': 'İkinci günü tahmin etmek: ortalamaya gerileme',
               'metin': 'Bir oyuncunun ilk gün skorunu biliyor ve ikinci gün skorunu tahmin etmeniz isteniyor. Oyuncunun yetenek düzeyini '
                        'koruyacağını beklersiniz; bu yüzden en iyi tahminleriniz birinci oyuncu için “ortalamanın üstü”, ikinci için '
                        '“ortalamanın altı”dır. Şans ise başka meseledir: herhangi bir günün şansını tahmin edemeyeceğiniz için en iyi '
                        'tahmininiz şansın ortalama olacağıdır. Dolayısıyla başka bilgi yokken ikinci gün için en iyi tahmininiz birinci '
                        'günün tekrarı olmamalıdır. Söylenebilecek en fazla şey şudur: İlk gün iyi yapan oyuncu ikinci gün de muhtemelen '
                        'başarılı olur ama daha az, çünkü ilk gündeki olağandışı şansın devam etmesi olası değildir. İlk gün kötü yapan '
                        'oyuncu ikinci gün muhtemelen ortalamanın altında kalır ama iyileşir, çünkü kötü şans serisinin devam etmesi olası '
                        'değildir. İki oyuncu arasındaki farkın da ikinci gün daralmasını bekleriz. İkinci gün için en iyi tahminin, '
                        'dayandığı kanıttan (ilk gün skoru) daha ılımlı, ortalamaya daha yakın olmasına bu yüzden ortalamaya gerileme '
                        'denir. Orijinal skor ne kadar uçsa o kadar çok gerileme beklenir, çünkü çok iyi bir skor çok şanslı bir günü '
                        'düşündürür. Gerileyen tahmin makuldür ama isabeti garanti değildir: ilk gün 66 yapanlardan birkaçı şansları daha '
                        'da iyileşirse ikinci gün daha iyi yapar; çoğu ise daha kötü yapar.',
               'noktalar': ['Yetenek korunur, şansın ortalama olacağı tahmin edilir',
                            'İyi oyuncu yine iyi ama daha az; kötü oyuncu iyileşir',
                            'İki oyuncu arasındaki fark daralır',
                            'Ne kadar uç skor, o kadar çok gerileme',
                            'Gerileyen tahmin makul ama garanti değil'],
               'gorseller': []},
              {'baslik': 'Zaman okunun tersi, Sports Illustrated laneti ve kayakla atlama',
               'metin': 'Şimdi zaman okunun tersine gidin: oyuncuları ikinci gün performansına göre sıralayıp birinci gün performanslarına '
                        'bakın. Ortalamaya gerilemenin tam olarak aynı örüntüsünü bulursunuz: ikinci gün en iyi yapanlar o gün muhtemelen '
                        'şanslıydı ve en iyi tahmin, birinci gün daha az şanslı olup daha kötü yaptıklarıdır. Geç bir olaydan erken bir '
                        'olayı tahmin ederken de gerileme gözlemlemeniz, gerilemenin nedensel bir açıklaması olmadığına sizi ikna '
                        'etmelidir. Gerileme etkileri her yerdedir, onları açıklayan yanlış nedensel hikâyeler de öyle. Bilinen bir örnek '
                        '“Sports Illustrated laneti”dir: derginin kapağına çıkan sporcunun ertesi sezon kötü performansa mahkûm olduğu '
                        'iddiası. Açıklama olarak çoğu zaman aşırı özgüven ve yüksek beklentileri karşılama baskısı öne sürülür. Daha '
                        'basit bir açıklama var: kapağa çıkan sporcu önceki sezon olağanüstü performans göstermiş olmalıdır, muhtemelen '
                        'şansın bir dürtmesiyle; şans ise vefasızdır. Kahneman, Amos’la sezgisel tahmin üzerine makale yazarken Kış '
                        'Olimpiyatları’nda erkekler kayakla atlama yarışmasını izliyordu; her sporcu iki atlayış yapar, sonuçlar '
                        'birleştirilir. Sunucunun ikinci atlayış öncesi yorumları onu şaşırttı: “Norveçli harika bir ilk atlayış yaptı; '
                        'gergin olacak, liderliğini korumaya çalışacak ve muhtemelen daha kötü yapacak” ya da “İsveçli kötü bir ilk '
                        'atlayış yaptı; kaybedecek bir şeyi yok, rahat olacak ve bu ona yardım eder.” Sunucu ortalamaya gerilemeyi fark '
                        'etmiş ve hiçbir kanıtı olmayan nedensel bir hikâye uydurmuştu. Hikâye doğru bile olabilir, belki nabızları '
                        'ölçülse kötü ilk atlayıştan sonra daha rahat oldukları görülürdü, belki de görülmezdi. Hatırlanacak nokta: ilk '
                        'atlayıştan ikinciye değişim nedensel bir açıklamaya ihtiyaç duymaz; ilk atlayışta şansın rol oynamasının '
                        'matematiksel olarak kaçınılmaz sonucudur.',
               'noktalar': ['Zaman okunun tersinde de gerileme görülür → sebep yok',
                            'Sports Illustrated laneti: kapak öncesi sezon şanslıydı',
                            'Kayakla atlama sunucusu gerilemeye nedensel hikâye uydurdu',
                            'Değişim matematiksel olarak kaçınılmaz; açıklama gerekmez'],
               'gorseller': []},
              {'baslik': 'Galton’un keşfi: “Kalıtsal Boyda Vasatlığa Doğru Gerileme”',
               'metin': 'Gerileme insan zihnine o kadar yabancıdır ki yerçekimi teorisinden ve diferansiyel hesaptan iki yüz yıl sonra '
                        'tanımlanıp anlaşılabildi; üstelik bunu 19. yüzyıl Britanya’sının en iyi zihinlerinden biri büyük güçlükle '
                        'başardı. Ortalamaya gerilemeyi 19. yüzyılın sonlarında, Charles Darwin’in üvey kuzeni ve ünlü çok yönlü bilgin '
                        'Sir Francis Galton keşfedip adlandırdı. Galton 1886’da yayımladığı “Regression towards Mediocrity in Hereditary '
                        'Stature” (Kalıtsal Boyda Vasatlığa Doğru Gerileme) makalesinde ardışık tohum kuşaklarının boyutlarını ve '
                        'çocukların boyunu ebeveynlerinin boyuyla karşılaştırdı. Tohum çalışmalarını 9 Şubat 1877’de Kraliyet '
                        'Enstitüsü’nde verdiği bir konferansın temeli yaptığını yazar: yavru tohumlar ebeveynlerine benzemiyor, her zaman '
                        'daha vasat oluyordu; ebeveynler büyükse onlardan küçük, çok küçükse onlardan büyük. Ortalama yavru gerilemesi, '
                        'ebeveynin ortalamadan sapmasıyla doğru orantılıydı. Galton, dünyanın en eski bağımsız araştırma topluluğu olan '
                        'Kraliyet Enstitüsü’ndeki bilgili dinleyicilerin de onun kadar şaşıracağını bekliyordu. Yazara göre asıl dikkat '
                        'çekici olan, Galton’un soluduğumuz hava kadar yaygın bir istatistiksel düzenlilik karşısında şaşırmasıdır. '
                        'Gerileme etkileri her yerdedir ama onları tanımayız; göz önünde saklanırlar. Galton’un tohumlardaki keşiften, iki '
                        'ölçüm arasındaki korelasyon mükemmel olmadığında gerilemenin kaçınılmaz olduğu genel fikrine ulaşması birkaç yıl '
                        'sürdü ve döneminin en parlak istatistikçilerinin yardımına ihtiyaç duydu.',
               'noktalar': ['Gerileme, yerçekimi ve diferansiyel hesaptan ~200 yıl sonra anlaşıldı',
                            'Sir Francis Galton: Darwin’in üvey kuzeni, çok yönlü bilgin',
                            '1886 makalesi; 9 Şubat 1877 Kraliyet Enstitüsü konferansı (tohumlar)',
                            'Yavru gerilemesi ebeveynin sapmasıyla orantılı',
                            'Genel kural: korelasyon mükemmel değilse gerileme kaçınılmaz'],
               'gorseller': []},
              {'baslik': 'Farklı ölçekler: kilo ve piyano, Tom ve Barbara',
               'metin': 'Galton’un aşması gereken engellerden biri, kilo ve piyano çalma gibi farklı ölçeklerle ölçülen değişkenler '
                        'arasındaki gerilemeyi ölçmekti. Bu, topluluğu referans alarak yapılır. Bir ilkokulun tüm sınıflarından 100 '
                        'çocuğun kilosunun ve piyano becerisinin ölçülüp her ikisinde yüksekten düşüğe sıralandığını düşünün. Jane '
                        'piyanoda üçüncü, kiloda yirmi yedinci ise onun boyundan çok daha iyi bir piyanist olduğunu söylemek uygundur. '
                        'Basitleştirici varsayımlar: her yaşta piyano başarısı yalnızca haftalık çalışma saatine, kilo yalnızca dondurma '
                        'tüketimine bağlıdır; dondurma tüketimi ile haftalık çalışma saati ilişkisizdir. Sıralarla (ya da '
                        'istatistikçilerin tercih ettiği standart puanlarla) şöyle yazılabilir: kilo = yaş + dondurma tüketimi; piyano = '
                        'yaş + haftalık çalışma saati. Kilodan piyanoyu ya da tersini tahmin ederken ortalamaya gerileme olacağı görülür. '
                        'Tom hakkında bildiğiniz tek şey kiloda on ikinci (ortalamanın epey üstü) olmasıysa, istatistiksel olarak '
                        'muhtemelen ortalamadan büyük olduğunu ve diğer çocuklardan daha çok dondurma yediğini çıkarabilirsiniz. Barbara '
                        'hakkında bildiğiniz tek şey piyanoda seksen beşinci (grubun epey altı) olmasıysa, muhtemelen küçük olduğunu ve '
                        'çoğu çocuktan daha az çalıştığını çıkarabilirsiniz.',
               'noktalar': ['Farklı ölçekler topluluk sıralamasıyla karşılaştırılır',
                            'Jane: piyanoda 3., kiloda 27. → boyundan iyi piyanist',
                            'Kilo = yaş + dondurma; piyano = yaş + çalışma',
                            'Ortak faktör (yaş) kısmi olduğundan gerileme olur',
                            'Tom kiloda 12. → büyük ve çok dondurma yiyor olabilir; Barbara piyanoda 85. → küçük ve az çalışıyor olabilir'],
               'gorseller': []},
              {'baslik': 'Korelasyon katsayısı ve örnekleri',
               'metin': '0 ile 1 arasında değişen korelasyon katsayısı, iki ölçümün paylaştığı faktörlerin göreli ağırlığının ölçüsüdür. '
                        'Örneğin genlerimizin yarısını her bir ebeveynimizle paylaşırız ve boy gibi çevresel etkinin görece az olduğu '
                        'özelliklerde ebeveyn ile çocuk arasındaki korelasyon .50’den çok uzak değildir. Yazarın verdiği örnekler: '
                        'Nesnelerin İngiliz ya da metrik birimlerle hassas ölçülen boyutları arasındaki korelasyon 1’dir; birini etkileyen '
                        'her etken diğerini de etkiler, belirleyicilerin %100’ü ortaktır. Yetişkin Amerikalı erkeklerde beyan edilen boy '
                        'ile kilo arasındaki korelasyon .41’dir; kadınlar ve çocuklar eklenseydi çok daha yüksek olurdu, çünkü cinsiyet ve '
                        'yaş hem boyu hem kiloyu etkiler ve ortak faktörlerin ağırlığını artırır. SAT puanları ile üniversite not '
                        'ortalaması arasındaki korelasyon yaklaşık .60’tır; ama yetenek testleri ile lisansüstü başarı arasındaki '
                        'korelasyon çok daha düşüktür, çünkü bu seçilmiş grupta ölçülen yetenek pek değişmez; herkesin yeteneği benzerse '
                        'bu ölçümdeki farkların başarıda büyük rol oynaması olası değildir. ABD’de gelir ile eğitim düzeyi arasındaki '
                        'korelasyon yaklaşık .40’tır. Aile geliri ile telefon numarasının son dört hanesi arasındaki korelasyon 0’dır.',
               'noktalar': ['Korelasyon: ortak faktörlerin göreli ağırlığı (0–1)',
                            'Ebeveyn–çocuk boyu ≈ .50; İngiliz/metrik ölçüm = 1',
                            'Yetişkin Amerikalı erkeklerde boy–kilo = .41',
                            'SAT–üniversite not ortalaması ≈ .60; seçilmiş grupta yetenek–başarı çok daha düşük',
                            'Gelir–eğitim ≈ .40; gelir–telefon numarası = 0'],
               'gorseller': []},
              {'baslik': 'Zeki kadınlar ve eşleri: ilginç ile sıradan aynı şey',
               'metin': 'Galton’un korelasyon ile regresyonun iki ayrı kavram değil, aynı kavramın farklı bakış açıları olduğunu anlaması '
                        'yıllar aldı. Genel kural basit ama sonuçları şaşırtıcıdır: iki puan arasındaki korelasyon mükemmel olmadığında '
                        'ortalamaya gerileme olur. Çoğu insanın ilginç bulduğu bir önermeyi ele alın: “Çok zeki kadınlar kendilerinden '
                        'daha az zeki erkeklerle evlenme eğilimindedir.” Bir partide açıklama isteyin; arkadaşlarınız seve seve açıklama '
                        'yapar. İstatistiğe biraz aşina olanlar bile önermeyi kendiliğinden nedensel yorumlar: belki çok zeki kadınlar '
                        'eşit zekâdaki erkeklerin rekabetinden kaçınıyordur, belki zeki erkekler zeki kadınlarla rekabet etmek istemediği '
                        'için eş seçiminde taviz vermek zorunda kalıyorlardır. İyi bir partide daha uçuk açıklamalar da çıkar. Şimdi şu '
                        'önermeyi düşünün: “Eşlerin zekâ puanları arasındaki korelasyon mükemmel değildir.” Bu açıkça doğrudur ve hiç '
                        'ilginç değildir; korelasyonun mükemmel olmasını kim bekler ki? Açıklanacak bir şey yoktur. Ama ilginç bulduğunuz '
                        'önerme ile sıradan bulduğunuz önerme cebirsel olarak eşdeğerdir. Eşlerin zekâsı arasındaki korelasyon mükemmel '
                        'değilse (ve ortalamada kadınlar ile erkekler zekâda farklı değilse), çok zeki kadınların ortalamada kendilerinden '
                        'daha az zeki kocalarla evli olması (ve elbette tersi) matematiksel bir kaçınılmazlıktır. Gözlenen gerileme, '
                        'mükemmel olmayan korelasyondan daha ilginç ya da daha açıklanabilir olamaz.',
               'noktalar': ['Korelasyon ve regresyon aynı kavramın iki yüzü',
                            '“Zeki kadınlar daha az zeki erkeklerle evlenir” = ilginç, nedensel yorumlanır',
                            '“Eşlerin zekâ korelasyonu mükemmel değil” = sıradan',
                            'İkisi cebirsel olarak eşdeğer',
                            'Gerileme, kusurlu korelasyondan daha fazla açıklama gerektirmez'],
               'gorseller': []},
              {'baslik': 'Açıklaması var, sebebi yok: neden bu kadar zor?',
               'metin': 'İstatistikçi David Freedman, bir ceza ya da hukuk davasında regresyon konusu açılırsa jüriye regresyonu anlatmak '
                        'zorunda kalan tarafın davayı kaybedeceğini söylerdi. Neden bu kadar zor? Ana sebep kitabın tekrar eden temasıdır: '
                        'zihnimiz nedensel açıklamalara güçlü biçimde yatkındır ve “salt istatistikle” iyi başa çıkamaz. Dikkatimiz bir '
                        'olaya çekildiğinde çağrışım hafızası onun sebebini arar; daha doğrusu aktivasyon hafızada zaten kayıtlı herhangi '
                        'bir sebebe otomatik olarak yayılır. Gerileme fark edildiğinde nedensel açıklamalar çağrılır, ama yanlış olurlar; '
                        'çünkü gerçek şu ki ortalamaya gerilemenin bir açıklaması vardır ama sebebi yoktur. Golf turnuvasında dikkat çeken '
                        'olay, ilk gün başarılı olan oyuncuların performansının sık sık düşmesidir; en iyi açıklama o oyuncuların o gün '
                        'alışılmadık derecede şanslı olmasıdır, ama bu açıklama zihnimizin tercih ettiği nedensel güçten yoksundur. Hatta '
                        'ilginç gerileme açıklamaları sunan insanlara iyi para öderiz: “Şirket bu yıl daha iyi yaptı çünkü geçen yıl kötü '
                        'yapmıştı” diyerek doğruyu söyleyen bir ekonomi yorumcusunun ekrandaki ömrü muhtemelen kısa olur. Gerilemeyle '
                        'ilgili güçlüklerimiz hem Sistem 1’den hem Sistem 2’den kaynaklanır: özel eğitim olmadan, hatta biraz istatistik '
                        'eğitiminden sonra bile korelasyon ile regresyon ilişkisi belirsiz kalır; Sistem 2 bunu anlamakta ve öğrenmekte '
                        'zorlanır; bunun bir kısmı Sistem 1’in nedensel yorum için ısrarlı talebinden kaynaklanır.',
               'noktalar': ['Freedman: regresyonu jüriye anlatmak zorunda kalan taraf kaybeder',
                            'Zihin sebep arar, “salt istatistik”le zorlanır',
                            'Gerilemenin açıklaması var, sebebi yok',
                            '“Geçen yıl kötüydü, bu yıl iyi” diyen yorumcu ekranda uzun kalmaz',
                            'Hem Sistem 1 (sebep talebi) hem Sistem 2 (anlama güçlüğü) zorlanır'],
               'gorseller': []},
              {'baslik': 'Enerji içeceği, kontrol grubu ve mağaza satış tahmini',
               'metin': '“Enerji içeceğiyle tedavi edilen depresif çocuklar üç ayda belirgin biçimde iyileşti.” Yazar bu manşeti '
                        'uydurduğunu ama bildirdiği olgunun doğru olduğunu söylüyor: bir grup depresif çocuğa bir süre enerji içeceği '
                        'verseniz klinik olarak anlamlı bir iyileşme görürsünüz. Bir süre amuda kalkan ya da günde yirmi dakika kedi '
                        'kucaklayan depresif çocuklar da iyileşir. Bu tür manşetleri okuyanların çoğu iyileşmeye içeceğin ya da kedinin '
                        'yol açtığı sonucunu otomatik olarak çıkarır, ama bu tamamen haksız bir çıkarımdır. Depresif çocuklar uç bir '
                        'gruptur, diğer çocukların çoğundan daha depresiftirler; uç gruplar zamanla ortalamaya geriler. Ardışık '
                        'testlerdeki depresyon puanları arasındaki korelasyon mükemmel olmadığından, hiç kedi kucaklamasalar da Red Bull '
                        'içmeseler de biraz iyileşirler. Bir enerji içeceğinin ya da herhangi bir tedavinin etkili olduğu sonucuna varmak '
                        'için tedavi alan hastaları tedavi almayan (ya da daha iyisi plasebo alan) bir “kontrol grubu”yla karşılaştırmak '
                        'gerekir; kontrol grubunun sadece gerileme yoluyla iyileşmesi beklenir ve deneyin amacı tedavi edilenlerin '
                        'gerilemenin açıklayabileceğinden fazla iyileşip iyileşmediğini bulmaktır. Gerilemenin yanlış nedensel yorumları '
                        'popüler basın okurlarıyla sınırlı değildir; istatistikçi Howard Wainer, aynı hatayı yapan, yani salt korelasyonu '
                        'nedensellikle karıştıran seçkin araştırmacıların uzun bir listesini çıkarmıştır. Yazarın favori örneklerinden '
                        'biri Max Bazerman’ın “Judgment in Managerial Decision Making” kitabından uyarlanmıştır: Benzer büyüklükte ve ürün '
                        'çeşitliliğinde dört mağazalı bir zincirin satış tahmincisisiniz; satışlar konum, rekabet ve rastgele etkenlerle '
                        'farklılaşıyor. 2011 sonuçları: 1. mağaza 11 milyon $, 2. mağaza 23 milyon $, 3. mağaza 18 milyon $, 4. mağaza 29 '
                        'milyon $; toplam 61 milyon $. Ekonomistlerin satışların genel olarak %10 artacağı tahminini kabul etmeniz '
                        'isteniyor; 2012 toplamı 67,1 milyon $ olmalı. Her mağazaya %10 eklemek bariz ama yanlış çözümdür. Tahminleriniz '
                        'gerileyen olmalıdır: düşük performanslı şubelere %10’dan fazla, diğerlerine daha az ekleyin (hatta çıkarın). Bunu '
                        'başkalarına sorarsanız “neden bu kadar bariz bir soruyla uğraşıyorsun?” şaşkınlığıyla karşılaşabilirsiniz; '
                        'Galton’un acı biçimde keşfettiği gibi regresyon kavramı hiç de bariz değildir.',
               'noktalar': ['Depresif çocuklar uç grup → tedavisiz de biraz iyileşir',
                            'Etkiyi kanıtlamak için kontrol grubu (tercihen plasebo) şart',
                            'Howard Wainer: seçkin araştırmacılar da korelasyonu nedensellikle karıştırır',
                            'Bazerman: 11, 23, 18, 29 milyon $; toplam 61 → 67,1 milyon $',
                            'Gerileyen tahmin: zayıf şubeye %10’dan fazla, güçlüye daha az'],
               'gorseller': []},
              {'baslik': '“Vasatlığa gerileme üzerine konuşurken”',
               'metin': 'Bölüm üç örnek cümleyle bitiyor. Birincisi: “Deneyimlerinin ona eleştirinin övgüden daha etkili olduğunu '
                        'öğrettiğini söylüyor. Anlamadığı şey, bunun tamamen ortalamaya gerilemeden kaynaklandığı.” İkincisi: “Belki '
                        'ikinci mülakatı ilkinden daha az etkileyiciydi çünkü bizi hayal kırıklığına uğratmaktan korkuyordu; ama daha '
                        'olası olan, ilk mülakatının alışılmadık derecede iyi olmasıydı.” Üçüncüsü: “Eleme sürecimiz iyi ama mükemmel '
                        'değil, bu yüzden gerileme beklemeliyiz. En iyi adayların çoğu zaman beklentilerimizi karşılamamasına '
                        'şaşırmamalıyız.” Üç cümle de iş hayatındaki aynı tuzağa işaret ediyor: uç bir gözlemin ardından gelen daha '
                        'sıradan gözlemi bir sebebe bağlamak.',
               'noktalar': ['“Eleştiri övgüden etkili” inancı gerilemeden doğar',
                            'İkinci mülakat zayıfsa muhtemelen ilki olağandışı iyiydi',
                            'Mükemmel olmayan eleme → en iyi adaylarda gerileme beklenir',
                            'Uç gözlemden sonraki sıradanlığa sebep uydurma'],
               'gorseller': []}],
  'puf': ['Bir çalışanı çok iyi bir işten sonra övdüğünde bir sonraki işinin daha sıradan olması övgünün zararı değil, büyük ihtimalle '
          'gerilemedir; övmeyi bırakma.',
          'Kötü bir performanstan sonra sert eleştirinin “işe yaradığını” düşündüğünde, eleştirmeseydin de iyileşme olabileceğini hatırla.',
          'Bir fonun ya da hissenin olağanüstü bir yılından sonra aynı getiriyi bekleme; uç sonuçlar şansla şişmiş olabilir.',
          'En kötü performans gösteren varlık/strateji bir sonraki dönem toparlarsa bunun sebebini aramadan önce gerilemeyi düşün.',
          'Bir müdahalenin (yeni yönetici, yeni yöntem, yeni ilaç) etkisini değerlendirirken mutlaka müdahalesiz bir karşılaştırma grubu '
          'ara.',
          'Kriz anında (en kötü noktada) alınan önlemlerin sonrasındaki iyileşmeyi tamamen önlemlere bağlama; uç noktadan dönüş '
          'kendiliğinden de olur.',
          'Bütçe ve satış tahminlerinde her birime aynı yüzdeyi ekleme; zayıf birimler için daha fazla, güçlüler için daha az artış öngör.',
          'Mülakatta çok parlayan bir adayın işte daha sıradan çıkmasına hazırlıklı ol; eleme süreci mükemmel değilse gerileme '
          'kaçınılmazdır.',
          '“Kapak laneti”, “ikinci albüm sendromu” gibi hikâyeleri duyduğunda önce olağanüstü ilk dönemin şansla desteklenmiş '
          'olabileceğini düşün.',
          'Bir sporcu, yönetici ya da ekip için “baskı yüzünden kötüleşti” açıklamasını kabul etmeden önce sadece gerileme olup olmadığını '
          'sor.',
          'İki ölçüm arasındaki korelasyon ne kadar düşükse, birinden diğerini tahmin ederken o kadar çok ortalamaya yaklaş.',
          'İnsanlara iyi davrandığında “cezalandırıldığını” hissedersen, hayatın sapkın geri bildirimini hatırla ve iyi davranmaya devam '
          'et.'],
  'senaryolar': [{'durum': 'Bir satış müdürü şöyle diyor: “Geçen ay rekor kıran ekibimi övdüm, bu ay performansları düştü. Geçen ay '
                           'hedefin çok altında kalan ekibi ise azarladım, bu ay toparladılar. Demek ki övgü işe yaramıyor, azar yarıyor.”',
                  'soru': 'Bölüme göre bu çıkarımın sorunu nedir?',
                  'secenekler': ['Azarlamak gerçekten övmekten daha etkili bir yöntemdir',
                                 'Övgü ekibi gevşettiği için performans düşmüştür',
                                 'Müdürün gözlemi tamamen yanlıştır, böyle bir örüntü yoktur',
                                 'Uç performanslar şansla şişer; sonra ortalamaya dönülür'],
                  'dogru': 3,
                  'aciklama': 'Uçuş eğitmeni örneği: gözlem doğru, çıkarım yanlış. Sadece uç performanslar övülüp azarlandığı için '
                              'ardından gelen dönüş ortalamaya gerilemedir; övgü ya da azarın etkisi değildir.'},
                 {'durum': 'Bir yatırım dergisi “Yılın Fon Yöneticisi” seçtiği kişileri kapağa koyuyor. Okurlar kapağa çıkanların ertesi '
                           'yıl genellikle vasat getiri sağladığını fark edip “kapak laneti” diyor.',
                  'soru': 'Kahneman’ın Sports Illustrated örneğine göre en basit açıklama nedir?',
                  'secenekler': ['Kapak, yöneticilerde aşırı özgüven yaratıp onları bozuyor',
                                 'Kapağa çıkmak için gereken yıl muhtemelen şansla desteklenmişti',
                                 'Dergi bilerek ertesi yıl başarısız olacak kişileri seçiyor',
                                 'Yöneticiler kapaktan sonra işlerini bırakıp tanınırlığın tadını çıkarıyor'],
                  'dogru': 1,
                  'aciklama': 'Kapağa çıkmak için önceki dönem olağanüstü performans gerekir; bu muhtemelen şansın dürtmesiyle olmuştur ve '
                              'şans vefasızdır. Aşırı özgüven gibi nedensel hikâyelere gerek yoktur.'},
                 {'durum': 'Dört mağazalı bir zincirde geçen yıl satışlar 10, 20, 30 ve 40 milyon TL. Ekonomistler toplam satışın %10 '
                           'artacağını öngörüyor. Planlama ekibi her mağazaya aynen %10 ekliyor.',
                  'soru': 'Bazerman’dan uyarlanan örneğe göre daha iyi tahmin nasıl yapılır?',
                  'secenekler': ['Her mağazaya tam olarak %10 eklemek en doğru ve tutarlı yoldur',
                                 'En iyi mağazaya %10’dan fazla, en zayıfa daha az eklemek',
                                 'Zayıf mağazalara %10’dan fazla, güçlülere daha az eklemek',
                                 'Bütün mağazalara aynı tutarda (yüzde değil) artış eklemek'],
                  'dogru': 2,
                  'aciklama': 'Satışlar kısmen rastgele etkenlere bağlı olduğundan tahminler gerileyen olmalı: düşük performanslı şubelere '
                              '%10’dan fazla, diğerlerine daha az (hatta eksi) eklenmeli; toplam yine %10 artmalı.'},
                 {'durum': 'Bir şirket, en kötü performans gösteren 20 şubesine yeni bir koçluk programı uyguluyor. Altı ay sonra bu '
                           'şubelerin çoğu belirgin biçimde iyileşmiş; yönetim programı bütün şirkete yaymak istiyor.',
                  'soru': 'Karar vermeden önce bölüme göre neye bakılmalı?',
                  'secenekler': ['Programsız benzer zayıf şubelerin de iyileşip iyileşmediğine',
                                 'Programın maliyetinin şube başına ne kadar olduğuna',
                                 'Koçların şubelerden aldığı memnuniyet puanlarının yüksekliğine',
                                 'İyileşen şubelerin müdürlerinin kişisel görüşlerine'],
                  'dogru': 0,
                  'aciklama': 'En kötü şubeler uç gruptur ve hiçbir şey yapılmasa da ortalamaya doğru iyileşir. Depresif çocuk örneğindeki '
                              'gibi etkiyi kanıtlamak için müdahale almayan bir kontrol grubu gerekir.'},
                 {'durum': 'Bir adayın ilk mülakatı muhteşemdi; ikinci mülakatı ise iyi ama sıradandı. Bir yönetici “Muhtemelen bizi hayal '
                           'kırıklığına uğratmaktan korktu, gerildi” diyor.',
                  'soru': 'Bölüm sonundaki cümleye göre daha olası açıklama nedir?',
                  'secenekler': ['Adayın aslında yeteneksiz olduğu',
                                 'İlk mülakatın alışılmadık derecede iyi geçmiş olduğu',
                                 'Mülakatı yapanların ikinci seferde adaya haksızlık ettiği',
                                 'Adayın ikinci mülakata hiç hazırlanmadığı'],
                  'dogru': 1,
                  'aciklama': '“Belki ikinci mülakatı daha az etkileyiciydi çünkü bizi hayal kırıklığına uğratmaktan korkuyordu; ama daha '
                              'olası olan, ilk mülakatının alışılmadık derecede iyi olmasıydı.”'},
                 {'durum': 'Bir spor yorumcusu: “Bu forvet ilk yarıda üç gol attı; ikinci yarıda baskı altında kalacak ve muhtemelen '
                           'etkisiz olacak. Rakip forvet ise ilk yarıda hiçbir şey yapamadı; kaybedecek bir şeyi yok, rahatlayacak.”',
                  'soru': 'Bölümdeki hangi örnek bu yorumla aynı hatayı içerir?',
                  'secenekler': ['Kayakla atlama sunucusunun yorumları',
                                 'Galton’un tohum deneyindeki ölçüm sonuçları',
                                 'Bazerman’ın mağaza satış tahmini',
                                 'Korelasyon katsayısı örnekleri'],
                  'dogru': 0,
                  'aciklama': 'Kayakla atlama sunucusu da gerilemeyi fark edip kanıtı olmayan bir nedensel hikâye (gerginlik, rahatlık) '
                              'uydurmuştu. İlk yarıdan ikinciye değişim, ilk yarıda şansın rol oynamasının matematiksel sonucudur.'},
                 {'durum': 'Bir ekonomi kanalında yorumcu, “Şirket bu yıl iyi bir yıl geçirdi, çünkü geçen yıl çok kötü bir yıl '
                           'geçirmişti” diyor ve izleyiciler bunu tatmin edici bulmuyor.',
                  'soru': 'Yazara göre bu tepki neyi gösterir?',
                  'secenekler': ['Yorumcunun açıklamasının istatistiksel olarak tamamen yanlış olduğunu',
                                 'İzleyicilerin regresyon istatistiğini çok iyi bildiğini',
                                 'Gerilemede zihnin istediği nedensel gücün olmadığını',
                                 'Ekonomide gerileme diye bir şeyin olmadığını'],
                  'dogru': 2,
                  'aciklama': 'Gerilemenin açıklaması vardır ama sebebi yoktur; zihnimiz nedensel güç ister. Yazara göre bunu doğru '
                              'söyleyen yorumcunun ekrandaki ömrü kısa olur.'},
                 {'durum': 'Bir İK müdürü, çok titiz bir eleme sürecinden geçen “yıldız” adayların işte çoğu zaman beklentinin altında '
                           'kalmasından yakınıyor ve eleme sürecini tamamen değiştirmek istiyor.',
                  'soru': 'Bölüm sonu cümlesine göre en makul yorum hangisi?',
                  'secenekler': ['Eleme süreci tamamen işe yaramıyor, hemen kaldırılmalı',
                                 'Yıldız adaylar işe girince bilerek daha az çalışıyor',
                                 'Beklentinin altında kalan adaylar baştan beri yetersiz insanlardı',
                                 'Süreç iyi ama mükemmel değilse en iyilerde gerileme beklenir'],
                  'dogru': 3,
                  'aciklama': '“Eleme sürecimiz iyi ama mükemmel değil, bu yüzden gerileme beklemeliyiz. En iyi adayların çoğu zaman '
                              'beklentilerimizi karşılamamasına şaşırmamalıyız.”'}],
  'sorular': [{'soru': 'Uçuş eğitmeninin itirazı neydi?',
               'secenekler': ['Ödülün de cezanın da pilotlar üzerinde hiçbir etkisi olmadığı',
                              'Güvercin ve sıçan deneylerinin tamamen yanlış yorumlandığı',
                              'Pilot adaylarının yalnızca para ödülüyle motive olduğu',
                              'Övgü sonrası kötüleşme, azar sonrası iyileşme gördüğü'],
               'dogru': 3,
               'aciklama': 'Eğitmen, övdüğü adayların sonraki denemede genellikle kötüleştiğini, bağırdıklarının ise iyileştiğini söyledi; '
                           'bundan cezanın daha etkili olduğu sonucunu çıkardı.',
               'zorluk': 1},
              {'soru': 'Kahneman eğitmen hakkında ne dedi?',
               'secenekler': ['Hem gözleminde hem de çıkarımında tamamen haklıydı',
                              'Gözleminde haklı, çıkarımında tamamen yanılıyordu',
                              'Gözleminde yanılıyor, çıkarımında haklıydı',
                              'Hem gözleminde hem çıkarımında yanılıyordu'],
               'dogru': 1,
               'aciklama': 'Gözlem doğruydu ama gördüğü şey ortalamaya gerilemeydi; ödül ve cezaya nedensel bir yorum yüklemesi yanlıştı.',
               'zorluk': 1},
              {'soru': 'Kahneman eğitmenlere gerilemeyi göstermek için ne yaptı?',
               'secenekler': ['Subaylara sırtları dönük hedefe iki bozuk para attırdı',
                              'Tahtada uzun bir cebir dersi anlattı',
                              'Pilotların uçuş kayıtlarını istatistiksel olarak analiz etti',
                              'Güvercinlerle küçük bir deney düzenledi'],
               'dogru': 0,
               'aciklama': 'Tebeşirle çizilen hedefe sırtları dönük, bakmadan art arda iki para attılar; ilk atışta en iyiler çoğunlukla '
                           'kötüleşti, en kötüler iyileşti.',
               'zorluk': 2},
              {'soru': 'Yazara göre hayatın sunduğu geri bildirim neden “sapkındır”?',
               'secenekler': ['Çünkü insanlar aldıkları övgüyü hiçbir zaman gerçekten hak etmez',
                              'Çünkü geri bildirim her zaman çok geç ve eksik gelir',
                              'Çünkü iyi davranınca istatistiksel olarak “cezalanırız”',
                              'Çünkü insanlar eleştiriye hiçbir koşulda tahammül etmez'],
               'dogru': 2,
               'aciklama': 'Bizi memnun edenlere iyi, etmeyenlere kötü davrandığımız için, gerileme yüzünden iyi davranınca '
                           'cezalandırılır, kötü davranınca ödüllendiriliriz.',
               'zorluk': 2},
              {'soru': 'Kahneman’ın Edge dergisine önerdiği “en sevdiği denklemler” hangileriydi?',
               'secenekler': ['Başarı = çalışma + disiplin; büyük başarı = çok daha fazla çalışma + disiplin',
                              'Başarı = deneyim + bağlantı; büyük başarı = biraz deneyim + çok bağlantı',
                              'Başarı = zekâ × motivasyon; büyük başarı = biraz daha zekâ × çok motivasyon',
                              'Başarı = yetenek + şans; büyük başarı = biraz daha yetenek + çok şans'],
               'dogru': 3,
               'aciklama': 'Başarı = yetenek + şans; büyük başarı = biraz daha fazla yetenek + çok fazla şans.',
               'zorluk': 1},
              {'soru': 'Golf örneğinde ortalama skor 72 iken ilk gün 66 yapan oyuncu hakkında hangi iki çıkarım makuldür?',
               'secenekler': ['Yeteneklidir ve o gün şanslıydı',
                              'Yeteneksizdir ama o gün şanslıydı',
                              'Yeteneklidir ve o gün şanssızdı',
                              'Sadece şanslıydı, yeteneği ortalama'],
               'dogru': 0,
               'aciklama': 'Yetenek ve şans birlikte başarıyı belirlediğine göre ortalama üstü skor, ortalama üstü yetenek + o gün şans '
                           'demektir.',
               'zorluk': 1},
              {'soru': 'İkinci gün skorunu tahmin ederken şans için en iyi tahmin nedir?',
               'secenekler': ['Şansın ortalama olacağı',
                              'İlk günkü şansın aynen devam edeceği',
                              'İlk günkünün tersi olacağı',
                              'Şansın tamamen kötü olacağı'],
               'dogru': 0,
               'aciklama': 'Herhangi bir günün şansını tahmin edemeyeceğimiz için en iyi tahmin ortalama şanstır; bu yüzden tahmin '
                           'ortalamaya doğru geriler.',
               'zorluk': 2},
              {'soru': 'Hangi skor ikinci gün en fazla gerileme beklemeyi gerektirir?',
               'secenekler': ['Ortalamaya en yakın skor',
                              'Ortalamanın biraz üstündeki skor',
                              'En uç (aşırı iyi ya da kötü) skor',
                              'Gerileme miktarı skordan bağımsızdır'],
               'dogru': 2,
               'aciklama': 'Orijinal skor ne kadar uçsa o kadar çok gerileme beklenir, çünkü çok iyi bir skor çok şanslı bir günü '
                           'düşündürür.',
               'zorluk': 2},
              {'soru': 'Oyuncuları ikinci gün skoruna göre sıralayıp ilk güne bakınca ne görülür ve bu neyi gösterir?',
               'secenekler': ['Hiç gerileme görülmez; çünkü gerileme yalnızca zamanda ileriye doğru işler',
                              'Rastgele bir dağılım görülür; demek ki golf tamamen şanstır',
                              'Ters gerileme görülür; demek ki ikinci gün baskı vardır',
                              'Aynı gerileme görülür; demek ki gerilemenin nedensel açıklaması yoktur'],
               'dogru': 3,
               'aciklama': 'Geç olaydan erken olayı tahmin ederken de aynı gerileme görülür; bu, gerilemenin nedensel olmadığını gösterir.',
               'zorluk': 3},
              {'soru': '“Sports Illustrated laneti” için Kahneman’ın daha basit açıklaması nedir?',
               'secenekler': ['Kapağa çıkan sporcunun ünle birlikte aşırı özgüvene kapılıp gevşemesi',
                              'Kapak öncesi sezonun muhtemelen şansla desteklenmiş olması',
                              'Derginin rakiplerin motivasyonunu artırması',
                              'Kapak çekimlerinin antrenman zamanını azaltması'],
               'dogru': 1,
               'aciklama': 'Kapağa çıkmak olağanüstü bir sezon gerektirir; bu muhtemelen şansın dürtmesiyle olmuştur ve şans vefasızdır.',
               'zorluk': 1},
              {'soru': 'Kayakla atlama sunucusunun hatası neydi?',
               'secenekler': ['Gerilemeyi fark edip kanıtsız nedensel hikâye uydurması',
                              'Atlayışların puanlamasını yanlış yapması',
                              'Norveçli ve İsveçli sporcuları karıştırması',
                              'İkinci atlayışın sonucunu doğru tahmin edememesi ve yanılması'],
               'dogru': 0,
               'aciklama': '“Gergin olacak, kötü yapacak”, “rahatlayacak, iyi yapacak” gibi yorumlar gerilemeye uydurulmuş kanıtsız '
                           'nedensel hikâyelerdir.',
               'zorluk': 2},
              {'soru': 'Ortalamaya gerilemeyi kim keşfedip adlandırdı?',
               'secenekler': ['Charles Robert Darwin', 'Sir Francis Galton', 'Papaz Thomas Bayes', 'Howard Wainer ve ekibi'],
               'dogru': 1,
               'aciklama': 'Darwin’in üvey kuzeni Sir Francis Galton 19. yüzyılın sonlarında keşfedip adlandırdı.',
               'zorluk': 1},
              {'soru': 'Galton’un ünlü makalesi hangi yıl yayımlandı?',
               'secenekler': ['1859', '1877', '1886', '1901'],
               'dogru': 2,
               'aciklama': '“Regression towards Mediocrity in Hereditary Stature” 1886’da yayımlandı; tohum çalışmasını ise 9 Şubat '
                           '1877’de Kraliyet Enstitüsü’nde anlatmıştı.',
               'zorluk': 2},
              {'soru': 'Galton’un tohum çalışmasının bulgusu neydi?',
               'secenekler': ['Yavrular ebeveynlerine tam olarak benziyordu',
                              'Tohum boyutunun kuşaktan kuşağa hiç aktarılmadığı görüldü',
                              'Büyük tohumların yavruları daha da büyüyordu',
                              'Yavrular her zaman ebeveynlerinden daha vasattı'],
               'dogru': 3,
               'aciklama': 'Ebeveynler büyükse yavrular onlardan küçük, ebeveynler çok küçükse büyüktü; gerileme ebeveynin ortalamadan '
                           'sapmasıyla orantılıydı.',
               'zorluk': 2},
              {'soru': 'Kilo ve piyano örneğinde ortak faktör hangisidir?',
               'secenekler': ['Dondurma tüketimi', 'Haftalık çalışma saati', 'Yaş', 'Boy'],
               'dogru': 2,
               'aciklama': 'Kilo = yaş + dondurma; piyano = yaş + çalışma. Yaş ortaktır; ortaklık kısmi olduğu için birinden diğeri tahmin '
                           'edilirken gerileme olur.',
               'zorluk': 2},
              {'soru': 'Kitaba göre yetişkin Amerikalı erkeklerde beyan edilen boy ile kilo arasındaki korelasyon kaçtır?',
               'secenekler': ['.20', '.41', '.60', '.80'],
               'dogru': 1,
               'aciklama': 'Korelasyon .41’dir; kadınlar ve çocuklar eklenseydi çok daha yüksek olurdu.',
               'zorluk': 2},
              {'soru': 'SAT puanları ile üniversite not ortalaması arasındaki korelasyon yaklaşık kaçtır?',
               'secenekler': ['.30', '.40', '.60', '.90'],
               'dogru': 2,
               'aciklama': 'Yaklaşık .60; yetenek testleri ile lisansüstü başarı arasında ise çok daha düşüktür.',
               'zorluk': 2},
              {'soru': 'Yetenek testleri ile lisansüstü başarı arasındaki korelasyon neden çok daha düşüktür?',
               'secenekler': ['Lisansüstü dersler daha kolay olduğu için',
                              'Yetenek testleri lisansüstü düzeyde neredeyse hiç uygulanmadığı için',
                              'Bu seçilmiş grupta ölçülen yetenek pek değişmediği için',
                              'Lisansüstü öğrenciler daha az çalıştığı için'],
               'dogru': 2,
               'aciklama': 'Herkesin yeteneği benzerse bu ölçümdeki farkların başarıda büyük rol oynaması olası değildir.',
               'zorluk': 3},
              {'soru': 'Aile geliri ile telefon numarasının son dört hanesi arasındaki korelasyon kaçtır?',
               'secenekler': ['0', '.10', '.40', '1'],
               'dogru': 0,
               'aciklama': 'Hiçbir ortak faktör yoktur; korelasyon 0’dır.',
               'zorluk': 1},
              {'soru': '“Çok zeki kadınlar daha az zeki erkeklerle evlenir” önermesi hangisiyle cebirsel olarak eşdeğerdir?',
               'secenekler': ['“Eşlerin zekâ korelasyonu mükemmel değildir.”',
                              '“Zeki erkekler zeki kadınlardan kaçınır.”',
                              '“Kadınlar ortalamada erkeklerden zekidir.”',
                              '“Zeki kadınlar evliliğe ve aile kurmaya daha az ilgi duyar.”'],
               'dogru': 0,
               'aciklama': 'Eşlerin zekâ korelasyonu mükemmel değilse (ve ortalamalar eşitse) çok zeki kadınların ortalamada daha az zeki '
                           'kocalarla evli olması matematiksel bir kaçınılmazlıktır.',
               'zorluk': 3},
              {'soru': 'David Freedman’a göre bir davada regresyon konusu açılırsa ne olur?',
               'secenekler': ['Jüri konuyu kısa bir açıklamayla kolayca anlar',
                              'Dava istatistik tartışması yüzünden tamamen düşer',
                              'Hâkim davayı istatistik uzmanlarına havale etmek zorunda kalır',
                              'Regresyonu açıklamak zorunda kalan taraf kaybeder'],
               'dogru': 3,
               'aciklama': 'Freedman, regresyonu jüriye anlatmak zorunda kalan tarafın davayı kaybedeceğini söylerdi; zihnimiz sebep '
                           'ister.',
               'zorluk': 1},
              {'soru': 'Yazara göre ortalamaya gerileme hakkında hangisi doğrudur?',
               'secenekler': ['Hem bir açıklaması hem de bir sebebi vardır',
                              'Açıklaması vardır ama sebebi yoktur',
                              'Sebebi vardır ama açıklaması yoktur',
                              'Ne açıklaması ne sebebi vardır'],
               'dogru': 1,
               'aciklama': 'Gerilemenin bir açıklaması vardır (uç sonuçtaki şans) ama nedensel bir sebebi yoktur.',
               'zorluk': 2},
              {'soru': 'Enerji içeceği verilen depresif çocukların iyileşmesi neden içeceğin etkisini kanıtlamaz?',
               'secenekler': ['Çünkü enerji içeceği çocuklar için zararlı bir içecektir',
                              'Çünkü depresyon güvenilir biçimde ölçülemez',
                              'Çünkü çocukların çoğu içeceği aslında hiç içmemiştir',
                              'Çünkü uç gruplar tedavisiz de ortalamaya geriler'],
               'dogru': 3,
               'aciklama': 'Depresif çocuklar uç bir gruptur; ardışık ölçümler arasındaki korelasyon mükemmel olmadığından kendiliğinden '
                           'biraz iyileşirler. Etki için kontrol grubu gerekir.',
               'zorluk': 2},
              {'soru': 'Bazerman’dan uyarlanan mağaza örneğinde 2011 toplam satış ve 2012 hedefi neydi?',
               'secenekler': ['61 milyon $ → 67,1 milyon $',
                              '67,1 milyon $ → 73,8 milyon $',
                              '51 milyon $ → 56,1 milyon $',
                              '61 milyon $ → 71 milyon $'],
               'dogru': 0,
               'aciklama': 'Mağazalar 11, 23, 18 ve 29 milyon $; toplam 61 milyon $. %10 artışla 2012 toplamı 67,1 milyon $.',
               'zorluk': 2}],
  'kartlar': [{'on': 'Ortalamaya gerileme (regression to the mean)',
               'arka': 'Uç bir ölçümün ardından gelen ölçümün ortalamaya daha yakın olması; şansın rol oynadığı her yerde görülür.'},
              {'on': 'Uçuş eğitmeni',
               'arka': 'Övgüden sonra kötüleşme, bağırmadan sonra iyileşme gördü; gözlem doğru, nedensel çıkarım yanlış.'},
              {'on': 'İki bozuk para deneyi',
               'arka': 'Sırtı dönük hedefe iki atış: ilk atışta en iyiler çoğunlukla kötüleşti, en kötüler iyileşti.'},
              {'on': 'Sapkın geri bildirim',
               'arka': 'İyi davranınca istatistiksel olarak cezalandırılır, kötü davranınca ödüllendiriliriz.'},
              {'on': 'En sevilen denklemler', 'arka': 'Başarı = yetenek + şans. Büyük başarı = biraz daha fazla yetenek + çok fazla şans.'},
              {'on': 'Golf: ilk gün 66', 'arka': 'Ortalama 72’yken 66: ortalama üstü yetenek + o gün şanslı. 77: zayıf + kötü gün.'},
              {'on': 'İkinci gün tahmini',
               'arka': 'Yetenek korunur, şans ortalama olur: iyi oyuncu yine iyi ama daha az; kötü oyuncu iyileşir; fark daralır.'},
              {'on': 'Uçluk ve gerileme', 'arka': 'Skor ne kadar uçsa o kadar çok gerileme beklenir.'},
              {'on': 'Zaman okunun tersi',
               'arka': 'İkinci günden ilk günü tahmin ederken de gerileme görülür → gerilemenin nedensel açıklaması yoktur.'},
              {'on': 'Sports Illustrated laneti',
               'arka': 'Kapağa çıkan sporcunun kötüleşmesi: önceki sezon muhtemelen şanslıydı; şans vefasızdır.'},
              {'on': 'Kayakla atlama sunucusu',
               'arka': '“Gergin olacak / rahatlayacak” hikâyeleri gerilemeye uydurulmuş kanıtsız sebeplerdir.'},
              {'on': 'Galton',
               'arka': 'Darwin’in üvey kuzeni; 1886 “Regression towards Mediocrity in Hereditary Stature”; tohum konferansı 9 Şubat 1877, '
                       'Kraliyet Enstitüsü.'},
              {'on': 'Galton’un tohumları',
               'arka': 'Büyük ebeveynin yavrusu daha küçük, küçüğün yavrusu daha büyük; gerileme sapmayla orantılı.'},
              {'on': 'Genel kural', 'arka': 'İki ölçüm arasındaki korelasyon mükemmel değilse ortalamaya gerileme olur.'},
              {'on': 'Kilo ve piyano',
               'arka': 'Kilo = yaş + dondurma; piyano = yaş + çalışma. Jane piyanoda 3., kiloda 27.; Tom kiloda 12.; Barbara piyanoda 85.'},
              {'on': 'Korelasyon katsayısı', 'arka': 'Ortak faktörlerin göreli ağırlığı (0–1). Ebeveyn–çocuk boyu ≈ .50.'},
              {'on': 'Korelasyon örnekleri',
               'arka': 'İngiliz/metrik ölçüm 1; ABD’li erkeklerde boy–kilo .41; SAT–not ort. ≈ .60; gelir–eğitim ≈ .40; gelir–telefon no '
                       '0.'},
              {'on': 'Seçilmiş grupta düşük korelasyon',
               'arka': 'Lisansüstü öğrencilerde yetenek pek değişmediği için yetenek testi–başarı korelasyonu çok daha düşük.'},
              {'on': 'Zeki kadınlar ve eşleri',
               'arka': '“Daha az zeki erkeklerle evlenirler” = “Eşlerin zekâ korelasyonu mükemmel değil.” Cebirsel olarak eşdeğer.'},
              {'on': 'David Freedman', 'arka': 'Davada regresyonu jüriye anlatmak zorunda kalan taraf kaybeder.'},
              {'on': 'Açıklama vs sebep', 'arka': 'Gerilemenin açıklaması var (şans), sebebi yok; zihin ise nedensel güç ister.'},
              {'on': 'Ekonomi yorumcusu', 'arka': '“Bu yıl iyi, çünkü geçen yıl kötüydü” diyen doğruyu söyler ama ekranda uzun kalmaz.'},
              {'on': 'Enerji içeceği manşeti',
               'arka': 'Depresif çocuklar uç grup; içecek, amuda kalkmak ya da kedi kucaklamak olmadan da biraz iyileşirler.'},
              {'on': 'Kontrol grubu',
               'arka': 'Tedavinin etkisi için tedavisiz (tercihen plasebo) grupla karşılaştırma şart; kontrol grubu da gerilemeyle '
                       'iyileşir.'},
              {'on': 'Howard Wainer’ın listesi', 'arka': 'Korelasyonu nedensellikle karıştıran seçkin araştırmacıların uzun listesi.'},
              {'on': 'Bazerman mağaza örneği',
               'arka': '11, 23, 18, 29 milyon $ (toplam 61) → 67,1 milyon $. Zayıflara %10’dan fazla, güçlülere daha az ekle.'},
              {'on': 'Konuşurken: eleştiri',
               'arka': '“Eleştirinin övgüden etkili olduğunu deneyimle öğrendiğini söylüyor; anlamadığı şey, bunun tamamen gerileme '
                       'olduğu.”'},
              {'on': 'Konuşurken: mülakat',
               'arka': '“İkinci mülakatı belki korkudan zayıftı; ama daha olası olan ilkinin alışılmadık derecede iyi olması.”'},
              {'on': 'Konuşurken: eleme',
               'arka': '“Eleme sürecimiz iyi ama mükemmel değil; gerileme beklemeliyiz. En iyi adayların beklentiyi karşılamamasına '
                       'şaşırmayalım.”'}],
  'gorsel_sorular': []},
 {'id': 'dk29',
  'kitap': 'kahneman',
  'bolum': 'Kısım 2 — Sezgisel Yöntemler ve Önyargılar',
  'baslik': 'Sezgisel Tahminleri Evcilleştirmek',
  'alt': 'Gerilemeyen sezgiler, yoğunluk eşleştirmesi ve tahmini ortalamaya doğru düzeltmenin dört adımı',
  'ozet': 'Sezgisel tahminler, dayandıkları kanıt kadar uç olur; kanıtın tahmin gücünü hesaba katmaz ve ortalamaya gerilemeyi yok sayar. '
          'Kahneman Julie örneği ve İsrail ordusundaki subay tahminleriyle bu ikameyi gösteriyor, sonra sezgiyi koruyup ılımlılaştıran '
          'dört adımlı bir düzeltme yöntemi öneriyor. Bölüm, uç tahminlerin ne zaman savunulabileceğini ve Kim ile Jane örneğinde ne kadar '
          'bildiğimizi düşünmenin değerini tartışıyor.',
  'dersler': [{'baslik': 'Hayat tahminlerle dolu: beceriye dayalı ve sezgisel yöntemli sezgiler',
               'metin': 'Hayat bize sürekli tahmin fırsatları sunar: ekonomistler enflasyon ve işsizliği, finansal analistler kârları, '
                        'askerî uzmanlar kayıpları, risk sermayedarları kârlılığı, yayıncılar ve yapımcılar izleyici sayısını, '
                        'müteahhitler projelerin süresini, şefler menüdeki yemeklere talebi, mühendisler bir bina için gereken beton '
                        'miktarını, yangın komutanları yangını söndürmek için gereken araç sayısını tahmin eder. Özel hayatımızda da '
                        'eşimizin bir taşınma önerisine tepkisini ya da yeni bir işe kendi uyumumuzu tahmin ederiz. Mühendislerinki gibi '
                        'bazı tahminler büyük ölçüde başvuru tablolarına, kesin hesaplara ve benzer durumlarda gözlenen sonuçların açık '
                        'analizine dayanır. Diğerleri sezgi ve Sistem 1 içerir; iki ana türü vardır. Bazı sezgiler tekrarlanan deneyimle '
                        'edinilmiş beceri ve uzmanlığa dayanır: Gary Klein’ın “Sources of Power” ve başka eserlerinde anlattığı satranç '
                        'ustalarının, yangın komutanlarının ve doktorların hızlı, otomatik yargıları bunlardandır; tanıdık ipuçları fark '
                        'edildiği için çözüm hızla akla gelir. Öznel olarak bunlardan ayırt edilemeyen diğer sezgiler ise sorulan zor '
                        'sorunun yerine kolay bir soru koyan sezgisel yöntemlerden doğar. Sezgisel yargılar, zayıf kanıtların gerilemeyen '
                        'değerlendirmelerine dayansalar bile yüksek güvenle yapılabilir. Elbette pek çok yargı, özellikle mesleki alanda, '
                        'analiz ile sezginin birleşiminden etkilenir.',
               'noktalar': ['Tahmin örnekleri: enflasyon, kâr, kayıp, izleyici, proje süresi, beton miktarı…',
                            'Bazı tahminler tablo ve hesaba dayanır (mühendisler)',
                            'Beceriye dayalı sezgi: Gary Klein (satranç ustası, yangın komutanı, doktor)',
                            'Sezgisel yöntemli sezgi: zor sorunun yerine kolay soru',
                            'İki tür sezgi öznel olarak ayırt edilemeyebilir'],
               'gorseller': []},
              {'baslik': 'Julie: dört yaşında akıcı okuyan bir kız ve not ortalaması',
               'metin': 'Julie bir devlet üniversitesinde son sınıf öğrencisi. Dört yaşındayken akıcı okuyabiliyordu. Not ortalaması (GPA) '
                        'kaçtır? Amerikan eğitim sistemine aşina insanlar hızla bir sayı söyler; çoğu zaman 3,7 ya da 3,8 civarında. Bu '
                        'nasıl olur? Birkaç Sistem 1 işlemi devreye girer. Önce kanıt (Julie’nin okuması) ile tahmin hedefi (not '
                        'ortalaması) arasında nedensel bir bağ aranır; bağ dolaylı olabilir: erken okumak ve yüksek not ortalaması '
                        'akademik yeteneğin göstergeleridir. Bir bağ şarttır: Julie’nin olta balıkçılığı yarışmasını kazandığına ya da '
                        'lisede halterde başarılı olduğuna dair bir bilgiyi Sistem 2 muhtemelen ilgisiz diye reddederdi. Süreç fiilen '
                        'ikilidir: bilgiyi ilgisiz ya da yanlış diye reddedebiliriz ama kanıttaki daha küçük zayıflıkları ayarlamak Sistem '
                        '1’in yapabileceği bir şey değildir. Sonuç olarak sezgisel tahminler kanıtın gerçek tahmin gücüne neredeyse '
                        'tamamen duyarsızdır. Bağ bulununca WYSIATI devreye girer: çağrışım hafızası eldeki bilgiden mümkün olan en iyi '
                        'hikâyeyi hızla ve otomatik olarak kurar.',
               'noktalar': ['Julie dört yaşında akıcı okuyordu → tahminler 3,7–3,8',
                            'Adım: kanıt ile hedef arasında nedensel bağ aranır',
                            'İlgisiz bilgi (olta balıkçılığı, halter) reddedilir; süreç ikilidir',
                            'Kanıttaki küçük zayıflıklar ayarlanamaz',
                            'Sezgisel tahmin kanıtın tahmin gücüne neredeyse duyarsızdır'],
               'gorseller': []},
              {'baslik': 'Norm, ikame ve yoğunluk eşleştirmesi (intensity matching)',
               'metin': 'Sonra kanıt ilgili bir norma göre değerlendirilir: dört yaşında akıcı okuyan bir çocuk ne kadar erken '
                        'gelişmiştir? Bu başarı hangi göreli sıraya ya da yüzdelik dilime karşılık gelir? Çocuğun karşılaştırıldığı grup '
                        '(referans grup) tam belirtilmez, ama günlük konuşmada da kural budur: üniversiteden mezun olan biri için “oldukça '
                        'zeki” dendiğinde “hangi referans grubunu kastediyorsun?” diye nadiren sorarsınız. Bir sonraki adım ikame ve '
                        'yoğunluk eşleştirmesidir: çocukluktaki bilişsel yeteneğe dair zayıf kanıtın değerlendirmesi, üniversite not '
                        'ortalaması sorusunun cevabı yerine konur. Julie’ye not ortalamasında da erken okumadaki yüzdelik dilimin aynısı '
                        'verilir. Soru cevabın not ortalaması ölçeğinde olmasını istediği için bir yoğunluk eşleştirmesi daha gerekir: '
                        'Julie’nin akademik başarısına dair genel izlenimden, yeteneğine dair kanıta uyan not ortalamasına. Son adım '
                        'çeviridir. Yoğunluk eşleştirmesi, dayandığı kanıt kadar uç tahminler üretir ve insanlar iki çok farklı soruya '
                        'aynı cevabı verir: “Julie erken okumada hangi yüzdelik dilimde?” ve “Julie not ortalamasında hangi yüzdelik '
                        'dilimde?” Yazar bu işlemleri düzenli bir adım dizisi gibi sıraladığını ama çağrışım hafızasında aktivasyonun '
                        'böyle işlemediğini vurgular: kanıt ve soruyla başlayan, kendi üzerine geri beslenen ve sonunda olabildiğince '
                        'tutarlı bir çözüme oturan bir aktivasyon yayılması düşünülmelidir.',
               'noktalar': ['Kanıt bir norma (referans gruba) göre değerlendirilir',
                            'İkame: erken okuma değerlendirmesi not ortalaması cevabı olur',
                            'Yoğunluk eşleştirmesi: aynı yüzdelik dilim iki farklı ölçeğe taşınır',
                            'Sonuç: tahmin kanıt kadar uç',
                            'Gerçekte adım adım değil, yayılan aktivasyonla tutarlı çözüme oturur'],
               'gorseller': []},
              {'baslik': 'Beş sıfat deneyi: tahmin değerlendirmeyle aynı çıktı',
               'metin': 'Kahneman ve Amos bir deneyde katılımcılardan, bir danışmanın giriş görüşmelerine dayanarak yazdığı iddia edilen '
                        'sekiz üniversite birinci sınıf öğrencisi betimlemesini değerlendirmelerini istedi. Her betimleme beş sıfattan '
                        'oluşuyordu, örneğin: zeki, kendine güvenen, çok okuyan, çalışkan, meraklı. Bazı katılımcılara iki soru soruldu: '
                        'Bu betimleme akademik yetenek açısından sizi ne kadar etkiliyor? Birinci sınıfların betimlemelerinin yüzde kaçı '
                        'sizi daha çok etkilerdi? Bu sorular betimlemeyi, danışmanların öğrenci betimlemelerine dair normunuzla '
                        'karşılaştırmanızı gerektirir; böyle bir normun varlığı bile dikkat çekicidir. Betimlemenin ne kadar coşku '
                        'taşıdığına dair oldukça net bir hissiniz vardır: danışman öğrencinin iyi ama olağanüstü iyi olmadığını düşünüyor; '
                        '“zeki” yerine “parlak, yaratıcı”, “çok okuyan” yerine “bilgin, engin bilgili”, “çalışkan” yerine “tutkulu, '
                        'mükemmeliyetçi” gibi daha güçlü sıfatlara yer var. Hüküm: büyük ihtimalle ilk %15’te ama ilk %3’te değil. Bu tür '
                        'yargılarda, en azından bir kültür içinde, etkileyici bir uzlaşma vardır. Diğer katılımcılara farklı sorular '
                        'soruldu: Öğrencinin alacağı not ortalaması tahmininiz nedir? Birinci sınıfların yüzde kaçı daha yüksek not '
                        'ortalaması alır? İki soru seti arasındaki ince farkı fark etmek için ikinci bir bakış gerekir. İlk set sadece '
                        'kanıtı değerlendirmeyi isterken ikincisi büyük belirsizlik içerir: görüşmeden sonraki yılda ne oldu? Beş sıfattan '
                        'birinci yılın sonundaki gerçek başarı ne kadar isabetle tahmin edilebilir? Danışmanın kendisi bile görüşmeden not '
                        'ortalamasını kusursuz tahmin edebilir miydi? Sonuç kolay özetlenir: yüzdelik yargılar aynıydı. Katılımcılar iki '
                        'soru setini aynıymış gibi ele aldı; tahmin, değerlendirmeyle eşleşti. Yazara göre bu ikamenin rolüne dair belki '
                        'de elimizdeki en iyi kanıttır: insanlardan tahmin istenir, onlar fark etmeden kanıtın değerlendirmesini koyarlar. '
                        'Bu süreç sistematik olarak yanlı tahminler üretmeyi garanti eder; ortalamaya gerilemeyi tamamen yok sayar.',
               'noktalar': ['Beş sıfat: zeki, kendine güvenen, çok okuyan, çalışkan, meraklı',
                            'Değerlendirme: ilk %15’te ama ilk %3’te değil',
                            'Değerlendirme soruları ile not ortalaması tahmin soruları farklı',
                            'Sonuç: yüzdelik yargılar aynıydı → tahmin = değerlendirme',
                            'İkamenin en iyi kanıtı; gerileme tamamen yok sayılır'],
               'gorseller': []},
              {'baslik': 'İsrail ordusunda subay tahminleri: A ve B oranları aynı',
               'metin': 'Kahneman askerlik hizmeti sırasında, adayları bir dizi görüşme ve saha testine dayanarak subay eğitimine seçen '
                        'bir birimde bir süre görev yaptı. Başarılı tahminin ölçütü adayın subay okulundaki final notuydu. Puanların '
                        'geçerliliğinin oldukça zayıf olduğu biliniyordu (yazar bunu sonraki bir bölümde anlatacak). Birim, yazar profesör '
                        'olup Amos’la sezgisel yargı üzerine çalışırken hâlâ vardı; oradaki bağlantılarından bir iyilik istedi: adayları '
                        'değerlendirdikleri olağan not sistemine ek olarak, her adayın subay okulunda alacağı nota dair en iyi '
                        'tahminlerini sordu. Birkaç yüz tahmin topladılar. Tahminleri yapan subayların hepsi okulun harf notu sistemini ve '
                        'A, B vb. notların yaklaşık oranlarını biliyordu. Sonuç çarpıcıydı: tahminlerdeki A ve B’lerin göreli sıklığı, '
                        'okulun final notlarındaki sıklıklarla neredeyse aynıydı. Bu, ikame ve yoğunluk eşleştirmesinin ikna edici bir '
                        'örneğidir. Subaylar iki görevi hiç ayırt edemedi: kendi olağan görevleri olan adayın birimdeki performansını '
                        'değerlendirmek ve yazarın istediği, gelecekteki notun gerçek tahmini. Kendi notlarını okulun ölçeğine yoğunluk '
                        'eşleştirmesiyle çevirmişlerdi. Tahminlerinin (ciddi) belirsizliğini hesaba katmamak onları tamamen gerilemeyen '
                        'tahminlere götürdü.',
               'noktalar': ['Ölçüt: subay okulu final notu; puanların geçerliliği zayıf',
                            'Birkaç yüz not tahmini toplandı',
                            'Tahminlerdeki A/B oranları gerçek not dağılımıyla neredeyse aynı',
                            'Değerlendirme ile tahmin ayırt edilmedi',
                            'Belirsizlik yok sayıldı → tamamen gerilemeyen tahmin'],
               'gorseller': []},
              {'baslik': 'Düzeltmenin dört adımı',
               'metin': 'Julie’nin not ortalamasını tahmin etmenin doğru yolu önceki bölümde tanıtılmıştı. Golf ve kilo–piyano '
                        'örneklerindeki gibi şematik bir formül: okuma yaşı = ortak faktörler + okuma yaşına özgü faktörler = %100; not '
                        'ortalaması = ortak faktörler + not ortalamasına özgü faktörler = %100. Ortak faktörler genetik olarak belirlenen '
                        'yetenek, ailenin akademik ilgiyi destekleme derecesi ve aynı insanları hem erken okuyan çocuklar hem başarılı '
                        'genç yetişkinler yapacak her şeydir. Elbette yalnızca birini etkileyen pek çok faktör vardır: Julie aşırı hırslı '
                        'ebeveynlerce erken okumaya zorlanmış olabilir, notlarını düşüren mutsuz bir aşk yaşamış olabilir, ergenlikte onu '
                        'biraz etkileyen bir kayak kazası geçirmiş olabilir. İki ölçüm arasındaki korelasyon, belirleyicileri arasındaki '
                        'ortak faktörlerin oranına eşittir; yazarın en iyimser tahmini %30 civarıdır. Bununla yansız bir tahmin için '
                        'gereken her şey elimizdedir. Dört basit adım: 1) Ortalama not ortalamasını tahmin et. 2) Kanıta dair izlenimine '
                        'uyan not ortalamasını belirle. 3) Kanıtınla not ortalaması arasındaki korelasyonu tahmin et. 4) Korelasyon .30 '
                        'ise, ortalamadan eşleşen nota olan mesafenin %30’u kadar ilerle. Birinci adım taban çizgisidir: Julie hakkında '
                        'son sınıf öğrencisi olması dışında hiçbir şey bilmeseydiniz tahmin edeceğiniz not (Tom W’de hiçbir şey '
                        'bilinmezken taban oranı vermeye benzer). İkinci adım, kanıt değerlendirmenize uyan sezgisel tahmininizdir. Üçüncü '
                        'adım sizi taban çizgisinden sezginize doğru götürür ama ne kadar ilerleyebileceğiniz korelasyon tahmininize '
                        'bağlıdır. Dördüncü adımda sezginizden etkilenen ama çok daha ılımlı bir tahmine ulaşırsınız. Bu yaklaşım '
                        'geneldir: not ortalaması, bir yatırımın kârı ya da bir şirketin büyümesi gibi nicel bir değişkeni tahmin etmeniz '
                        'gereken her durumda uygulanabilir. Sezginizi temel alır ama onu ılımlılaştırır, ortalamaya doğru geriletir. '
                        'Sezgisel tahmininizin isabetine güvenmek için iyi sebepleriniz varsa, yani kanıt ile tahmin arasında güçlü bir '
                        'korelasyon varsa, düzeltme küçük olur.',
               'noktalar': ['Okuma yaşı ve not ortalaması = ortak faktörler + özgü faktörler',
                            'Korelasyon = ortak faktörlerin oranı; iyimser tahmin %30',
                            '1) Ortalamayı al 2) Sezgisel eşleşen değeri bul 3) Korelasyonu tahmin et',
                            '4) Ortalamadan sezgiye mesafenin korelasyon kadarını (ör. %30) ilerle',
                            'Yatırım kârı, şirket büyümesi gibi her nicel tahminde uygulanabilir'],
               'gorseller': []},
              {'baslik': 'Gerilemeyen tahminler neden yanlıdır?',
               'metin': 'Sezgisel tahminlerin düzeltilmesi gerekir, çünkü gerilemeyen tahminler yanlıdır. Bir turnuvadaki her golfçü için '
                        'ikinci gün skorunun ilk günküyle aynı olacağını tahmin ettiğimi düşünün. Bu tahmin ortalamaya gerilemeye izin '
                        'vermez: ilk gün iyi yapanlar ikinci gün ortalamada daha az iyi yapar, kötü yapanların çoğu iyileşir. Sonunda '
                        'gerçek sonuçlarla karşılaştırıldığında gerilemeyen tahminlerin yanlı olduğu görülür: ilk gün en iyi yapanlar için '
                        'ortalamada fazla iyimser, kötü başlayanlar için fazla kötümser. Tahminler kanıt kadar uçtur. Benzer biçimde '
                        'çocukluk başarılarını ortalamaya geriletmeden üniversite notlarını tahmin etmekte kullanırsanız, erken '
                        'okuyanların akademik sonuçlarından çoğu zaman hayal kırıklığına uğrar, görece geç okumayı öğrenenlerin notlarıyla '
                        'ise hoş biçimde şaşırırsınız. Düzeltilmiş sezgisel tahminler bu yanlılıkları ortadan kaldırır; tahminler (yüksek '
                        'de düşük de) gerçek değeri aşmaya ve altında kalmaya aşağı yukarı eşit ölçüde yatkın olur. Yansız tahminlerde de '
                        'hata yaparsınız, ama hatalar daha küçüktür ve yüksek ya da düşük sonuçlardan birini kayırmaz.',
               'noktalar': ['Golfçünün ikinci gün skorunu ilk günle aynı tahmin etmek yanlıdır',
                            'En iyiler için fazla iyimser, kötüler için fazla kötümser',
                            'Erken okuyanlar hayal kırıklığı, geç okuyanlar hoş sürpriz',
                            'Düzeltilmiş tahmin: aşma ve altında kalma eşit olasılıkta',
                            'Hatalar daha küçük ve yönsüz'],
               'gorseller': []},
              {'baslik': 'Kesikli ve sayısal tahminlerde aynı düzeltme mantığı',
               'metin': 'Tom W, uzmanlık alanı ya da sınavda başarı gibi kesikli sonuçların tahminini, yani bir olaya olasılık atamayı (ya '
                        'da sonuçları olasılığa göre sıralamayı) göstermek için kullanılmıştı; orada taban oranı ihmaline ve bilginin '
                        'kalitesine duyarsızlığa karşı bir yöntem anlatılmıştı. Not ortalaması ya da bir firmanın geliri gibi bir ölçek '
                        'üzerinde ifade edilen tahminlerdeki yanlılıklar da olasılık yargılarındakilere benzer. Düzeltme yöntemleri de '
                        'benzerdir. İkisinde de vaka hakkında hiçbir şey bilmeseydiniz yapacağınız bir taban çizgisi tahmini vardır: '
                        'kategorik durumda taban oranı, sayısal durumda ilgili kategorideki ortalama sonuç. İkisinde de aklınıza gelen '
                        'sayıyı, olasılık ya da not ortalaması fark etmez, ifade eden bir sezgisel tahmin vardır. İkisinde de hedef taban '
                        'çizgisi ile sezgisel cevabınız arasında bir tahmindir. Yararlı kanıt olmayan varsayılan durumda taban çizgisinde '
                        'kalırsınız. Öbür uçta ilk tahmininizde kalırsınız; bu ancak onu destekleyen kanıtı eleştirel biçimde gözden '
                        'geçirdikten sonra hâlâ tamamen eminseniz olur. Çoğu durumda sezgisel yargınız ile gerçek arasındaki korelasyonun '
                        'mükemmel olduğundan şüphe etmek için bir sebep bulur ve iki kutup arasında bir yere varırsınız. Bu yöntem, uygun '
                        'bir istatistiksel analizin muhtemel sonuçlarına bir yaklaşıklıktır; başarılı olursa sizi yansız tahminlere, makul '
                        'olasılık değerlendirmelerine ve sayısal sonuçların ılımlı tahminlerine götürür. İki yöntem de aynı yanlılığa '
                        'yöneliktir: sezgisel tahminler aşırı özgüvenli ve fazla uç olma eğilimindedir.',
               'noktalar': ['Taban çizgisi: kategorikte taban oranı, sayısalda ortalama sonuç',
                            'Sezgisel tahmin: aklına gelen sayı',
                            'Hedef: ikisinin arası; kanıt yoksa taban çizgisi',
                            'Tam güven ancak eleştirel incelemeden sonra hâlâ eminsen',
                            'Ortak yanlılık: aşırı özgüvenli ve fazla uç sezgiler'],
               'gorseller': []},
              {'baslik': 'Düzeltmenin bedeli: “Ben demiştim!” diyememek',
               'metin': 'Sezgisel tahminleri düzeltmek bir Sistem 2 görevidir. İlgili referans kategorisini bulmak, taban çizgisi '
                        'tahminini yapmak ve kanıtın kalitesini değerlendirmek ciddi çaba ister. Bu çaba ancak riskler yüksek olduğunda ve '
                        'hata yapmamaya özellikle istekli olduğunuzda haklı çıkar. Üstelik sezgilerinizi düzeltmek hayatınızı '
                        'zorlaştırabilir. Yansız tahminlerin bir özelliği, nadir ya da uç olayları ancak bilgi çok iyi olduğunda tahmin '
                        'etmeye izin vermesidir. Tahminlerinizin orta düzeyde geçerli olmasını bekliyorsanız, nadir ya da ortalamadan uzak '
                        'bir sonucu asla tahmin etmezsiniz. Tahminleriniz yansızsa, uç bir vakayı doğru bilmenin tatmin edici deneyimini '
                        'hiç yaşamazsınız. Hukuk fakültesindeki en iyi öğrenciniz Yüksek Mahkeme yargıcı olduğunda ya da çok umut verici '
                        'bulduğunuz bir girişim büyük bir ticari başarıya dönüştüğünde “Ben demiştim!” diyemezsiniz. Kanıtın sınırları göz '
                        'önüne alındığında, olağanüstü bir lise öğrencisinin Princeton’da tamamen A alan bir öğrenci olacağını asla tahmin '
                        'etmezsiniz. Aynı sebeple bir risk sermayedarına erken aşamadaki bir girişimin başarı olasılığının “çok yüksek” '
                        'olduğu asla söylenmez.',
               'noktalar': ['Düzeltme bir Sistem 2 işidir; risk yüksekse çabaya değer',
                            'Yansız tahmin uç olayı ancak çok iyi bilgiyle öngörür',
                            '“Ben demiştim!” tatminini yaşayamazsın',
                            'Örnekler: Yüksek Mahkeme yargıcı, büyük başarılı girişim, Princeton’da tam A',
                            'Risk sermayedarına “başarı olasılığı çok yüksek” denmez'],
               'gorseller': []},
              {'baslik': 'Uç tahminlerin savunusu: hataların bedeli eşit değilse',
               'metin': 'Tahminleri ılımlılaştırma ilkesine itirazlar ciddiye alınmalıdır, çünkü yanlılığın olmaması her zaman en önemli '
                        'şey değildir. Yansız tahmin tercihi, bütün tahmin hataları yönünden bağımsız olarak eşit sayıldığında haklıdır. '
                        'Ama bir hata türünün diğerinden çok daha kötü olduğu durumlar vardır. Bir risk sermayedarı “bir sonraki büyük '
                        'şeyi” ararken bir sonraki Google’ı ya da Facebook’u kaçırma riski, sonunda batan bir girişime mütevazı bir '
                        'yatırım yapma riskinden çok daha önemlidir. Risk sermayedarının amacı, birçok girişimin şansını abartma pahasına '
                        'bile uç vakaları doğru bilmektir. Büyük krediler veren muhafazakâr bir bankacı için tek bir borçlunun iflas etme '
                        'riski, yükümlülüklerini yerine getirecek birkaç müşteriyi geri çevirme riskinden ağır basabilir. Bu tür '
                        'durumlarda “çok iyi bir fırsat”, “ciddi temerrüt riski” gibi uç ifadeler kullanmanın, dayandıkları bilgi yalnızca '
                        'orta düzeyde geçerli olsa bile sağladığı rahatlık açısından bir haklılığı olabilir. Ama rasyonel bir insan için '
                        'yansız ve ılımlı tahminler sorun olmamalıdır. Rasyonel risk sermayedarı en umut verici girişimlerin bile ancak '
                        'orta düzeyde başarı şansı olduğunu bilir; işini mevcut bahisler arasından en umut verici olanları seçmek olarak '
                        'görür ve yatırım yapacağı girişimin şansı konusunda kendini kandırmaya ihtiyaç duymaz. Benzer biçimde bir '
                        'firmanın gelirini tahmin eden rasyonel insanlar tek bir sayıya bağlı kalmaz, en olası sonucun etrafındaki '
                        'belirsizlik aralığını düşünür. Rasyonel biri, başarının ödülü yeterince büyükse, büyük ihtimalle başarısız olacak '
                        'bir işe de, şansı konusunda kendini kandırmadan büyük para yatırabilir. Ama hepimiz rasyonel değiliz; bazılarımız '
                        'felç olmamak için çarpıtılmış tahminlerin güvenine ihtiyaç duyabilir. Uç tahminleri kabul ederek kendinizi '
                        'kandırmayı seçerseniz, bu kendinize düşkünlüğünüzün farkında kalmanız iyi olur.',
               'noktalar': ['Yansızlık, hatalar eşit bedelliyse en önemlidir',
                            'Risk sermayedarı: bir sonraki Google/Facebook’u kaçırmak daha kötü',
                            'Muhafazakâr bankacı: tek iflas, birkaç iyi müşteriyi kaçırmaktan ağır',
                            'Rasyonel kişi: belirsizlik aralığını düşünür, ödül büyükse riskli bahse girer',
                            'Kendini kandırmayı seçersen bunun farkında ol'],
               'gorseller': []},
              {'baslik': 'Kim mi Jane mi? Ne kadar bildiğini düşünmek',
               'metin': 'Yazara göre düzeltme yöntemlerinin belki de en değerli katkısı, sizi ne kadar bildiğinizi düşünmeye zorlamasıdır. '
                        'Akademiden bir örnek ama benzerleri her alanda: bir bölüm genç bir profesör işe alacak ve bilimsel üretkenlik '
                        'beklentisi en iyi olanı seçmek istiyor. Komisyon seçimi iki adaya indirdi. Kim lisansüstünü yeni bitirdi; '
                        'referansları muhteşem, parlak bir konuşma yaptı ve görüşmelerde herkesi etkiledi; kayda değer bir bilimsel '
                        'üretkenlik geçmişi yok. Jane son üç yıldır doktora sonrası araştırmacı; çok üretken, araştırma kaydı mükemmel, '
                        'ama konuşması ve görüşmeleri Kim’inkiler kadar parlak değildi. Sezgisel seçim Kim’den yanadır, çünkü daha güçlü '
                        'izlenim bıraktı ve WYSIATI. Ama Kim hakkında Jane’e göre çok daha az bilgi olduğu da bir gerçektir. Küçük sayılar '
                        'yasasına geri döndük: Kim’den Jane’e göre daha küçük bir bilgi örneklemi var ve küçük örneklemlerde uç sonuçlar '
                        'çok daha olasıdır. Küçük örneklemlerin sonuçlarında daha çok şans vardır; bu yüzden Kim’in gelecekteki '
                        'performansına dair tahmininizi ortalamaya doğru daha derin geriletmelisiniz. Kim’in Jane’den daha çok '
                        'gerileyeceğini hesaba katınca, daha az etkilendiğiniz Jane’i seçebilirsiniz. Yazar akademik seçimlerde Jane’e oy '
                        'vereceğini, ama Kim’in daha umut verici olduğu sezgisel izlenimini yenmenin bir mücadele olacağını söylüyor; '
                        'sezgileri izlemek daha doğal ve bir şekilde daha hoştur. Benzer bir sorun, farklı pazarlarda faaliyet gösteren '
                        'iki girişim arasında seçim yapan bir risk sermayedarı için de geçerlidir: birinin ürününe talep oldukça isabetli '
                        'tahmin edilebilir; diğeri daha heyecan verici ve sezgisel olarak daha umut vericidir ama beklentileri daha '
                        'belirsizdir. Belirsizlik hesaba katıldığında ikincisinin hâlâ üstün olup olmadığı dikkatle düşünülmeyi hak eder.',
               'noktalar': ['Kim: parlak referans ve konuşma, kayıt yok',
                            'Jane: üç yıllık üretken araştırma kaydı, daha sönük konuşma',
                            'Kim hakkında daha az bilgi = daha küçük örneklem = daha çok şans',
                            'Kim’in tahminini daha derin gerilet → Jane seçilebilir',
                            'Risk sermayesi: tahmin edilebilir talep vs heyecanlı ama belirsiz girişim'],
               'gorseller': []},
              {'baslik': 'Gerilemenin iki sistemli görünümü ve “Sezgisel tahminler üzerine konuşurken”',
               'metin': 'Uç tahminler ve zayıf kanıttan nadir olayları tahmin etme isteği Sistem 1’in görünümleridir. Çağrışım makinesinin '
                        'tahminlerin uçluğunu, dayandıkları kanıtın algılanan uçluğuna eşlemesi doğaldır; ikame böyle çalışır. Sistem 1’in '
                        'aşırı özgüvenli yargılar üretmesi de doğaldır, çünkü güven, eldeki kanıttan anlatabileceğiniz en iyi hikâyenin '
                        'tutarlılığıyla belirlenir. Yazarın uyarısı: sezgileriniz size fazla uç tahminler verecek ve onlara çok fazla '
                        'inanmaya meyilli olacaksınız. Gerileme Sistem 2 için de bir sorundur. Ortalamaya gerileme fikri yabancıdır, '
                        'anlatması ve kavraması zordur; Galton anlayana kadar çok zorlandı, pek çok istatistik hocası bu konunun işlendiği '
                        'dersten çekinir, öğrencileri de çoğu zaman bu kritik kavramı belirsiz biçimde anlar. Sistem 2’nin özel eğitim '
                        'gerektirdiği bir durumdur. Tahminleri kanıta eşlemek yalnızca sezgisel yaptığımız bir şey değildir; makul de '
                        'görünür. Gerilemeyi deneyimden öğrenemeyiz; fark edildiğinde bile, uçuş eğitmenleri hikâyesindeki gibi neredeyse '
                        'her zaman yanlış olan nedensel bir yorum yüklenir. Bölüm sonu cümleleri: o girişim olağanüstü bir kavram kanıtı '
                        'ortaya koydu ama gelecekte o kadar iyi yapmalarını beklememeliyiz, pazardan hâlâ çok uzaklar ve gerilemeye çok '
                        'yer var; sezgisel tahminimiz çok olumlu ama muhtemelen fazla yüksek, kanıtımızın gücünü hesaba katıp tahmini '
                        'ortalamaya doğru geriletelim; en iyi tahmin başarısız olacağı olsa bile yatırım iyi bir fikir olabilir, ama '
                        'gerçekten bir sonraki Google olduğuna inandığımızı söylemeyelim; o markanın bir yorumunu okudum ve mükemmeldi, '
                        'ama bu bir tesadüf olabilir, sadece çok sayıda yorumu olan markaları değerlendirip en iyi görüneni seçelim.',
               'noktalar': ['Uç tahmin ve zayıf kanıttan nadir olay tahmini = Sistem 1',
                            'Güven, hikâyenin tutarlılığından gelir → aşırı özgüven',
                            'Gerileme Sistem 2 için de yabancı; özel eğitim ister',
                            'Gerileme deneyimden öğrenilmez; nedensel yorum yüklenir',
                            '“Kavram kanıtı harika ama gerilemeye çok yer var”',
                            '“Tek yorum tesadüf olabilir; çok yorumu olan markalara bak”'],
               'gorseller': []}],
  'puf': ['Bir şirketin gelir ya da kâr büyümesini tahmin ederken önce sektör ortalamasını yaz, sonra sezgisel tahminini; ikisi arasında '
          'kanıtının gücü kadar ilerle.',
          'Kanıtının tahmin gücünü (korelasyonu) dürüstçe tahmin et; %30 gibi düşük bir değer, ortalamadan çok az uzaklaşman gerektiği '
          'anlamına gelir.',
          'Muhteşem bir pilot proje ya da kavram kanıtından sonra tam ölçekli sonuçların daha sıradan olmasını bekle; gerilemeye yer '
          'bırak.',
          'Tek bir parlak mülakat ya da sunum, uzun ve sağlam bir geçmiş performanstan daha az bilgi taşır; adayları bilgi miktarına göre '
          'de tart.',
          'Az bilgi olan seçeneklerin tahminini daha çok ortalamaya çek; küçük örneklem uç izlenim üretir.',
          'Tahmini tek bir sayı olarak değil, en olası değer etrafında bir belirsizlik aralığı olarak düşün.',
          'Ödülü çok büyük olan riskli bir yatırıma girebilirsin; ama başarı olasılığı konusunda kendini kandırma.',
          'Hataların bedeli asimetrikse (bir sonraki büyük fırsatı kaçırmak ya da tek bir büyük iflas) bunu açıkça yaz; uç dili sadece '
          'rahatlamak için kullanma.',
          'Bir değerlendirme puanını (mülakat, not, rating) doğrudan geleceğe çevirme; değerlendirme ile tahmin farklı sorulardır.',
          'Çevrimiçi alışverişte tek bir mükemmel yoruma değil, çok sayıda yorumu olan ürünlerin ortalamasına bak.',
          'Önemli tahminlerde dört adımı yazılı uygula: ortalama, sezgisel değer, korelasyon, ortalamadan sezgiye kısmi ilerleme.',
          '“Ben demiştim” diyememeyi kabul et; yansız tahmin seni nadiren uç bir başarıyı doğru bilen kişi yapar ama ortalamada daha az '
          'yanılırsın.'],
  'senaryolar': [{'durum': 'Bir girişim, pilot bölgede müthiş bir kavram kanıtı sundu: ilk üç ayda hedefin üç katı kullanıcı. Yatırım '
                           'komitesinden biri “Ülke çapında da aynı performansı gösterirler” diyor.',
                  'soru': 'Bölüm sonundaki cümleye en uygun tutum hangisi?',
                  'secenekler': ['Pilot sonuçlarını hiç değiştirmeden ülke geneline yansıtmak gerekir',
                                 'Pilot başarılı olduğuna göre tahmini daha da yükseltmeli',
                                 'Gerilemeye çok yer var; beklentiyi ılımlılaştırmak gerekir',
                                 'Pilot başarısı tamamen şanstır, hiç dikkate alınmamalı'],
                  'dogru': 2,
                  'aciklama': '“O girişim olağanüstü bir kavram kanıtı ortaya koydu ama gelecekte o kadar iyi yapmalarını beklememeliyiz; '
                              'pazardan hâlâ çok uzaklar ve gerilemeye çok yer var.” Kanıtı tamamen yok saymak da yanlıştır.'},
                 {'durum': 'Bir analist, bir şirketin önümüzdeki yıl kâr büyümesini tahmin ediyor. Sektör ortalaması %5. Yönetimin çok '
                           'heyecanlı sunumu analistin aklına %25 getiriyor. Analist, sunum izlenimleri ile gerçek büyüme arasındaki '
                           'korelasyonu yaklaşık .30 görüyor.',
                  'soru': 'Kahneman’ın dört adımlı yöntemine göre tahmin yaklaşık kaç olmalı?',
                  'secenekler': ['%25', '%15', '%11', '%5'],
                  'dogru': 2,
                  'aciklama': 'Ortalamadan (%5) sezgisel değere (%25) mesafe 20 puan; korelasyon .30 olduğu için bu mesafenin %30’u (6 '
                              'puan) kadar ilerlenir: %5 + 6 = %11.'},
                 {'durum': 'Bir bölüm iki aday arasında seçim yapıyor: Ali, parlak bir sunum yaptı ve referansları muhteşem ama iş geçmişi '
                           'yok; Zeynep beş yıldır düzenli olarak hedeflerini aşmış ama sunumu sönüktü.',
                  'soru': 'Kim ve Jane örneğine göre hangi düşünce daha isabetli?',
                  'secenekler': ['Ali hakkında az bilgi var; tahmini daha çok gerilet',
                                 'Ali daha güçlü izlenim bıraktığı için kesinlikle daha iyidir',
                                 'İkisi hakkındaki bilgi miktarı aynı olduğu için fark yoktur',
                                 'Sunum performansı her zaman iş performansının en iyi göstergesidir'],
                  'dogru': 0,
                  'aciklama': 'Kim (burada Ali) hakkında daha küçük bir bilgi örneklemi var; küçük örneklemlerde uç sonuçlar ve şans daha '
                              'çoktur. Tahmini daha derin geriletince daha az etkilendiğiniz aday seçilebilir.'},
                 {'durum': 'Bir İK uzmanı, adayların değerlendirme merkezinde aldığı puanların dağılımını birebir kopyalayarak, “ilk yıl '
                           'performans notları da aynı dağılımda olacak” diye rapor hazırlıyor.',
                  'soru': 'Bu yaklaşım bölümdeki hangi örnekle aynı hatayı içerir?',
                  'secenekler': ['Gary Klein’ın deneyimli yangın komutanları',
                                 'Muhafazakâr bankacının temkinli kredi kararı',
                                 'Risk sermayedarının yeni Google arayışı',
                                 'Ordudaki subay okulu not tahminleri'],
                  'dogru': 3,
                  'aciklama': 'Subaylar kendi değerlendirme notlarını okulun ölçeğine yoğunluk eşleştirmesiyle çevirdi; tahminlerdeki A/B '
                              'oranları gerçek notlarla neredeyse aynıydı. Belirsizlik yok sayıldığı için tahminler tamamen '
                              'gerilemeyendi.'},
                 {'durum': 'Bir risk sermayesi fonu, başarı olasılığı düşük ama başarırsa getirisi devasa olabilecek bir girişime yatırım '
                           'yapmayı düşünüyor. Ortaklardan biri “Yatırım yapacaksak bunun bir sonraki dev şirket olacağına inanmamız '
                           'lazım” diyor.',
                  'soru': 'Bölüme göre rasyonel bir yatırımcı nasıl düşünür?',
                  'secenekler': ['Ödül yeterince büyükse kendini kandırmadan riskli bahse girilebilir',
                                 'Yatırım için başarının çok yüksek olasılıklı olduğuna inanmak şarttır',
                                 'Başarı olasılığı düşükse kesinlikle yatırım yapılmamalıdır',
                                 'Sadece talebi kesin bilinen girişimlere yatırım yapılmalıdır'],
                  'dogru': 0,
                  'aciklama': 'Rasyonel biri, ödül yeterince büyükse büyük ihtimalle başarısız olacak bir işe de, şansı konusunda kendini '
                              'kandırmadan yatırım yapabilir. Bölüm sonu cümlesi: “Yatırım iyi bir fikir olabilir ama bir sonraki Google '
                              'olduğuna inandığımızı söylemeyelim.”'},
                 {'durum': 'Bir arkadaşın yeni bir kahve makinesi markası için tek bir mükemmel yorum okuyup hemen o markayı almak '
                           'istiyor; diğer markaların yüzlerce yorumu var.',
                  'soru': 'Bölüm sonundaki cümleye göre ne önerirsin?',
                  'secenekler': ['Tek mükemmel yorum, markanın en iyisi olduğunu kanıtlar',
                                 'Yorumlar hiçbir bilgi vermez, bu yüzden rastgele bir marka seçilmeli',
                                 'En pahalı markayı seçmek her zaman en güvenli yoldur',
                                 'Tek yorum tesadüf olabilir; çok yorumlu markalar arasından seç'],
                  'dogru': 3,
                  'aciklama': '“Bir yorum okudum ve mükemmeldi; ama bu bir tesadüf olabilir. Sadece çok sayıda yorumu olan markaları '
                              'değerlendirip en iyi görüneni seçelim.” Küçük örneklem uç sonuç üretir.'},
                 {'durum': 'Bir banka kredi komitesinde, orta düzeyde güvenilir verilere rağmen bir müşteri için “ciddi temerrüt riski” '
                           'ifadesi kullanılıyor ve kredi reddediliyor.',
                  'soru': 'Kahneman’a göre böyle uç bir dilin ne zaman haklılığı olabilir?',
                  'secenekler': ['Hiçbir zaman; uç dil her koşulda yanıltıcı ve yanlıştır',
                                 'Hata türlerinden biri diğerinden çok daha pahalıysa',
                                 'Sadece eldeki veriler tamamen kesin olduğunda',
                                 'Müşteri komiteye karşı kaba davrandığında'],
                  'dogru': 1,
                  'aciklama': 'Muhafazakâr bir bankacı için tek bir iflas, birkaç iyi müşteriyi kaçırmaktan ağır basabilir. Hata bedelleri '
                              'asimetrikse uç ifadelerin sağladığı rahatlığın bir haklılığı olabilir.'},
                 {'durum': 'Bir öğretmen, dört yaşında okumayı söken bir öğrencinin üniversitede de kesinlikle en üst dilimde olacağını '
                           'söylüyor; geç okuyan bir öğrenci için ise düşük not bekliyor.',
                  'soru': 'Gerilemeyen bu tahminlerin sonunda ne olması beklenir?',
                  'secenekler': ['Her iki tahmin de büyük olasılıkla tam isabet eder',
                                 'Erken okuyan için hayal kırıklığı, geç okuyan için hoş sürpriz',
                                 'Erken okuyan beklenenden de iyi, geç okuyan ise daha da kötü olur',
                                 'Okuma yaşı ile notlar arasında hiçbir ilişki yoktur'],
                  'dogru': 1,
                  'aciklama': 'Gerilemeyen tahminler kanıt kadar uçtur; erken okuyanların akademik sonuçlarından çoğu zaman hayal '
                              'kırıklığına uğranır, geç okuyanların notları ise hoş sürpriz olur.'}],
  'sorular': [{'soru': 'Gary Klein’ın anlattığı satranç ustası, yangın komutanı ve doktor yargıları hangi tür sezgiye örnektir?',
               'secenekler': ['Tekrarlanan deneyimle edinilmiş beceriye dayalı sezgi',
                              'Zor sorunun yerine kolayını koyan sezgisel yöntemli sezgi',
                              'Kanıtı ölçeğe taşıyan yoğunluk eşleştirmesine dayanan sezgi',
                              'Tamamen rastgele tahmine dayanan sezgi'],
               'dogru': 0,
               'aciklama': 'Tanıdık ipuçları fark edildiği için çözüm hızla akla gelir; bu, beceri ve uzmanlığa dayalı sezgidir.',
               'zorluk': 1},
              {'soru': 'Julie örneğinde insanların not ortalaması tahmini genellikle hangi civardadır?',
               'secenekler': ['2,5–2,8', '3,0–3,2', '3,7–3,8', '4,0 (tam not)'],
               'dogru': 2,
               'aciklama': 'Amerikan eğitim sistemine aşina olanlar hızla 3,7 ya da 3,8 civarında bir sayı söyler.',
               'zorluk': 1},
              {'soru': 'Julie’nin olta balıkçılığı yarışması kazandığı bilgisi verilseydi ne olurdu?',
               'secenekler': ['Not tahmini ciddi biçimde ve hemen yükselirdi',
                              'Tahminler tamamen rastgele dağılırdı',
                              'Tahmin kendiliğinden ortalamaya doğru gerilerdi',
                              'Sistem 2 muhtemelen ilgisiz diye reddederdi'],
               'dogru': 3,
               'aciklama': 'Bir nedensel bağ gerekir; olta balıkçılığı ya da halter gibi ilgisiz bilgiler reddedilir.',
               'zorluk': 2},
              {'soru': 'Kitaba göre Sistem 1 kanıttaki zayıflıkları nasıl işler?',
               'secenekler': ['Her zayıflığı ince ayarla tam olarak ve eksiksiz biçimde hesaba katar',
                              'Zayıf kanıtı her zaman tamamen göz ardı eder',
                              'Bilgiyi ya reddeder ya kabul eder; küçük zayıflıkları ayarlayamaz',
                              'Zayıf kanıtı güçlü kanıttan daha çok ağırlıklandırır'],
               'dogru': 2,
               'aciklama': 'Süreç fiilen ikilidir: bilgiyi ilgisiz ya da yanlış diye reddedebiliriz ama küçük zayıflıkları ayarlamak '
                           'Sistem 1’in işi değildir; bu yüzden sezgisel tahmin kanıtın gücüne duyarsızdır.',
               'zorluk': 2},
              {'soru': 'Yoğunluk eşleştirmesi tahminleri nasıl etkiler?',
               'secenekler': ['Tahminleri dayandıkları kanıt kadar uç yapar',
                              'Tahminleri sistematik biçimde ortalamaya doğru çeker',
                              'Tahminleri tamamen rastgele hâle getirir',
                              'Tahminleri her zaman aşağı doğru saptırır'],
               'dogru': 0,
               'aciklama': 'Yoğunluk eşleştirmesi kanıttaki yüzdelik dilimi tahmine aynen taşır; tahmin kanıt kadar uç olur.',
               'zorluk': 2},
              {'soru': 'Beş sıfat deneyindeki örnek betimlemede hangi sıfatlar vardı?',
               'secenekler': ['Parlak, yaratıcı, bilgin, tutkulu, mükemmeliyetçi',
                              'Sakin, düzenli, dikkatli, sabırlı, son derece alçakgönüllü',
                              'Zeki, kendine güvenen, çok okuyan, çalışkan, meraklı',
                              'Sosyal, esprili, enerjik, cömert, açık sözlü'],
               'dogru': 2,
               'aciklama': 'Örnek: zeki, kendine güvenen, çok okuyan, çalışkan, meraklı. Parlak, yaratıcı, bilgin gibi sıfatlar '
                           'betimlemede olmayan “daha güçlü” alternatiflerdir.',
               'zorluk': 2},
              {'soru': 'Örnek betimleme için katılımcıların ortak değerlendirmesi neydi?',
               'secenekler': ['İlk %3’te ama ilk %1’de değil',
                              'Ortalamanın altında, son %30’da',
                              'Ortalama düzeyde, %50 civarında',
                              'İlk %15’te ama ilk %3’te değil'],
               'dogru': 3,
               'aciklama': 'Danışman öğrencinin iyi ama olağanüstü iyi olmadığını düşünüyor: büyük ihtimalle ilk %15’te ama ilk %3’te '
                           'değil.',
               'zorluk': 2},
              {'soru': 'Beş sıfat deneyinin temel sonucu neydi?',
               'secenekler': ['Tahmin yargıları değerlendirme yargılarından daha ılımlıydı',
                              'Değerlendirme ve tahmin yüzdelikleri aynıydı',
                              'Katılımcılar not ortalaması tahmin etmeyi reddetti',
                              'Tahminler değerlendirmelerden daha uç çıktı'],
               'dogru': 1,
               'aciklama': 'İki soru seti aynıymış gibi ele alındı: tahmin değerlendirmeyle eşleşti. Yazara göre bu, ikamenin en iyi '
                           'kanıtlarından biridir.',
               'zorluk': 2},
              {'soru': 'İsrail ordusundaki birimde subayların not tahminleri hakkında çarpıcı bulgu neydi?',
               'secenekler': ['Tahminlerdeki A ve B oranı gerçek not dağılımıyla neredeyse aynıydı',
                              'Tahminler gerçek notlarla neredeyse mükemmel bir korelasyon gösterdi',
                              'Subayların çoğu böyle bir tahmin yapmayı açıkça reddetti',
                              'Tahminler ortalamaya doğru doğru biçimde gerilemişti'],
               'dogru': 0,
               'aciklama': 'Tahminlerdeki A ve B’lerin göreli sıklığı okulun final notlarıyla neredeyse aynıydı; subaylar değerlendirmeyi '
                           'tahmine yoğunluk eşleştirmesiyle çevirmişti.',
               'zorluk': 2},
              {'soru': 'Subaylar hangi iki görevi ayırt edemedi?',
               'secenekler': ['Fiziksel testler ile zihinsel testlerin sonuçlarını',
                              'Grup görüşmeleri ile bireysel görüşmeleri',
                              'Bugünü değerlendirmek ile geleceği tahmin etmek',
                              'Harf notları ile sayısal not ortalamalarını'],
               'dogru': 2,
               'aciklama': 'Olağan görevleri (adayın birimdeki performansını değerlendirmek) ile yazarın istediği gerçek tahmini '
                           '(gelecekteki not) ayırt etmediler.',
               'zorluk': 2},
              {'soru': 'Kahneman’a göre okuma yaşı ile not ortalaması arasındaki korelasyon için en iyimser tahmin kaçtır?',
               'secenekler': ['%10', '%80', '%50', '%30'],
               'dogru': 3,
               'aciklama': 'Yazarın en iyimser tahmini yaklaşık %30’dur; korelasyon, belirleyiciler arasındaki ortak faktörlerin oranına '
                           'eşittir.',
               'zorluk': 2},
              {'soru': 'Hangisi okuma yaşı ve not ortalaması için “ortak faktör” örneğidir?',
               'secenekler': ['Mutsuz bir aşk ilişkisi',
                              'Ailenin akademik ilgiyi desteklemesi',
                              'Ergenlikteki bir kayak kazası',
                              'Aşırı hırslı ebeveynlerin erken okumaya zorlaması'],
               'dogru': 1,
               'aciklama': 'Genetik yetenek ve ailenin akademik desteği ortaktır; aşk, kaza ve erken okumaya zorlanma yalnızca birini '
                           'etkiler.',
               'zorluk': 2},
              {'soru': 'Düzeltmenin dört adımının doğru sırası hangisidir?',
               'secenekler': ['Ortalama → sezgisel değer → korelasyon → kısmi ilerleme',
                              'Korelasyon → ortalama → sezgisel değer → kısmi ilerleme',
                              'Sezgisel değer → korelasyon → ortalama → kısmi ilerleme',
                              'Ortalama → korelasyon → kısmi ilerleme → en son sezgisel değer'],
               'dogru': 0,
               'aciklama': '1) Ortalamayı tahmin et 2) Kanıta uyan değeri belirle 3) Korelasyonu tahmin et 4) Ortalamadan sezgiye '
                           'mesafenin korelasyon kadarını ilerle.',
               'zorluk': 2},
              {'soru': 'Korelasyon .30 ise dördüncü adımda ne yapılır?',
               'secenekler': ['Sezgisel tahmin aynen kabul edilir',
                              'Ortalamadan eşleşen değere olan mesafenin %70’i kadar ilerlenir',
                              'Ortalamadan eşleşen değere mesafenin %30’u kadar ilerlenir',
                              'Ortalama aynen kabul edilir'],
               'dogru': 2,
               'aciklama': 'Ortalamadan (taban çizgisi) sezgisel değere olan mesafenin %30’u kadar ilerlenir.',
               'zorluk': 1},
              {'soru': 'Gerilemeyen tahminler ilk gün en iyi yapan golfçüler için nasıl bir yanlılık taşır?',
               'secenekler': ['Ortalamada fazla kötümser', 'Rastgele', 'Yansız', 'Ortalamada fazla iyimser'],
               'dogru': 3,
               'aciklama': 'En iyiler için fazla iyimser, kötü başlayanlar için fazla kötümserdir; tahminler kanıt kadar uçtur.',
               'zorluk': 1},
              {'soru': 'Düzeltilmiş (yansız) tahminlerin özelliği nedir?',
               'secenekler': ['Doğru uygulandıklarında hiçbir hata yapmazlar',
                              'Aşma ve altında kalma olasılıkları eşittir',
                              'Her zaman gerçek değerin altında kalırlar',
                              'Uç sonuçları her zaman eksiksiz doğru bilirler'],
               'dogru': 1,
               'aciklama': 'Yansız tahminlerde de hata olur ama hatalar daha küçüktür ve yüksek ya da düşük sonuçlardan birini kayırmaz.',
               'zorluk': 2},
              {'soru': 'Sayısal tahminlerde “taban çizgisi” nedir?',
               'secenekler': ['İlgili kategorideki ortalama sonuç',
                              'Akla ilk gelen sezgisel sayı',
                              'En iyi senaryodaki beklenen sonuç',
                              'Geçen yılın gerçekleşen en yüksek değeri'],
               'dogru': 0,
               'aciklama': 'Kategorik durumda taban oranı, sayısal durumda ilgili kategorideki ortalama sonuçtur.',
               'zorluk': 1},
              {'soru': 'Hangi durumda ilk sezgisel tahminde kalmak doğrudur?',
               'secenekler': ['Tahmin içinize çok iyi ve doğru geldiğinde',
                              'Ekipteki çoğunluk da tam olarak aynı sayıda birleşiyorsa',
                              'Eleştirel incelemeden sonra hâlâ tam eminseniz',
                              'Elinizde hiçbir yararlı kanıt olmadığında'],
               'dogru': 2,
               'aciklama': 'Öbür uçta ilk tahminde kalınır; bu ancak destekleyici kanıtın eleştirel incelemesinden sonra hâlâ tamamen '
                           'eminseniz olur. Kanıt yoksa taban çizgisinde kalınır.',
               'zorluk': 2},
              {'soru': 'Yazara göre yansız tahmin yapmanın “bedeli” nedir?',
               'secenekler': ['Ortalamada çok daha fazla hata yapmak',
                              'Taban oranlarını hiçbir zaman kullanamamak',
                              'Tahmine daha az çaba harcamak zorunda kalmak',
                              '“Ben demiştim!” tatminini hiç yaşayamamak'],
               'dogru': 3,
               'aciklama': 'Yansız tahmin uç olayları ancak çok iyi bilgiyle öngörür; en iyi öğrenciniz Yüksek Mahkeme yargıcı olduğunda '
                           '“Ben demiştim!” diyemezsiniz.',
               'zorluk': 2},
              {'soru': 'Yansız tahmin tercihi hangi koşulda haklıdır?',
               'secenekler': ['Bütün hatalar yönünden bağımsız olarak eşit sayıldığında',
                              'Bir sonraki Google’ı kaçırmak en büyük ve en pahalı risk olduğunda',
                              'Tek bir borçlunun iflası felaket sayıldığında',
                              'Uç bir dil müşteriye ve yöneticiye rahatlık verdiğinde'],
               'dogru': 0,
               'aciklama': 'Hatalar eşit bedelliyse yansızlık en önemlisidir; hata bedelleri asimetrikse (risk sermayesi, muhafazakâr '
                           'bankacı) uç tahminlerin bir haklılığı olabilir.',
               'zorluk': 2},
              {'soru': 'Kim ve Jane örneğinde Kim’in tahmini neden daha derin geriletilmelidir?',
               'secenekler': ['Kim hakkındaki bilgi örneklemi küçük olduğu için',
                              'Kim, Jane’den çok daha genç olduğu için',
                              'Kim’in referans mektupları güvenilmez olduğu için',
                              'Kim’in iş görüşmesindeki konuşması kötü olduğu için'],
               'dogru': 0,
               'aciklama': 'Küçük örneklemlerde uç sonuçlar ve şans daha fazladır (küçük sayılar yasası); Kim hakkında Jane’e göre çok '
                           'daha az bilgi vardır.',
               'zorluk': 2},
              {'soru': 'Kahneman akademik bir seçimde Kim ile Jane arasında kime oy verirdi?',
               'secenekler': ['Kim’e, çünkü görüşmelerde çok daha parlak bir izlenim bıraktı',
                              'Hiçbirine; komisyondan yeni adaylar isterdi',
                              'Jane’e, ama sezgisini yenmek bir mücadele olurdu',
                              'İki aday arasında kura çekmeyi önerirdi'],
               'dogru': 2,
               'aciklama': 'Jane’e oy verirdi, ama Kim’in daha umut verici olduğu sezgisel izlenimini yenmek bir mücadele olurdu.',
               'zorluk': 1},
              {'soru': 'Yazara göre gerileme neden Sistem 2 için de sorundur?',
               'secenekler': ['Çünkü Sistem 2 hesap yapamaz',
                              'Çünkü gerileme yalnızca ve tamamen Sistem 1’in konusudur',
                              'Çünkü Sistem 2 hiçbir zaman devreye girmez',
                              'Çünkü kavram yabancıdır ve deneyimden öğrenilemez'],
               'dogru': 3,
               'aciklama': 'Ortalamaya gerileme fikri yabancıdır, anlatması ve kavraması zordur; özel eğitim gerekir ve fark edildiğinde '
                           'bile yanlış nedensel yorum yüklenir.',
               'zorluk': 2}],
  'kartlar': [{'on': 'İki tür sezgi',
               'arka': 'Beceriye dayalı (Gary Klein: satranç ustası, yangın komutanı, doktor) ve soru ikamesine dayalı sezgisel yöntemli '
                       'sezgi.'},
              {'on': 'Julie örneği', 'arka': 'Dört yaşında akıcı okudu; not ortalaması tahmini 3,7–3,8. Tahmin, kanıt kadar uç.'},
              {'on': 'Nedensel bağ şartı',
               'arka': 'Erken okuma ilgili bulunur; olta balıkçılığı ya da halter ilgisiz diye reddedilir. Süreç ikilidir.'},
              {'on': 'Kanıt gücüne duyarsızlık',
               'arka': 'Sistem 1 küçük zayıflıkları ayarlayamaz; sezgisel tahmin kanıtın gerçek tahmin gücüne neredeyse duyarsızdır.'},
              {'on': 'Referans grup', 'arka': 'Kanıt örtük bir norma göre değerlendirilir (“oldukça zeki” – kime göre?).'},
              {'on': 'Yoğunluk eşleştirmesi (intensity matching)',
               'arka': 'Kanıttaki yüzdelik dilimi tahmine aynen taşımak; erken okuma yüzdeliği = not ortalaması yüzdeliği.'},
              {'on': 'Beş sıfat deneyi',
               'arka': 'Zeki, kendine güvenen, çok okuyan, çalışkan, meraklı → ilk %15 ama ilk %3 değil. Değerlendirme ve tahmin '
                       'yüzdelikleri aynı çıktı.'},
              {'on': 'Tahmin = değerlendirme', 'arka': 'Yazara göre ikamenin en iyi kanıtı; tahminler gerilemeyi tamamen yok sayar.'},
              {'on': 'Subay okulu tahminleri',
               'arka': 'Birkaç yüz tahmin; A ve B oranları gerçek notlarla neredeyse aynı. Değerlendirme, tahmine çevrildi.'},
              {'on': 'Ortak ve özgü faktörler',
               'arka': 'Ortak: genetik yetenek, aile desteği. Özgü: hırslı ebeveyn, mutsuz aşk, kayak kazası.'},
              {'on': 'Korelasyon = ortak faktör oranı', 'arka': 'Okuma yaşı–not ortalaması için yazarın en iyimser tahmini %30.'},
              {'on': 'Düzeltmenin dört adımı',
               'arka': '1) Ortalama 2) Sezgisel eşleşen değer 3) Korelasyon tahmini 4) Ortalamadan sezgiye mesafenin korelasyon kadarını '
                       'ilerle.'},
              {'on': 'Genel uygulama',
               'arka': 'Not ortalaması, yatırım kârı, şirket büyümesi gibi her nicel tahminde; korelasyon güçlüyse düzeltme küçük.'},
              {'on': 'Gerilemeyen tahminin yanlılığı',
               'arka': 'En iyiler için fazla iyimser, kötüler için fazla kötümser; erken okuyan hayal kırıklığı, geç okuyan sürpriz.'},
              {'on': 'Yansız tahmin', 'arka': 'Gerçeği aşma ve altında kalma eşit olasılıkta; hatalar küçük ve yönsüz.'},
              {'on': 'Kesikli ve sayısal düzeltme',
               'arka': 'Taban çizgisi (taban oranı / ortalama) + sezgisel tahmin → arada bir değer. Kanıt yoksa taban çizgisi.'},
              {'on': 'Ortak hedef', 'arka': 'Sezgisel tahminler aşırı özgüvenli ve fazla uçtur; iki yöntem de bunu düzeltir.'},
              {'on': 'Düzeltmenin bedeli',
               'arka': 'Uç vakayı doğru bilip “Ben demiştim!” diyemezsin (Yüksek Mahkeme yargıcı, Princeton’da tam A, dev girişim).'},
              {'on': 'Asimetrik hata bedeli',
               'arka': 'Risk sermayedarı için bir sonraki Google/Facebook’u kaçırmak; muhafazakâr bankacı için tek iflas daha pahalıdır.'},
              {'on': 'Rasyonel yatırımcı',
               'arka': 'En umut verici girişimin de orta düzeyde şansı olduğunu bilir; ödül büyükse kendini kandırmadan riskli bahse '
                       'girer.'},
              {'on': 'Kendine düşkünlük', 'arka': 'Felç olmamak için uç tahminlere sığınıyorsan bunun farkında ol.'},
              {'on': 'Kim ve Jane',
               'arka': 'Kim: parlak izlenim, kayıt yok. Jane: üç yıllık üretken kayıt. Kim hakkında az bilgi → daha derin gerilet; Jane '
                       'seçilebilir.'},
              {'on': 'İki girişim',
               'arka': 'Talebi tahmin edilebilir olan vs heyecanlı ama belirsiz olan; belirsizlik hesaba katılınca üstünlük sorgulanmalı.'},
              {'on': 'İki sistem ve gerileme',
               'arka': 'Uç tahmin Sistem 1’in eseri; gerilemeyi anlamak Sistem 2 için zor ve özel eğitim ister.'},
              {'on': 'Konuşurken: kavram kanıtı',
               'arka': '“Olağanüstü bir kavram kanıtı ama aynı başarıyı beklemeyelim; pazardan uzaklar, gerilemeye çok yer var.”'},
              {'on': 'Konuşurken: tahmini gerilet',
               'arka': '“Sezgisel tahminimiz çok olumlu ama muhtemelen fazla yüksek; kanıtın gücünü hesaba katıp ortalamaya geriletelim.”'},
              {'on': 'Konuşurken: bir sonraki Google',
               'arka': '“En iyi tahmin başarısız olacağı olsa bile yatırım iyi bir fikir olabilir; ama bir sonraki Google olduğuna '
                       'inandığımızı söylemeyelim.”'},
              {'on': 'Konuşurken: tek yorum',
               'arka': '“Tek yorum mükemmeldi ama tesadüf olabilir; çok sayıda yorumu olan markalar arasından en iyisini seçelim.”'}],
  'gorsel_sorular': []}]
