# -*- coding: utf-8 -*-
MODULLER = [{'id': 'ng01',
  'kitap': 'nlp',
  'bolum': 'NLP Göz Hareketleri',
  'baslik': 'Klasik NLP göz erişim modeli',
  'alt': 'Altı göz konumu, kısaltmalar, aynalama kuralı ve kalibrasyon',
  'ozet': "NLP'nin en bilinen fikirlerinden biri, gözlerin baktığı yönün o an hangi duyusal bilgiye eriştiğimizi gösterdiği iddiası. Bu "
          'modülde modelin kökenini, altı konumlu haritayı, Vr/Vc/Ar/Ac/K/Ad kısaltmalarını, karşıdan bakarken sağ-solun neden ters '
          'döndüğünü ve NLP eğitmenlerinin bile neden “her kişide kalibre et” dediğini öğreniyorsun. Haritayı iyi bil; ama bir sonraki '
          'modüllerde bilimin buna ne dediğini de göreceksin.',
  'dersler': [{'baslik': 'Modelin kökeni: Bandler, Grinder ve Dilts',
               'metin': "NLP (Neuro-Linguistic Programming, Nöro-Linguistik Programlama) 1970'lerde Richard Bandler ile John Grinder'ın "
                        'çalışmalarından doğdu. İkilinin “The Structure of Magic” (1975) ve “Frogs into Princes” (1979) kitapları, '
                        "insanların iç deneyimlerini görsel, işitsel ve bedensel kanallar üzerinden düzenlediği fikrini yaydı. 1980'de "
                        'Robert Dilts ve arkadaşları göz hareketlerini bu iç süreçlerle açıkça ilişkilendirdi. Böylece “göz erişim '
                        'ipuçları” (eye accessing cues) dediğimiz model ortaya çıktı: kişinin gözleri belli bir yöne kaydığında, '
                        'belleğinden ya da hayal gücünden belli türde bir bilgiye “eriştiği” varsayıldı. Bu modül modeli olduğu gibi '
                        'öğretir; değerlendirmesini “Bilim ne diyor?” modülüne bırakır.',
               'noktalar': ['Kurucular: Richard Bandler ve John Grinder',
                            'Temel kitaplar: The Structure of Magic (1975), Frogs into Princes (1979)',
                            'Dilts ve ark. (1980): göz hareketleri ↔ erişim ipuçları',
                            'Model adı: göz erişim ipuçları (eye accessing cues)'],
               'gorseller': []},
              {'baslik': 'Kısaltmaların dili: V, A, K, Ad; r ve c',
               'metin': 'Modelin tamamı birkaç harfle yazılır. V görsel (visual), A işitsel (auditory), K kinestetik yani duygu ve beden '
                        'hissi (kinesthetic) demektir. Ad ise iç konuşma, kendi kendine konuşan iç ses için kullanılır (auditory digital). '
                        'Görsel ve işitsel kanalda ayrıca bir ayrım vardır: küçük “r” hatırlanan (remembered), küçük “c” kurgulanan yani o '
                        'an zihinde inşa edilen (constructed) bilgiyi gösterir. Böylece altı etiket çıkar: Vr, Vc, Ar, Ac, K ve Ad. Bu '
                        'etiketleri ezberlemek, hem NLP metinlerini okurken hem de haritayı tartışırken işini çok kolaylaştırır.',
               'noktalar': ['V = görsel, A = işitsel, K = duygu/beden hissi',
                            'Ad = iç ses, iç konuşma',
                            'r = hatırlama (remembered), c = kurgu (constructed)',
                            'Altı etiket: Vr, Vc, Ar, Ac, K, Ad'],
               'gorseller': []},
              {'baslik': 'Yukarı bakışlar: görsel hatırlama ve görsel kurgu',
               'metin': 'Klasik haritada iki üst köşe görsel kanala ayrılmıştır. Sağ elini kullanan, “normal organize olmuş” kabul edilen '
                        'bir kişi için, kişinin kendi açısından sağ üst Vc yani görsel kurgudur: daha önce görmediği bir görüntüyü hayal '
                        'ederken gözlerin buraya kaydığı iddia edilir. Sol üst ise Vr, yani görsel hatırlamadır: gerçekten görmüş olduğu '
                        "bir şeyin resmini zihninde geri çağırırken. Bu yüzden NLP'de “mor benekli bir fil hayal et” sorusu sağ üste, "
                        '“evinin kaç penceresi var?” sorusu sol üste bakış beklentisiyle sorulur. Burada sağ ve sol her zaman bakan '
                        'kişinin kendi sağı ve solu olarak tanımlanır.',
               'noktalar': ['Kişinin sağ üstü = Vc (görsel kurgu, hayal edilen görüntü)',
                            'Kişinin sol üstü = Vr (görsel hatırlama)',
                            'Yön tanımı: bakan kişinin kendi açısından',
                            'Geçerli olduğu iddia edilen grup: sağ elini kullanan “normal organize” kişi'],
               'gorseller': ['harita', 'g_kisi_sag_ust', 'g_kisi_sol_ust']},
              {'baslik': 'Yatay bakışlar: işitsel hatırlama ve işitsel kurgu',
               'metin': 'Haritanın orta hattı, yani gözlerin yana, kulak hizasına kaydığı konumlar işitsel kanala ayrılır. Kişinin kendi '
                        'açısından sağa yatay bakış Ac, yani işitsel kurgudur: hiç duymadığı bir sesi zihninde üretmeye çalışırken. Sola '
                        'yatay bakış ise Ar, işitsel hatırlamadır: tanıdık bir sesi, bir şarkıyı ya da söylenmiş bir cümleyi geri '
                        "çağırırken. NLP'de “bir melodiyi tersten çalsan nasıl duyulur?” Ac için, “sevdiğin bir şarkıyı içinden mırıldan” "
                        'ise Ar için örnek tetikleyici sorudur. Kulak hizası ile işitsel kanal arasındaki bu eşleşme, haritayı akılda '
                        'tutmanın kolay bir yoludur.',
               'noktalar': ['Kişinin sağı (yatay) = Ac (işitsel kurgu)',
                            'Kişinin solu (yatay) = Ar (işitsel hatırlama)',
                            'Orta hat, kulak hizası = işitsel kanal',
                            'Ac sorusu: melodiyi tersten çal; Ar sorusu: şarkıyı içinden mırıldan'],
               'gorseller': ['harita', 'g_kisi_sag', 'g_kisi_sol']},
              {'baslik': 'Aşağı bakışlar: duygu (K) ve iç ses (Ad)',
               'metin': 'Haritanın alt köşeleri görsel ya da işitsel değil, iki farklı iç deneyime ayrılmıştır. Kişinin kendi açısından '
                        "sağ alt K'dir: duygular, beden hisleri, dokunma ve sıcaklık gibi kinestetik deneyimler. Sol alt ise Ad'dir: "
                        'insanın kendi kendine konuştuğu iç ses. Dikkat et, alt köşelerde r/c ayrımı yapılmaz; K ve Ad tek etiket olarak '
                        "kalır. NLP'de “sıcak bir banyonun hissini düşün” sorusu K'yi, “kendine cesaret veren bir cümle söyle” ya da "
                        "“alfabeyi belli bir harften itibaren say” sorusu Ad'yi tetiklemek için kullanılır.",
               'noktalar': ['Kişinin sağ altı = K (duygu, beden hissi)',
                            'Kişinin sol altı = Ad (iç ses, iç konuşma)',
                            'Alt köşelerde hatırlama/kurgu ayrımı yok',
                            'K sorusu: sıcak banyonun hissi; Ad sorusu: kendine bir cümle söyle'],
               'gorseller': ['harita', 'g_kisi_sag_alt', 'g_kisi_sol_alt']},
              {'baslik': 'Aynalama kuralı: karşıdan bakınca sağ ve sol yer değiştirir',
               'metin': 'Modelde en sık yapılan hata yön karışıklığıdır. Harita kişinin kendi açısından tanımlanır; ama sen karşısında '
                        'oturduğun için onun sağı senin solunda görünür. Yani karşındaki kişi kendi sağ üstüne (Vc) baktığında, sen onun '
                        'gözlerinin senin soluna ve yukarı kaydığını görürsün. Bu modüldeki Türkçe harita gözlemcinin gördüğü haliyle '
                        'çizilmiştir: Vc kutusu resmin solunda durur ama altında “kişinin sağ üstü” yazar. Pratik bir çözüm: yorum '
                        'yapmadan önce kendini zihninde karşıdaki kişinin yerine koy ve onun sağını belirle. Şematik yüzlerin dosya '
                        'adlarındaki yönler de hep kişinin kendi açısındandır.',
               'noktalar': ['Harita kişinin kendi açısından tanımlanır',
                            'Karşıdan bakan için sağ ve sol aynalanır',
                            'Kişinin sağı = gözlemcinin solu',
                            'Bu modüldeki harita gözlemcinin gördüğü haliyle çizildi'],
               'gorseller': ['harita']},
              {'baslik': 'Solaklar ve “normal organize” varsayımı',
               'metin': "Klasik harita, NLP'nin “normal organize olmuş” dediği sağ elini kullanan kişi için çizilmiştir. Solak kişilerde "
                        'tarafların ters olabileceği kabul edilir: yani onlarda hatırlama ve kurgu konumları yer değiştirebilir. Bu not '
                        'çok önemlidir, çünkü modelin evrensel bir kural değil, bir grup için önerilmiş genel bir eğilim olduğunu açıkça '
                        'gösterir. Sağ elini kullananların bir kısmı da haritaya uymayabilir. Bu yüzden modeli kullanan biri, '
                        'karşısındakinin el tercihini bilse bile haritayı doğrudan uygulamak yerine kişiyi tek tek gözlemlemek zorundadır.',
               'noktalar': ['Harita sağ elini kullanan “normal organize” kişi için çizildi',
                            'Solaklarda taraflar ters olabilir',
                            'Model evrensel kural değil, genelleme',
                            'El tercihini bilmek bile kişiyi gözlemlemenin yerini tutmaz'],
               'gorseller': []},
              {'baslik': 'Tetikleyici sorular: her konum için örnekler',
               'metin': 'NLP eğitimlerinde kişinin hangi konumu kullandığını görmek için belli tür bilgiyi çağıran sorular sorulur. Vr '
                        'için: “Evinin kaç penceresi var?” ya da “En yakın arkadaşının göz rengi ne?” Vc için: “Mor benekli bir fil hayal '
                        'et.” Ar için: “Sevdiğin bir şarkıyı içinden mırıldan” ya da “Tanıdık bir sesi hatırla.” Ac için: “Bir melodiyi '
                        'tersten çalınca nasıl olur?” K için: “Sıcak bir banyonun hissini düşün.” Ad için: “Kendine cesaret veren bir '
                        'cümle söyle” ya da “Alfabeyi belli bir harften say.” Bu soruların amacı yalan yakalamak değil; kişinin göz '
                        'hareketlerinin hangi tür düşünceyle birlikte geldiğini gözlemlemektir.',
               'noktalar': ['Vr: evin pencere sayısı, birinin göz rengi',
                            'Vc: mor benekli fil',
                            'Ar: şarkıyı içinden mırıldanmak, tanıdık bir ses',
                            'Ac: melodiyi tersten çalmak',
                            'K: sıcak banyonun hissi',
                            'Ad: kendine cesaret cümlesi, alfabeyi bir harften saymak'],
               'gorseller': []},
              {'baslik': "Kalibrasyon: NLP'nin kendi uyarısı",
               'metin': 'NLP eğitmenleri bile bu haritanın bir genelleme olduğunu ve her kişide “kalibre edilmesi” (calibration) '
                        'gerektiğini söyler. Kalibrasyon, önce cevabını bildiğin türde sorular sorup o kişinin gözlerinin her tür bilgi '
                        'için nereye gittiğini gözlemlemek ve kişiye özgü bir harita çıkarmak demektir. Ancak bundan sonra o kişinin göz '
                        "hareketleri hakkında yorum yapmak anlamlıdır. Bu yaklaşım, Chase Hughes'un önerdiği kişiye özgü temel çizgi (Eye "
                        'Home) fikrine yakındır. Yine de şunu baştan bil: haritanın genel eşleşmesi araştırmalarda doğrulanmadı ve göz '
                        'yönünün yalan söylediğini gösterdiği iddiası özellikle desteksiz kaldı.',
               'noktalar': ['Harita bir genelleme; kişiye göre kalibre edilmeli',
                            'Kalibrasyon = bilinen sorularla kişiye özgü harita çıkarmak',
                            "Hughes'un Eye Home (temel çizgi) fikrine benzer",
                            'Genel eşleşme ve göz-yalan iddiası araştırmalarda desteklenmedi'],
               'gorseller': []}],
  'puf': ['Haritayı ezberlerken kendi yüzünden düşün: sağ elini kullanan biri için “sağ = kurgu, sol = hatırlama”, “üst = görsel, orta = '
          'işitsel, alt = his ve iç ses”.',
          'Karşındakinin gözlerini yorumlamadan önce bir saniye dur ve kendini onun yerine koy: onun sağı senin solun.',
          'Alt köşeleri karıştırmamak için: K (his) kişinin sağ altında, Ad (iç ses) sol altında; r/c ayrımı yalnızca üst ve orta hatta '
          'var.',
          'Tetikleyici soruları sohbete doğal biçimde yedir; sınav havası kişiyi gerer ve göz hareketlerini değiştirir.',
          'Solak birinde haritanın ters olabileceğini aklında tut; el tercihini bilmeden kesin yorum yapma.',
          'Haritayı bir başlangıç hipotezi gibi kullan, kural gibi değil: önce kalibre et, sonra yorumla.',
          'Gözlemlerini not al: hangi soru, hangi yön, kaç kez. Tek gözlem bir veri noktasıdır, örüntü değildir.',
          'Biri haritaya uymuyorsa “yalan söylüyor” değil “haritaya uymuyor” diye düşün.',
          'NLP metinlerinde Vr/Vc gibi kısaltmaları gördüğünde r = hatırlama, c = kurgu olduğunu hatırla.',
          'Yalan tespiti için göz yönüne güvenme: bu iddia araştırmalarda desteklenmedi.',
          'Haritayı birine anlatırken mutlaka “kişinin kendi açısından” ifadesini kullan; yön karışıklığının çoğu buradan çıkar.',
          'Pratik için bir arkadaşınla tetikleyici soruları karşılıklı dene ve iki kişinin haritasının ne kadar farklı olabileceğini '
          'kendin gör.'],
  'senaryolar': [{'durum': 'Bir NLP seminerinde eğitmen, sağ elini kullanan bir katılımcıya “evinin kaç penceresi var?” diye soruyor. '
                           'Katılımcının gözleri, karşıdan bakan sana göre sağ üste kayıyor.',
                  'soru': 'Bu gözlemi en doğru nasıl değerlendirirsin?',
                  'secenekler': ['Kişinin sol üstü; harita bunu Vr sayar, ama kalibrasyon şart',
                                 'Kişi kendi sağ üstüne baktı; demek ki pencere sayısını uyduruyor olmalı',
                                 'Gözlemcinin sağı kişinin de sağıdır; bu yüzden bu bakış Vc kabul edilir',
                                 'Kişi yukarı baktığına göre işitsel bir hatırlama yapıyor demektir'],
                  'dogru': 0,
                  'aciklama': 'Karşıdan bakan senin sağın, kişinin kendi soludur. Klasik harita kişinin sol üstünü Vr (görsel hatırlama) '
                              'sayar; bu da pencere sorusunun beklentisiyle uyumlu. Yine de tek bakış kanıt değildir; model kişiye göre '
                              'kalibre edilmelidir.'},
                 {'durum': 'Arkadaşın bir videoda bir politikacının bir soruyu cevaplarken kendi sağ üstüne baktığını görüyor ve “gördün '
                           'mü, Vc, yani uyduruyor!” diyor.',
                  'soru': 'En sağlıklı cevap hangisi?',
                  'secenekler': ['Haklısın, sağ üst bakış yalanın en güvenilir işaretlerinden biridir',
                                 'Vc yalan demek değil; üstelik kişinin temel çizgisini bilmiyoruz',
                                 'Politikacılar eğitimli olduğu için onlarda harita tamamen tersine döner',
                                 'Sağ üst değil sol üst olsaydı kesinlikle doğruyu söylediğini bilirdik'],
                  'dogru': 1,
                  'aciklama': 'Klasik haritada Vc “görsel kurgu” demektir, “yalan” değil. Üstelik göz yönü ile yalan arasındaki ilişki '
                              'araştırmalarda desteklenmedi. Kişinin temel çizgisi ve bağlam bilinmeden sonuç çıkarılamaz.'},
                 {'durum': 'Solak bir arkadaşınla tetikleyici soruları deniyorsun. “Mor benekli bir fil hayal et” dediğinde gözleri kendi '
                           'sol üstüne gidiyor.',
                  'soru': 'Bu durumda en mantıklı yorum hangisi?',
                  'secenekler': ['Fili gerçekten görmüş olmalı, çünkü sol üst her zaman görsel hatırlamadır',
                                 'Bu bakış onun yaratıcı olmadığını kesin olarak gösterir',
                                 'Solaklarda taraflar ters olabilir; onun haritasını çıkarmak gerek',
                                 'Gözleri yanlış yöne gittiği için soruyu anlamamış demektir'],
                  'dogru': 2,
                  'aciklama': 'Klasik harita sağ elini kullananlar için çizildi; solaklarda taraflar ters olabilir. Tek gözleme dayanmak '
                              'yerine kişiye özgü kalibrasyon yapılmalı.'},
                 {'durum': 'Bir kursta “iç ses” konumunu göstermek isteyen eğitmen sana hangi soruyu sorması gerektiğini danışıyor.',
                  'soru': 'Klasik NLP örneklerine göre en uygun tetikleyici soru hangisi?',
                  'secenekler': ['“Bir melodiyi tersten çalınca nasıl duyulur?”',
                                 '“Evinin kaç penceresi var?”',
                                 '“Sıcak bir banyonun hissini düşün.”',
                                 '“Kendine cesaret veren bir cümle söyle.”'],
                  'dogru': 3,
                  'aciklama': 'Ad (iç ses) için verilen örnekler kendine bir cümle söylemek ya da alfabeyi belli bir harften saymaktır. '
                              'Melodi sorusu Ac, pencere Vr, sıcak banyo K içindir.'},
                 {'durum': 'Bir tanıdığın, NLP haritasını öğrendikten sonra iş görüşmelerinde adayların göz yönüne bakıp “yalancı” listesi '
                           'tutmaya başladığını anlatıyor.',
                  'soru': 'Ona en yerinde öneri hangisi?',
                  'secenekler': ['Listeyi sürdürsün ama yalnızca sağ üst bakışları saysın',
                                 'Göz yönünü yalan kanıtı saymasın; NLP bile kalibrasyon ister',
                                 'Adaylardan önce el tercihlerini yazılı olarak istesin, sonra listeyi tutsun',
                                 'Yalnızca aşağı bakan adayları elesin, çünkü bu daha güvenilir bir işaret'],
                  'dogru': 1,
                  'aciklama': 'Harita yalan tespiti için geliştirilmiş bir araç değildir ve göz-yalan iddiası araştırmalarda '
                              'desteklenmedi. Adaylar hakkında böyle bir sonuç çıkarmak hem hatalı hem haksızdır.'},
                 {'durum': 'Bir arkadaşına haritayı anlatıyorsun. Karşı karşıya oturuyorsunuz ve “Vc nerede?” diye soruyor.',
                  'soru': 'Hangi anlatım yön karışıklığını en iyi önler?',
                  'secenekler': ['“Vc senin sağ üstün; karşıdan bana göre sol üstte görünür.”',
                                 '“Vc benim sağ üstüm; sen de bana bakarken onu kendi sağ üstünde görürsün.”',
                                 '“Vc her zaman gözlemcinin sağ üstündedir, kim bakarsa baksın.”',
                                 '“Vc yukarı ortadır; sağ ve sol ayrımının önemi yoktur.”'],
                  'dogru': 0,
                  'aciklama': 'Harita kişinin kendi açısından tanımlanır ve karşıdan bakan için aynalanır: kişinin sağı gözlemcinin solu. '
                              'En net anlatım hem kişinin kendi yönünü hem de gözlemcinin gördüğünü söyler.'},
                 {'durum': 'Bir eğitimde “Ar” konumunu kalibre etmek için soru seçiyorsun.',
                  'soru': "Hangisi klasik NLP'deki Ar örneğine uyar?",
                  'secenekler': ['“Mor benekli bir fil hayal et.”',
                                 '“Alfabeyi M harfinden itibaren say.”',
                                 '“Tanıdık bir sesi hatırla.”',
                                 '“Bir melodiyi tersten çalınca nasıl olur?”'],
                  'dogru': 2,
                  'aciklama': 'Ar işitsel hatırlamadır; örnekler tanıdık bir sesi hatırlamak ya da sevilen bir şarkıyı içinden '
                              'mırıldanmaktır. Tersten melodi Ac (kurgu), alfabe Ad, fil Vc içindir.'}],
  'sorular': [{'soru': 'Göz erişim modelinin temellerini atan iki isim kimdir?',
               'secenekler': ['Robert Dilts ve Chase Hughes',
                              'Richard Bandler ve John Grinder',
                              'Virginia Satir ve Fritz Perls',
                              'Richard Wiseman ve Caroline Watt'],
               'dogru': 1,
               'aciklama': "NLP'yi Richard Bandler ve John Grinder geliştirdi; The Structure of Magic (1975) ve Frogs into Princes (1979) "
                           'bu çalışmanın temel metinleridir.',
               'zorluk': 1},
              {'soru': 'Göz hareketlerini erişim ipuçlarıyla açıkça ilişkilendiren çalışma hangisidir?',
               'secenekler': ['Sharpley (1984)', 'Druckman (1988)', 'Dilts ve ark. (1980)', 'Wiseman ve ark. (2012)'],
               'dogru': 2,
               'aciklama': 'Dilts ve arkadaşları (1980) göz hareketlerini erişim ipuçlarıyla ilişkilendirdi. Sharpley, Druckman ve Wiseman '
                           'ise iddiaları test eden ya da değerlendiren çalışmalardır.',
               'zorluk': 2},
              {'soru': '“Vc” kısaltması neyi ifade eder?',
               'secenekler': ['Görsel kurgu, hayal edilen görüntü',
                              'Görsel hatırlama, yani görülmüş görüntü',
                              'Duygusal bir beden hissi',
                              'Kurgulanmış bir iç konuşma'],
               'dogru': 0,
               'aciklama': 'V görsel, c kurgulanan (constructed) demektir. Vc, daha önce görülmemiş bir görüntünün zihinde inşa '
                           'edilmesidir.',
               'zorluk': 1},
              {'soru': 'Klasik haritaya göre sağ elini kullanan bir kişinin KENDİ sol yatay bakışı neyle eşleştirilir?',
               'secenekler': ['Ac (işitsel kurgu)', 'Ad (iç ses, iç konuşma)', 'K (beden hissi)', 'Ar (işitsel hatırlama)'],
               'dogru': 3,
               'aciklama': 'Orta hat işitsel kanaldır: kişinin solu Ar (hatırlama), sağı Ac (kurgu).',
               'zorluk': 1},
              {'soru': 'Klasik haritada kişinin kendi sağ alt köşesi hangi deneyime ayrılmıştır?',
               'secenekler': ['İç konuşmaya ve iç sese', 'Duygu ve beden hissine', 'Görsel hatırlamaya', 'İşitsel kurguya'],
               'dogru': 1,
               'aciklama': 'Kişinin sağ altı K, yani duygu ve beden hissidir (kinestetik). Sol alt ise Ad, iç sestir.',
               'zorluk': 1},
              {'soru': 'Ad kısaltması hangi konumla ilişkilendirilir?',
               'secenekler': ['Kişinin sol alt köşesi', 'Kişinin sağ alt köşesi', 'Kişinin sol üst köşesi', 'Kişinin sağ yatay konumu'],
               'dogru': 0,
               'aciklama': 'Ad (iç ses, iç konuşma) kişinin kendi sol altına yerleştirilir.',
               'zorluk': 1},
              {'soru': 'Karşında oturan sağ elini kullanan kişi kendi sağ üstüne bakıyor. Sen gözlerini nereye kayarken görürsün?',
               'secenekler': ['Senin sağ üstüne doğru', 'Tam yukarı, ortaya doğru', 'Senin sol üstüne doğru', 'Senin sol altına doğru'],
               'dogru': 2,
               'aciklama': 'Aynalama kuralı: kişinin sağı gözlemcinin solu. Kişinin sağ üstü sana göre sol üstte görünür.',
               'zorluk': 2},
              {'soru': 'Klasik harita hangi grup için çizilmiştir?',
               'secenekler': ['Tüm insanlar için, istisnasız',
                              'Sağ elini kullanan “normal organize” kişiler için',
                              'Yalnızca solak kişiler için',
                              'Yalnızca NLP eğitimi almış, deneyimli uygulayıcılar için'],
               'dogru': 1,
               'aciklama': "Harita sağ elini kullanan, NLP'nin “normal organize” dediği kişiler için çizilmiştir; solaklarda taraflar ters "
                           'olabilir.',
               'zorluk': 1},
              {'soru': "“Mor benekli bir fil hayal et” sorusu klasik NLP'de hangi konumu tetiklemek için kullanılır?",
               'secenekler': ['Vr — görsel hatırlama', 'Ar — işitsel hatırlama', 'K — beden hissi', 'Vc — görsel kurgu'],
               'dogru': 3,
               'aciklama': 'Daha önce görülmemiş bir görüntüyü hayal etmek görsel kurgudur (Vc).',
               'zorluk': 1},
              {'soru': '“Evinin kaç penceresi var?” sorusu hangi erişim türü için örnektir?',
               'secenekler': ['Görsel hatırlama (Vr)', 'Görsel kurgu (Vc)', 'İşitsel hatırlama (Ar)', 'İç ses (Ad)'],
               'dogru': 0,
               'aciklama': 'Görülmüş bir şeyin resmini zihinde çağırmak görsel hatırlamadır (Vr).',
               'zorluk': 1},
              {'soru': '“Bir melodiyi tersten çalınca nasıl olur?” sorusu hangi konum içindir?',
               'secenekler': ['Ar — işitsel hatırlama', 'Ac — işitsel kurgu', 'Ad — iç ses', 'Vr — görsel hatırlama'],
               'dogru': 1,
               'aciklama': 'Hiç duyulmamış bir sesi zihinde üretmek işitsel kurgudur (Ac).',
               'zorluk': 2},
              {'soru': 'Hangisi K (kinestetik) konumu için verilen tetikleyici soru örneğidir?',
               'secenekler': ['Kendine cesaret veren bir cümle söylemek',
                              'Tanıdık bir sesi hatırlamak',
                              'Sıcak bir banyonun hissini düşünmek',
                              'Birinin göz rengini hatırlamak'],
               'dogru': 2,
               'aciklama': 'Sıcak banyonun hissi bir beden duyumudur; K içindir. Diğerleri Ad, Ar ve Vr örnekleridir.',
               'zorluk': 1},
              {'soru': 'Hangisi Ad (iç ses) için verilen örneklerden biridir?',
               'secenekler': ['Mor benekli bir fil hayal etmek',
                              'Sevdiğin bir şarkıyı mırıldanmak',
                              'Evinin pencerelerini saymak',
                              'Alfabeyi bir harften saymak'],
               'dogru': 3,
               'aciklama': 'Alfabeyi bir harften itibaren saymak ve kendine bir cümle söylemek Ad örnekleridir.',
               'zorluk': 2},
              {'soru': 'Klasik haritada hatırlama/kurgu (r/c) ayrımı hangi konumlarda YAPILMAZ?',
               'secenekler': ['Alt köşelerde (K ve Ad)',
                              'Üst köşelerde (Vr ve Vc)',
                              'Yatay konumlarda (Ar ve Ac)',
                              'Tüm konumlarda yapılır'],
               'dogru': 0,
               'aciklama': 'r/c ayrımı görsel ve işitsel kanalda vardır. Alt köşeler K ve Ad olarak tek etiketle kalır.',
               'zorluk': 2},
              {'soru': 'NLP eğitmenlerinin “kalibrasyon” ile kastettiği nedir?',
               'secenekler': ['Haritayı her kişiye hiç değiştirmeden aynen uygulamak',
                              'Kişinin göz örüntüsünü ona özgü olarak öğrenmek',
                              'Yalnızca solak kişileri ayrıca test etmek',
                              'Göz hareketini yalan tespitine çevirmek'],
               'dogru': 1,
               'aciklama': 'Harita bir genellemedir; kalibrasyon, kişinin hangi tür bilgide nereye baktığını gözlemleyip ona özgü bir '
                           'harita çıkarmaktır.',
               'zorluk': 2},
              {'soru': 'Bu modüldeki Türkçe harita resmi nasıl çizilmiştir?',
               'secenekler': ['Kişinin kendi gördüğü haliyle, ayna görüntüsü olarak',
                              'Yukarıdan bakılmış bir kuş bakışı olarak',
                              'Gözlemcinin karşıdan gördüğü haliyle',
                              'Sağ ve sol ayrımı olmadan, simetrik'],
               'dogru': 2,
               'aciklama': 'Harita gözlemcinin gördüğü haliyle çizildi: Vc kutusu resmin solunda ama altında “kişinin sağ üstü” yazıyor.',
               'zorluk': 2},
              {'soru': 'Klasik haritada iki üst köşenin ortak özelliği nedir?',
               'secenekler': ['İkisi de işitsel kanala aittir',
                              'İkisi de duyguyla ilgilidir',
                              'İkisi de iç konuşmayı gösterir',
                              'İkisi de görsel kanala aittir'],
               'dogru': 3,
               'aciklama': 'Üst köşeler görseldir: kişinin sol üstü Vr, sağ üstü Vc.',
               'zorluk': 1},
              {'soru': 'Solak bir kişide klasik harita için ne söylenir?',
               'secenekler': ['Taraflar ters olabilir',
                              'Harita aynen geçerlidir',
                              'Yalnızca alt köşeler değişir',
                              'Göz hareketi hiç görülmez'],
               'dogru': 0,
               'aciklama': 'Solaklarda hatırlama ve kurgu taraflarının ters olabileceği kabul edilir; bu da kalibrasyonu zorunlu kılar.',
               'zorluk': 2},
              {'soru': "Klasik NLP'de “The Structure of Magic” hangi yıl yayımlandı?",
               'secenekler': ['1979', '1975', "1980'lerin başında", '1988'],
               'dogru': 1,
               'aciklama': "The Structure of Magic 1975'te, Frogs into Princes 1979'da yayımlandı; Dilts ve ark. çalışması 1980 "
                           'tarihlidir.',
               'zorluk': 3},
              {'soru': 'Bir kişinin gözleri kendi sağına, yatay olarak kayıyor. Klasik harita bunu nasıl etiketler?',
               'secenekler': ['Ar — işitsel hatırlama', 'Ad — iç ses', 'Ac — işitsel kurgu', 'Vc — görsel kurgu'],
               'dogru': 2,
               'aciklama': 'Kişinin kendi sağı (yatay) Ac, yani işitsel kurgudur.',
               'zorluk': 2},
              {'soru': 'Klasik modelin göz yönü hakkındaki iddiasıyla ilgili en doğru ifade hangisi?',
               'secenekler': ['Göz yönü düşüncenin türünü kesin olarak gösterir',
                              'Göz yönü en çok yalan tespitinde işe yarar',
                              'Model yalnızca solaklarda doğrulanmıştır',
                              'Model bir genellemedir, kişiye göre sınanmalı'],
               'dogru': 3,
               'aciklama': 'NLP eğitmenleri bile haritanın genelleme olduğunu söyler; araştırmalar genel eşleşmeyi ve özellikle göz-yalan '
                           'iddiasını desteklemedi.',
               'zorluk': 2}],
  'kartlar': [{'on': 'Göz erişim ipuçları (eye accessing cues)',
               'arka': 'Gözlerin baktığı yönün, kişinin o an hangi tür iç bilgiye eriştiğini gösterdiği NLP iddiası'},
              {'on': "NLP'nin kurucuları", 'arka': 'Richard Bandler ve John Grinder'},
              {'on': 'The Structure of Magic', 'arka': 'Bandler & Grinder, 1975'},
              {'on': 'Frogs into Princes', 'arka': 'Bandler & Grinder, 1979'},
              {'on': 'Dilts ve ark. (1980)', 'arka': 'Göz hareketlerini erişim ipuçlarıyla ilişkilendirdi'},
              {'on': 'V / A / K', 'arka': 'Görsel / işitsel / duygu-beden hissi (kinestetik)'},
              {'on': 'Ad', 'arka': 'İç ses, iç konuşma; kişinin sol altı'},
              {'on': 'r ve c', 'arka': 'r = hatırlanan (remembered), c = kurgulanan (constructed)'},
              {'on': 'Vc', 'arka': 'Görsel kurgu; kişinin kendi sağ üstü'},
              {'on': 'Vr', 'arka': 'Görsel hatırlama; kişinin kendi sol üstü'},
              {'on': 'Ac', 'arka': 'İşitsel kurgu; kişinin kendi sağı (yatay)'},
              {'on': 'Ar', 'arka': 'İşitsel hatırlama; kişinin kendi solu (yatay)'},
              {'on': 'K', 'arka': 'Duygu/beden hissi; kişinin kendi sağ altı'},
              {'on': 'Aynalama kuralı', 'arka': 'Karşıdan bakan için taraflar ters: kişinin sağı gözlemcinin solu'},
              {'on': '“Normal organize” kişi', 'arka': 'Haritanın çizildiği varsayılan grup: sağ elini kullanan kişi'},
              {'on': 'Solaklarda harita', 'arka': 'Taraflar ters olabilir'},
              {'on': 'Vr tetikleyici soru', 'arka': '“Evinin kaç penceresi var?” / “Birinin göz rengi ne?”'},
              {'on': 'Vc tetikleyici soru', 'arka': '“Mor benekli bir fil hayal et.”'},
              {'on': 'Ar tetikleyici soru', 'arka': '“Sevdiğin bir şarkıyı içinden mırıldan.” / “Tanıdık bir sesi hatırla.”'},
              {'on': 'Ac tetikleyici soru', 'arka': '“Bir melodiyi tersten çalınca nasıl olur?”'},
              {'on': 'K tetikleyici soru', 'arka': '“Sıcak bir banyonun hissini düşün.”'},
              {'on': 'Ad tetikleyici soru', 'arka': '“Kendine cesaret veren bir cümle söyle.” / “Alfabeyi bir harften say.”'},
              {'on': 'Kalibrasyon (calibration)', 'arka': 'Haritayı kişiye göre sınamak: bilinen sorularla onun göz örüntüsünü çıkarmak'},
              {'on': 'Alt köşelerde r/c var mı?', 'arka': 'Hayır; K ve Ad tek etikettir'},
              {'on': 'Göz yönü = yalan mı?', 'arka': 'Hayır; bu iddia araştırmalarda desteklenmedi'}],
  'gorsel_sorular': [{'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bu kişi kendi açısından nereye bakıyor?',
                      'secenekler': ['Kendi sol üstüne', 'Kendi sağ üstüne', 'Kendi sağ alt köşesine', 'Tam yukarıya'],
                      'dogru': 1,
                      'aciklama': 'Gözler resimde izleyenin soluna ve yukarı kaymış. Aynalama kuralı: resimde kişinin sağı izleyenin '
                                  'solunda görünür; yani kişi kendi sağ üstüne bakıyor.'},
                     {'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Klasik NLP haritası, sağ elini kullanan biri için bu bakışa hangi etiketi verir?',
                      'secenekler': ['Vr — görsel hatırlama', 'Ac — işitsel kurgu', 'Vc — görsel kurgu', 'K — beden hissi'],
                      'dogru': 2,
                      'aciklama': 'Kişi kendi sağ üstüne bakıyor; klasik harita bunu Vc (görsel kurgu) sayar. Aynalama kuralı: resimde '
                                  "kişinin sağı senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; araştırmalar bu eşleşmeyi "
                                  'doğrulamadı (bkz. Bilim ne diyor? modülü).'},
                     {'gorsel': 'g_kisi_sol_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bu kişi kendi açısından nereye bakıyor?',
                      'secenekler': ['Kendi sol üstüne', 'Kendi sağ üstüne', 'Kendi soluna, yatay', 'Kendi sol altına'],
                      'dogru': 0,
                      'aciklama': 'Gözler resimde izleyenin sağına ve yukarı kaymış; bu, kişinin kendi sol üstüdür. Aynalama kuralı: '
                                  'resimde kişinin sağı senin solunda görünür.'},
                     {'gorsel': 'g_kisi_sol_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Klasik harita bu bakış için ne iddia eder?',
                      'secenekler': ['Kişi bir sesi kurguluyor',
                                     'Kişi bir duyguyu yaşıyor',
                                     'Kişi kendi kendine içinden konuşuyor',
                                     'Kişi bir görüntüyü hatırlıyor'],
                      'dogru': 3,
                      'aciklama': 'Kişinin sol üstü klasik haritada Vr, yani görsel hatırlamadır. Aynalama kuralı: resimde kişinin sağı '
                                  "senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; araştırmalar bu eşleşmeyi doğrulamadı "
                                  '(bkz. Bilim ne diyor? modülü).'},
                     {'gorsel': 'g_kisi_sag',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Klasik haritaya göre bu yatay bakış hangi etiketi alır?',
                      'secenekler': ['Ar — işitsel hatırlama', 'Ac — işitsel kurgu', 'Ad — iç ses', 'Vc — görsel kurgu'],
                      'dogru': 1,
                      'aciklama': 'Gözler izleyenin soluna, yatay kaymış: kişinin kendi sağı. Orta hatta kişinin sağı Ac (işitsel kurgu). '
                                  "Aynalama kuralı: resimde kişinin sağı senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; "
                                  'araştırmalar bu eşleşmeyi doğrulamadı (bkz. Bilim ne diyor? modülü).'},
                     {'gorsel': 'g_kisi_sol',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bu kişi kendi açısından hangi yöne bakıyor ve harita bunu nasıl adlandırır?',
                      'secenekler': ['Kendi sağına; Ac', 'Kendi sol altına; Ad', 'Kendi soluna; Ar', 'Kendi sol üstüne; Vr'],
                      'dogru': 2,
                      'aciklama': 'Gözler izleyenin sağına, yatay: kişinin kendi solu. Klasik harita bunu Ar (işitsel hatırlama) sayar. '
                                  "Aynalama kuralı: resimde kişinin sağı senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; "
                                  'araştırmalar bu eşleşmeyi doğrulamadı (bkz. Bilim ne diyor? modülü).'},
                     {'gorsel': 'g_kisi_sag_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Klasik harita bu aşağı-yan bakışı hangi deneyimle ilişkilendirir?',
                      'secenekler': ['İç konuşmayla (Ad)', 'Görsel hatırlamayla (Vr)', 'İşitsel kurguyla (Ac)', 'Beden hissiyle (K)'],
                      'dogru': 3,
                      'aciklama': "Gözler izleyenin soluna ve aşağı kaymış: kişinin kendi sağ altı. Klasik haritada bu K'dir. Aynalama "
                                  "kuralı: resimde kişinin sağı senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; araştırmalar "
                                  'bu eşleşmeyi doğrulamadı (bkz. Bilim ne diyor? modülü).'},
                     {'gorsel': 'g_kisi_sol_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Klasik harita bu bakış için ne iddia eder?',
                      'secenekler': ['Kişi kendi kendine konuşuyor (Ad)',
                                     'Kişi bir duyguyu yaşıyor (K)',
                                     'Kişi bir sesi hatırlıyor (Ar)',
                                     'Kişi bir görüntü hayal ediyor (Vc)'],
                      'dogru': 0,
                      'aciklama': 'Gözler izleyenin sağına ve aşağı kaymış: kişinin kendi sol altı. Klasik haritada bu Ad, iç sestir. '
                                  "Aynalama kuralı: resimde kişinin sağı senin solunda görünür. Unutma: bu, klasik NLP'nin iddiasıdır; "
                                  'araştırmalar bu eşleşmeyi doğrulamadı (bkz. Bilim ne diyor? modülü).'}]},
 {'id': 'ng02',
  'kitap': 'nlp',
  'bolum': 'NLP Göz Hareketleri',
  'baslik': 'Temsil sistemleri ve duyusal dil',
  'alt': "VAK, tercih edilen temsil sistemi ve Hughes'un duyusal kelime avı",
  'ozet': 'NLP, insanların deneyimi görsel, işitsel ve kinestetik kanallarla temsil ettiğini ve çoğunun birini tercih ettiğini öne sürer. '
          "Chase Hughes da Six-Minute X-Ray'in “Duyusal Tercih Belirleme” bölümünde, karşındakinin kullandığı duyusal kelimelerden "
          'tercihini bulup kendi dilini ona uydurmayı öğretir. Bu modülde kavramları, kelime listelerinden örnekleri, üç vakayı ve '
          'antrenman önerilerini öğreniyorsun; bilimsel tartışmayı ise bir sonraki modülde ele alıyoruz.',
  'dersler': [{'baslik': 'Temsil sistemleri (VAK) ve tercih edilen temsil sistemi (PRS)',
               'metin': "NLP'de “temsil sistemi” (representational system), insanın deneyimi zihninde hangi duyu kanalıyla kodladığı "
                        'anlamına gelir: görsel (V), işitsel (A) ve kinestetik yani duygu ve beden hissi (K). Bu üçlüye kısaca VAK denir. '
                        'Modelin önemli bir parçası da “tercih edilen temsil sistemi” (preferred representational system, PRS) fikridir: '
                        'kişinin bu kanallardan birini daha çok kullandığı ve bunun hem kelime seçimine hem de göz hareketlerine yansıdığı '
                        "öne sürülür. NLP'de göz erişim haritası ile PRS birbirini tamamlar: biri gözlerden, diğeri kelimelerden tercih "
                        'okumayı vaat eder. Bu fikrin araştırmalarda ne kadar destek bulduğunu “Bilim ne diyor?” modülünde ayrıntılı '
                        'göreceksin.',
               'noktalar': ['Temsil sistemi = deneyimin zihinde kodlandığı duyu kanalı',
                            'VAK = görsel, işitsel, kinestetik',
                            'PRS = tercih edilen temsil sistemi',
                            "NLP'ye göre PRS hem kelimelere hem göz hareketlerine yansır"],
               'gorseller': []},
              {'baslik': "Hughes'a göre kökeni: Walter Burke Barb'ın üç öğrenme yolu",
               'metin': "Hughes, duyusal tercih tekniğinin Walter Burke Barb adında birine dayandığını yazar. Kitaba göre Barb 1920'lerde "
                        'insanların farklı biçimlerde öğrendiğini anlamaya çalışmış ve üç yol tanımlamıştır. Görsel öğrenme izleyerek ve '
                        'görerek, işitsel öğrenme duyarak ve dinleyerek, kinestetik öğrenme ise elle yaparak ve deneyerek gerçekleşir. '
                        "Hughes'a göre bu sınıflandırma başta öğrenme biçimlerini tanımlamak içindi; ama aynı üçlü iletişimi anlamak için "
                        "de kullanılabilir. Bu tarihçe Hughes'un aktarımıdır; kitap bu bölümde ayrıca kaynak göstermez.",
               'noktalar': ["Hughes'a göre kaynak: Walter Burke Barb, 1920'ler",
                            'Görsel: izleyerek, görerek öğrenme',
                            'İşitsel: duyarak, dinleyerek öğrenme',
                            'Kinestetik: yaparak, elle deneyerek öğrenme'],
               'gorseller': []},
              {'baslik': 'Satir ve Perls: öğrenme biçiminden iletişim stiline',
               'metin': "Hughes'a göre iki terapist, Virginia Satir ve Fritz Perls, 1970'lerin başında bu üçlüyü iletişim stillerini "
                        'tanımlamak için kullandı. Temel fikir şu: konuşurken hepimiz duyusal deneyimleri anlatan kelimeler seçeriz ve '
                        'bazılarımız ağırlıklı olarak görsel, işitsel ya da kinestetik terimlerle konuşur. Aynı itirazı üç kişi üç farklı '
                        'dille dile getirebilir. Görsel biri “Neden olduğunu göremiyorum, bir şey doğru görünmüyor” der. İşitsel biri “Ne '
                        'dediğini duyuyorum ama bir şey kulağa doğru gelmedi” der. Kinestetik biri ise “Anlıyorum ama içimde doğru '
                        "hissettirmeyen bir şey var” der. Hughes'a göre karşındaki kişi tercihini dilinde hızla ele verir.",
               'noktalar': ["Satir ve Perls (1970'lerin başı): VAK'ı iletişim stili olarak kullandı",
                            'Görsel itiraz: “göremiyorum, doğru görünmüyor”',
                            'İşitsel itiraz: “duyuyorum ama kulağa doğru gelmiyor”',
                            'Kinestetik itiraz: “doğru hissettirmiyor”'],
               'gorseller': []},
              {'baslik': 'İlk 3 dakika 15 saniye: duyusal kelimeler ne zaman ortaya çıkar?',
               'metin': 'Hughes, 3.400 saatten fazla görüşme ve sohbet analizinde insanların yeni tanıştıkları kişilerle sosyal ortamlarda '
                        'ilk üç dakika on beş saniye içinde duyusal kelimeler kullanmaya başladığını söyler. Bu süre, kitabın adını aldığı '
                        'altı dakikalık pencereye rahatça sığar. Yazara göre bu kelimeleri duymak kritik bir bilgidir: kişiyle nasıl '
                        "iletişim kurman gerektiğini gösterir. Bu ölçüm Hughes'un kendi analizidir; kitapta yöntemine dair ayrıntı "
                        'verilmez, bu yüzden “yazara göre” diye aklında tut.',
               'noktalar': ["Hughes'un analizi: 3.400+ saat görüşme ve sohbet",
                            'Duyusal kelimeler ilk 3 dk 15 sn içinde belirir (yazara göre)',
                            'Bu süre altı dakikalık 6MX penceresine sığar',
                            'Yöntem ayrıntısı kitapta verilmiyor'],
               'gorseller': []},
              {'baslik': 'Görsel kelimeler listesinden örnekler',
               'metin': "Hughes'un görsel listesindeki kelimeler görme, bakma, resim ve netlikle ilgilidir. Listeden örnekler: analyze "
                        '(analiz etmek), appear (görünmek), clarity (netlik), dream (hayal), distinguish (ayırt etmek), envision '
                        '(canlandırmak), examine (incelemek), focus (odak), foresee (öngörmek), horizon (ufuk), idea (fikir), illusion '
                        '(yanılsama), illustrate (resmetmek), imagine (hayal etmek), inspect (incelemek), look (bakmak), notice (fark '
                        'etmek), observe (gözlemlemek), obvious (apaçık), outlook (bakış açısı), perception (algı), picture (resim), '
                        'pinpoint (tam yerini göstermek), scene (sahne), scope (kapsam), scrutinize (didiklemek), see (görmek), show '
                        '(göstermek), sight (görüş), sketchy (belirsiz, taslak gibi), spot (fark etmek), survey (göz gezdirmek), vague '
                        '(bulanık), view (görüş), vision (vizyon), watch (izlemek) ve witness (tanık olmak). Türkçede de “resmi '
                        'göremiyorum”, “net değil”, “bakış açısı” gibi ifadeler aynı görsel dile karşılık gelir.',
               'noktalar': ['Görsel dil: bakmak, görmek, netlik, resim, odak',
                            'Örnekler: look, see, picture, focus, clarity, vision',
                            'Daha az belirgin olanlar: idea, analyze, sketchy, vague, scope',
                            'Türkçe karşılıklar: “net değil”, “resmi görmek”, “bakış açısı”'],
               'gorseller': []},
              {'baslik': 'İşitsel kelimeler listesinden örnekler',
               'metin': 'İşitsel listedeki kelimeler ses, konuşma, duymak ve tonla ilgilidir. Örnekler: announce (duyurmak), articulate '
                        '(açıkça ifade etmek), audible (duyulabilir), boisterous (gürültücü), communicate (iletişim kurmak), converse '
                        '(sohbet etmek), discuss (tartışmak), dissonant (uyumsuz), divulge (açığa vurmak), earshot (kulak menzili), '
                        'enunciate (tane tane söylemek), gossip (dedikodu), hear (duymak), hush (susturmak), listen (dinlemek), loud '
                        '(yüksek sesli), mention (bahsetmek), noise (gürültü), proclaim (ilan etmek), pronounce (telaffuz etmek), remark '
                        '(söz), report (rapor), ring (çınlamak), roar (kükremek), rumor (söylenti), say (söylemek), screech (cırlamak), '
                        'shrill (tiz), shout (bağırmak), silence (sessizlik), sound (ses), speak (konuşmak), speechless (dili tutulmuş), '
                        'squeal (ciyaklamak), state (belirtmek), talk (konuşmak), tell (anlatmak), tone (ton), utter (ağzından çıkarmak) '
                        've voice (ses). Türkçede “kulağa hoş geliyor”, “bu bana bir şey anlatıyor”, “sesini duyur” aynı aileye girer.',
               'noktalar': ['İşitsel dil: duymak, dinlemek, söylemek, ses, ton',
                            'Örnekler: hear, listen, sound, say, tell, voice, tone',
                            'Dikkat: discuss, mention, report gibi gündelik fiiller de işitsel sayılır',
                            'Türkçe karşılıklar: “kulağa hoş geliyor”, “sesini duyur”'],
               'gorseller': []},
              {'baslik': 'Kinestetik kelimeler listesinden örnekler',
               'metin': 'Kinestetik listedeki kelimeler dokunma, hareket, baskı, sıcaklık ve duygu ile ilgilidir. Örnekler: active '
                        '(aktif), affected (etkilenmiş), bearable (katlanılır), callous (nasırlaşmış, duyarsız), charge (yüklenmek), '
                        'concrete (somut), emotional (duygusal), feel (hissetmek), firm (sağlam), flow (akış), foundation (temel), grasp '
                        '(kavramak), grip (kavrayış, tutuş), hanging (askıda), hassle (zahmet), heated (hararetli), hold (tutmak), hunch '
                        '(önsezi), hustle (koşturmaca), intuition (sezgi), lukewarm (ılık), motion (hareket), panicky (panik halinde), '
                        'pressure (baskı), rush (acele), sensitive (hassas), set (oturmuş), shallow (sığ), shift (kayma), softly '
                        '(yumuşakça), solid (sağlam), sore (acıyan), stir (karıştırmak, kıpırdatmak), stress (stres), support (destek), '
                        'tension (gerilim), tied (bağlı), touch (dokunmak), unsettled (huzursuz) ve whipped (bitkin, ezilmiş). Türkçede '
                        '“içime sinmedi”, “ağır geldi”, “sağlam bir temel” bu dilin örnekleridir.',
               'noktalar': ['Kinestetik dil: hissetmek, dokunmak, baskı, sıcaklık, hareket',
                            'Örnekler: feel, grasp, hold, pressure, solid, touch, tension',
                            'Sezgi kelimeleri de burada: hunch, intuition',
                            'Türkçe karşılıklar: “içime sinmedi”, “ağır geldi”, “sağlam temel”'],
               'gorseller': []},
              {'baslik': 'Uyum sağlamak: karşındakinin duyusal dilini konuşmak',
               'metin': "Hughes'a göre insanlar çoğunlukla hep aynı duyusal tercihi kullanır; görevimiz bu tercihi bulup dilimizi ona "
                        'uydurmaktır. Sen görsel biriysen ve karşındaki kinestetikse, kendi “görüyorum, net” dilini bırakıp onun '
                        '“hissediyorum, sağlam, oturdu” diline geçersin. Yazara göre bu hem daha ikna edicidir hem de karşı tarafın '
                        'öğrenmesini kolaylaştırır. Öğretmenler, terapistler, satışçılar ve sorgucular bu tekniğin faydalanabileceği '
                        "meslekler olarak sayılır. Hughes'un eğitim planındaki yanıt evresinde de “Onun duyusal kelimeleriyle nasıl bağ "
                        'kuracağım?” sorusu yer alır. Bunu karşındakini taklit etmek ya da kandırmak için değil, onun anladığı dilden '
                        'konuşmak için kullanmak en sağlıklısıdır.',
               'noktalar': ['Kişiler çoğunlukla aynı duyusal tercihi tekrar eder (yazara göre)',
                            'Görev: tercihi bul, kendi dilini ona uydur',
                            'Fayda: daha ikna edici ve öğrenmeyi kolaylaştırıcı (yazara göre)',
                            'Kullanan meslekler: öğretmen, terapist, satışçı, sorgucu'],
               'gorseller': []},
              {'baslik': 'Vaka 1 — Satış telefonu: işitsel müşteri, görsel satışçı',
               'metin': "Hughes'un ilk örneğinde, deneyimsiz bir satışçının müşteriyle yaptığı telefon görüşmesini dinliyorsun. Müşteri "
                        'hep işitsel ifadeler kullanıyor: “O bundan bahsetti”, “Hadi bunu konuşalım”, “Öbür adam biraz fazla gürültülüydü” '
                        'gibi. Buradan müşterinin işitsel olduğunu hemen anlıyorsun. Ama satışçı görsel kelimelerle konuşmaya devam '
                        "ediyor. Hughes'a göre bu noktada ona vereceğin geri bildirim kariyerini değiştirebilir: müşterinin işitsel dilini "
                        'fark edip ona “kulağa nasıl geliyor”, “konuşalım” gibi ifadelerle yanıt vermesini önerirsin.',
               'noktalar': ['Müşteri ipuçları: “bahsetti”, “konuşalım”, “gürültülü”',
                            'Sorun: satışçı görsel dille konuşuyor',
                            'Çözüm: satışçıya işitsel dile geçmesini söylemek',
                            'Ders: dinlerken kendi değil karşının kelimelerine odaklan'],
               'gorseller': []},
              {'baslik': 'Vaka 2 — Mahkeme: kinestetik tanığın hafızasını açmak',
               'metin': 'İkinci örnekte tanık kürsüsünde işbirliğine pek yanaşmayan ve gördüğü suçun ayrıntılarını hatırlamakta zorlanan '
                        'bir tanık var. Hukuk defterine baktığında bu kişinin kinestetik olduğunu not ettiğini görüyorsun. Bu yüzden '
                        "sorularını sıcaklık, giysiler ve olay yerindeki nesnelerin dokusu üzerine kuruyorsun. Hughes'a göre bu sayede "
                        'tanık, hatırlayabileceğini sandığından daha fazla anıya ulaşır. Ders şu: kişinin duyusal tercihine uygun sorular '
                        'sormak, onun belleğinde doğru kapıyı çalmak gibidir.',
               'noktalar': ['Tanık kinestetik olarak not edilmiş',
                            'Sorular: sıcaklık, giysiler, nesnelerin dokusu',
                            'Sonuç (yazara göre): tanık beklenenden fazlasını hatırlıyor',
                            'Ders: tercihe uygun soru belleği açar'],
               'gorseller': []},
              {'baslik': 'Vaka 3 — Toplantı: işitsel patronu kibarca toparlamak',
               'metin': 'Üçüncü örnekte saat dört, video konferans uzadıkça uzuyor ve patron konuyu bir türlü bağlamıyor. Patronun işitsel '
                        'olduğunu biliyorsun ve kibarca şunu söylüyorsun: “Herkesin talimatları duyduğunu biliyorum; dinleyin, bence ekip '
                        'mesajınızı yüksek sesle ve net aldı. Çok iyi ifade ettiniz. Patronun duyması gereken sorusu olan var mı? '
                        'Biliyorum, kendisi meşgul.” Bu cümlede duymak, dinlemek, yüksek ses, ifade etmek gibi işitsel kelimeler yoğun. '
                        "Hughes'a göre böylece toplantıyı patronun diliyle, onu kırmadan kapatmaya yönlendirebilirsin.",
               'noktalar': ['Patron işitsel: cümleyi işitsel kelimelerle kur',
                            'Kullanılan kelimeler: duydu, dinleyin, yüksek ve net, iyi ifade',
                            'Amaç: toplantıyı kibarca ve onun diliyle bağlamak',
                            'Ders: duyusal dil yönlendirmeyi yumuşatır'],
               'gorseller': []},
              {'baslik': 'Çevrim içi ipuçları ve antrenman: işitsel evre ve 21. hafta',
               'metin': "Hughes'a göre duyusal tercih yalnızca konuşmada değil, insanların sosyal medya paylaşımlarında da görünür; bir "
                        'toplantıdan önce müşterinin çevrim içi yazdıklarına bakıp tercihini tahmin edebilirsin. Eğitim planının işitsel '
                        "evresinde yalnızca dil ipuçlarına odaklanırsın: örneğin bir podcast'i sadece konuğun duyusal tercihini bulmak "
                        'için dinlemek. 21. haftanın görevi birkaç dakika içinde kaç kez duyusal tercih yakalayabileceğini görmek ve '
                        "yalnızca duyusal kelimelere kulak vermektir. Hughes bu hafta için Emma Stone'un bir röportajından kısa bir alıntı "
                        'verir; alıntıda “hiç böyle bir şey hissetmemiştim”, “çok içgüdüseldi (visceral)”, “yerdeydim” gibi his ve beden '
                        'ağırlıklı ifadeler öne çıkar, ama Hughes cevabı açıkça söylemez, okura bırakır. Yazar bu tek göstergenin ne kadar '
                        'güvenilir olduğuna şaşıracağını iddia eder; bu iddianın bilimsel durumunu bir sonraki modülde ele alıyoruz.',
               'noktalar': ['Sosyal medya paylaşımları da duyusal tercih ipucu verir (yazara göre)',
                            "İşitsel evre: podcast'i yalnızca duyusal tercih için dinle",
                            '21. hafta: birkaç dakikada kaç kez tercih yakalayabilirsin?',
                            'Emma Stone alıntısı: his ve beden kelimeleri ağırlıkta; cevap okura bırakılmış'],
               'gorseller': []}],
  'puf': ['Bir sohbetin ilk birkaç dakikasında karşındakinin fiillerine kulak ver: görüyor mu, duyuyor mu, hissediyor mu?',
          'Tek bir kelimeyle karar verme; aynı tür kelimenin birkaç kez tekrarlanmasını bekle.',
          'Tercihi bulunca aynı fikri onun kanalında yeniden söyle: “Nasıl görünüyor?” yerine “Sana nasıl hissettiriyor?” gibi.',
          'Kendi duyusal alışkanlığını da tanı; görsel biri kinestetik birine hep “bak, net” diyorsa mesajı kaçırabilir.',
          'Bir sunumda herkesin tercihini bilemiyorsan üç kanala da hitap et: bir görsel, bir hikâye, bir dokunulabilir örnek.',
          'Hatırlamakta zorlanan birine, onun kanalına uygun sorular sor: kinestetik biri için sıcaklık, doku, ağırlık.',
          'İşitsel birini toparlamak istediğinde “duydum, net anlaşıldı, çok iyi ifade ettin” gibi işitsel kapanış cümleleri kullan.',
          'Podcast dinlerken yalnızca konuğun duyusal fiillerini saymayı dene; kısa sürede kulağın alışır.',
          'Türkçede de aynı aileler var: “net değil” (görsel), “kulağa garip geliyor” (işitsel), “içime sinmedi” (kinestetik).',
          'Duyusal uyumu karşındakini taklit etmek için değil, onun anladığı dilden konuşmak için kullan.',
          'Bir mesaja cevap yazarken karşı tarafın kullandığı duyusal kelimeyi cevabına yerleştir.',
          "PRS'yi kişinin sabit bir etiketi gibi değil, o anki dil alışkanlığı gibi düşün; bilimsel destek zayıf."],
  'senaryolar': [{'durum': 'Bir müşteri telefonda “Bundan önce de bahsetmişlerdi”, “Bunu biraz konuşalım”, “Öbür firma çok gürültülüydü” '
                           'diyor. Satışçı ise sürekli “Size bir tablo göstereyim, resmi net görün” diye karşılık veriyor.',
                  'soru': "Hughes'un yaklaşımına göre satışçıya en uygun geri bildirim hangisi?",
                  'secenekler': ['Müşteri görsel; tabloları daha da renkli ve ayrıntılı hale getirsin',
                                 'Müşteri işitsel; “konuşalım, kulağa nasıl geliyor” diline geçsin',
                                 'Müşteri kinestetik; ona ürünü elle denemesini hemen teklif etsin',
                                 'Duyusal dil önemsiz; fiyatı hemen düşürerek ilerlemeye devam etsin'],
                  'dogru': 1,
                  'aciklama': '“Bahsetti, konuşalım, gürültülü” işitsel kelimelerdir. Hughes, satışçının müşterinin işitsel diline '
                              'geçmesini önerir.'},
                 {'durum': 'Bir arkadaşın yeni iş teklifini anlatırken “Kâğıt üstünde iyi ama içime sinmedi, üstümde bir baskı var” diyor.',
                  'soru': 'Onunla duyusal olarak uyumlu bir cevap hangisi?',
                  'secenekler': ['“Bence resmin tamamına bakmalısın, şu an net göremiyorsun.”',
                                 '“Bu teklif kulağa gerçekten çok iyi geliyor, bence dinle beni.”',
                                 '“Seni en çok ne sıkıştırıyor? Ne olsa daha rahat hissedersin?”',
                                 '“Teklifi bir tablo halinde yaz, sonra ikimiz birlikte inceleyelim.”'],
                  'dogru': 2,
                  'aciklama': '“İçime sinmedi” ve “baskı” kinestetik ifadelerdir. Uyumlu cevap da “sıkıştırmak, rahatlatmak, sağlam '
                              'hissetmek” gibi his diliyle kurulur.'},
                 {'durum': 'Bir tanık olayı hatırlamakta zorlanıyor. Notlarında onun kinestetik ifadeler kullandığını yazmışsın.',
                  'soru': "Hughes'un mahkeme örneğine göre hangi soru tarzı en çok işe yarar?",
                  'secenekler': ['Sıcaklığı, giysileri ve nesnelerin dokusunu sormak',
                                 'Olay yerinin renklerini ve ışıklandırmasını ayrıntılı sormak',
                                 'O sırada duyulan sesleri ve konuşmaları tek tek sormak',
                                 'Tanığa olayı bir kâğıda çizmesini ve göstermesini söylemek'],
                  'dogru': 0,
                  'aciklama': "Hughes'un örneğinde kinestetik tanığa sıcaklık, giysi ve doku soruları sorulur; yazara göre bu, beklenenden "
                              'fazla anıyı açar.'},
                 {'durum': 'Uzayan bir video toplantısında patronun hep “duydum”, “dinleyin”, “şunu söyleyeyim” dediğini fark ediyorsun ve '
                           'toplantıyı kibarca bağlamak istiyorsun.',
                  'soru': "Hangi cümle Hughes'un önerdiği yaklaşıma en uygun?",
                  'secenekler': ['“Bence herkes tabloyu gördü, resim gayet net, kapatalım mı?”',
                                 '“Bu toplantı artık ağır geldi, hepimiz yorgunuz, bitirelim.”',
                                 '“Dakikalar geçiyor; gündemde başka madde var mı acaba?”',
                                 '“Herkes mesajınızı net duydu; sorusu olan var mı?”'],
                  'dogru': 3,
                  'aciklama': 'İşitsel bir patron için kapanış cümlesi de işitsel kelimelerle kurulur: duymak, dinlemek, iyi ifade etmek.'},
                 {'durum': 'Bir arkadaşın “Duyusal tercihi bulmak için tek kelime yeter; adam ‘görüyorum’ dedi, kesin görsel” diyor.',
                  'soru': 'En dengeli yorum hangisi?',
                  'secenekler': ['Haklı; tek bir görsel kelime tercihi kesin olarak gösterir',
                                 "Tekrarlanan bir örüntü aranmalı; PRS'nin kanıtı da zayıf",
                                 '“Görüyorum” her zaman kinestetik bir kelimedir',
                                 'Duyusal kelimeler yalnızca yazılı metinde anlamlıdır'],
                  'dogru': 1,
                  'aciklama': 'Hughes bile insanların “hep aynı” tercihi kullandığını, yani bir örüntüyü vurgular. Ayrıca PRS fikri '
                              'araştırmalarda zayıf destek buldu; tek kelimeden kesin etiket çıkarmak hatalı.'},
                 {'durum': "Bir podcast'te konuk sürekli “Bu fikri hep gözümde canlandırdım, ufku görmek lazım, perspektif çok önemli” "
                           'diyor.',
                  'soru': "Hughes'un işitsel evre alıştırmasına göre burada ne yapmalısın?",
                  'secenekler': ['Konuğun ses tonunu analiz edip yalan söyleyip söylemediğine karar vermelisin',
                                 'Konuğu işitsel olarak not etmelisin, çünkü konuşarak anlatıyor',
                                 'Görsel kelimelerin tekrarını not edip tercihini görsel diye yazmalısın',
                                 'Hiçbir şey; duyusal tercih yalnızca yüz yüze konuşmada görülür'],
                  'dogru': 2,
                  'aciklama': '“Canlandırmak, ufuk, perspektif” görsel dile aittir. İşitsel evrenin alıştırması tam olarak budur: '
                              "podcast'i yalnızca duyusal tercih için dinlemek."},
                 {'durum': 'Bir öğretmen, bazı öğrencilerin anlatımı kaçırdığını fark ediyor ve sınıfta herkesin tercihini tek tek '
                           'bilemiyor.',
                  'soru': 'Bu modülün mantığına en uygun yaklaşım hangisi?',
                  'secenekler': ['Konuyu bir görselle, bir anlatımla ve elle bir örnekle sunmak',
                                 'Yalnızca kendi tercih ettiği görsel dille anlatmaya devam etmek',
                                 'Öğrencilerin göz hareketlerine bakıp tembel olanları belirlemek',
                                 'Öğrencileri tek bir kanala alıştırmak için sadece sözlü anlatmak'],
                  'dogru': 0,
                  'aciklama': 'Herkesin tercihini bilmediğinde üç kanala da hitap etmek en güvenli yoldur. Göz hareketlerinden öğrenci '
                              'hakkında yargıya varmak ise desteksizdir.'}],
  'sorular': [{'soru': 'VAK kısaltması neyi ifade eder?',
               'secenekler': ['Görsel, işitsel, kinestetik',
                              'Vurgu, anlam, konum',
                              'Görsel, akustik ve kognitif süreçler',
                              'Varsayım, algı, karar'],
               'dogru': 0,
               'aciklama': 'VAK görsel (visual), işitsel (auditory) ve kinestetik (kinesthetic) temsil sistemleridir.',
               'zorluk': 1},
              {'soru': 'PRS (preferred representational system) neyi anlatır?',
               'secenekler': ['Kişinin el tercihini',
                              'Kişinin baskın temsil kanalını',
                              'Kişinin yalan söyleme eğilimini',
                              'Kişinin göz kırpma hızını'],
               'dogru': 1,
               'aciklama': 'PRS, kişinin görsel, işitsel ve kinestetik kanallardan birini tercih ettiği fikridir.',
               'zorluk': 1},
              {'soru': "Hughes'a göre duyusal tercih tekniği hangi isme dayanır?",
               'secenekler': ['Fritz Perls', 'Richard Bandler', 'Walter Burke Barb', 'Robert Dilts ve ekibi'],
               'dogru': 2,
               'aciklama': "Hughes tekniğin kökenini 1920'lerde öğrenme biçimleri üzerine çalışan Walter Burke Barb'a dayandırır.",
               'zorluk': 2},
              {'soru': "Hughes'a göre VAK'ı iletişim stilleri için kullanan iki terapist kimdir?",
               'secenekler': ['Bandler ve Grinder', 'Hess ve Hartley', 'Sharpley ve Druckman', 'Satir ve Perls'],
               'dogru': 3,
               'aciklama': "Hughes'a göre Virginia Satir ve Fritz Perls bu araçları 1970'lerin başında iletişim stillerini tanımlamak için "
                           'kullandı.',
               'zorluk': 2},
              {'soru': "Barb'ın kinestetik öğrenme tanımı hangisidir?",
               'secenekler': ['Elle yaparak ve deneyerek öğrenme',
                              'İzleyerek ve görerek öğrenme',
                              'Duyarak ve dinleyerek öğrenme',
                              'Okuyarak, not alarak ve yazarak öğrenme'],
               'dogru': 0,
               'aciklama': 'Kitaba göre kinestetik öğrenme “hands-on and doing”, yani elle yaparak öğrenmedir.',
               'zorluk': 1},
              {'soru': '“Ne dediğini duyuyorum ama bir şey kulağa doğru gelmedi” cümlesi hangi tercihe örnektir?',
               'secenekler': ['Görsel', 'İşitsel', 'Kinestetik', 'İç ses (Ad)'],
               'dogru': 1,
               'aciklama': 'Duymak ve kulağa gelmek işitsel ifadelerdir.',
               'zorluk': 1},
              {'soru': '“Anlıyorum ama doğru hissettirmeyen bir şey var” cümlesi hangi tercihi yansıtır?',
               'secenekler': ['İşitsel', 'Görsel', 'Kinestetik', 'Hiçbiri, nötr bir cümle'],
               'dogru': 2,
               'aciklama': '“Hissettirmek” kinestetik bir ifadedir.',
               'zorluk': 1},
              {'soru': "Hughes'a göre insanlar yeni tanıştıkları kişilerle duyusal kelimeleri ne zamana kadar kullanmaya başlar?",
               'secenekler': ['İlk 30 saniyede', 'İlk altı dakikanın tam sonunda', 'İlk 10 dakikada', 'İlk 3 dakika 15 saniyede'],
               'dogru': 3,
               'aciklama': 'Hughes 3.400 saatten fazla görüşme analizinde bu sürenin 3 dakika 15 saniye olduğunu söyler.',
               'zorluk': 2},
              {'soru': "Hughes'un duyusal kelime gözlemi kaç saatlik analize dayanır?",
               'secenekler': ['3.400 saatten fazla', 'Yaklaşık 340 saat', '1.200 saatten biraz az', '10.000 saati aşkın'],
               'dogru': 0,
               'aciklama': 'Yazar 3.400 saatten fazla görüşme ve sohbeti analiz ettiğini belirtir.',
               'zorluk': 3},
              {'soru': "Hangisi Hughes'un GÖRSEL listesinde yer alır?",
               'secenekler': ['Speechless', 'Witness', 'Foundation', 'Announce'],
               'dogru': 1,
               'aciklama': 'Witness (tanık olmak) görsel listededir. Speechless ve announce işitsel, foundation kinestetiktir.',
               'zorluk': 2},
              {'soru': "Hangisi Hughes'un İŞİTSEL listesinde yer alır?",
               'secenekler': ['Perception', 'Hunch', 'Earshot', 'Pinpoint'],
               'dogru': 2,
               'aciklama': 'Earshot (kulak menzili) işitseldir. Perception ve pinpoint görsel, hunch kinestetiktir.',
               'zorluk': 2},
              {'soru': "Hangisi Hughes'un KİNESTETİK listesinde yer alır?",
               'secenekler': ['Vague', 'Rumor', 'Conspicuous', 'Lukewarm'],
               'dogru': 3,
               'aciklama': 'Lukewarm (ılık) bir sıcaklık duyumudur; kinestetik listededir. Vague ve conspicuous görsel, rumor işitseldir.',
               'zorluk': 2},
              {'soru': '“Intuition” (sezgi) ve “hunch” (önsezi) kelimeleri hangi listede yer alır?',
               'secenekler': ['Kinestetik', 'Görsel', 'İşitsel', 'Hiçbir listede yok'],
               'dogru': 0,
               'aciklama': 'Hughes sezgi kelimelerini kinestetik listeye koyar.',
               'zorluk': 2},
              {'soru': "“Discuss”, “mention” ve “report” gibi gündelik kelimeler Hughes'a göre hangi tercihe işaret eder?",
               'secenekler': ['Görsel', 'İşitsel', 'Kinestetik', 'Hepsi farklı kanallara aittir'],
               'dogru': 1,
               'aciklama': 'Üçü de işitsel listede yer alır; konuşma ve söyleme eylemleriyle ilgilidir.',
               'zorluk': 2},
              {'soru': "Hughes'un satış telefonu örneğinde sorun neydi?",
               'secenekler': ['Müşteri hiç duyusal kelime kullanmıyordu',
                              'Satışçı fazla işitsel konuşuyordu',
                              'İşitsel müşteriye görsel dille konuşması',
                              'Müşteri kinestetikti ama satışçı bunu fark etti'],
               'dogru': 2,
               'aciklama': 'Müşteri “bahsetti, konuşalım, gürültülü” gibi işitsel kelimeler kullanırken satışçı görsel dille devam '
                           'ediyordu.',
               'zorluk': 2},
              {'soru': "Hughes'un mahkeme örneğinde kinestetik tanığa hangi tür sorular soruldu?",
               'secenekler': ['Renkler, ışık ve gölgeler üzerine',
                              'Duyulan sesler ve konuşmalar üzerine',
                              'Saatler, tarihler ve sıralama üzerine',
                              'Sıcaklık, giysi ve doku üzerine'],
               'dogru': 3,
               'aciklama': 'Kinestetik tanığa sıcaklık, giysi ve doku soruları soruldu; yazara göre bu daha fazla anıyı tetikledi.',
               'zorluk': 2},
              {'soru': "Hughes'a göre duyusal dile uyum sağlamanın iki faydası nedir?",
               'secenekler': ['Daha ikna edici olmak, öğrenmeyi kolaylaştırmak',
                              'Yalanı yakalamak ve itirazı bastırmak',
                              'Konuşmayı uzatmak ve otorite kurmak',
                              'Göz hareketlerini kontrol etmek ve sakinleştirmek'],
               'dogru': 0,
               'aciklama': 'Yazara göre uyum hem daha ikna edicidir hem de karşı tarafın öğrenmesine yardım eder.',
               'zorluk': 2},
              {'soru': "Hughes'a göre duyusal tercih konuşma dışında nerede görülebilir?",
               'secenekler': ['Yalnızca el yazısında',
                              'Sosyal medya paylaşımlarında',
                              'Yalnızca rüyalarda',
                              'Yalnızca göz bebeklerinin boyutunda'],
               'dogru': 1,
               'aciklama': 'Hughes, insanların çevrim içi etkileşimlerinde de duyusal tercihlerini ortaya koyduğunu söyler.',
               'zorluk': 1},
              {'soru': "Hughes'un eğitim planında duyusal tercihe ayrılan hafta hangisidir?",
               'secenekler': ['2. hafta', '1. haftanın başı', '21. hafta', '25. hafta'],
               'dogru': 2,
               'aciklama': '21. hafta birkaç dakikada kaç kez duyusal tercih yakalayabileceğine ve yalnızca duyusal kelimeleri dinlemeye '
                           'ayrılmıştır.',
               'zorluk': 3},
              {'soru': 'Emma Stone alıntısıyla ilgili hangisi doğrudur?',
               'secenekler': ['Hughes cevabı açıkça ve gerekçesiyle görsel olarak verir',
                              'Alıntıda yalnızca işitsel kelimeler vardır',
                              'Alıntıda hiçbir kinestetik kelime geçmez',
                              'His ifadeleri öne çıkar; cevap okura bırakılır'],
               'dogru': 3,
               'aciklama': 'Alıntıda “hissetmek, visceral, yerdeydim” gibi ifadeler öne çıkar; Hughes ise tercihi okura sorar.',
               'zorluk': 3},
              {'soru': 'Bir sunumda dinleyicilerin tercihini bilmiyorsan en mantıklı yol hangisi?',
               'secenekler': ['Üç kanala da hitap etmek',
                              'Yalnızca kendi tercihini kullanmak',
                              'Yalnızca rakamlardan konuşmak',
                              'Göz hareketlerinden tercih tahmin etmek'],
               'dogru': 0,
               'aciklama': 'Tercihi bilinmeyen bir grupta görsel, işitsel ve kinestetik öğeleri birlikte kullanmak en güvenli yoldur.',
               'zorluk': 2},
              {'soru': "NLP'deki PRS fikri ile göz erişim haritası arasındaki ilişki nedir?",
               'secenekler': ['Birbirleriyle hiçbir ilgileri yoktur',
                              'İkisi de tercih okumayı vaat eder',
                              'Biri yalnızca solaklar içindir',
                              "Göz haritası PRS'yi çürütür"],
               'dogru': 1,
               'aciklama': "NLP'de biri gözlerden, diğeri kelimelerden kişinin temsil kanalını okumayı vaat eder; ikisi birbirini "
                           'tamamlar.',
               'zorluk': 2}],
  'kartlar': [{'on': 'Temsil sistemi', 'arka': 'Deneyimin zihinde kodlandığı duyu kanalı: görsel, işitsel, kinestetik'},
              {'on': 'VAK', 'arka': 'Visual / Auditory / Kinesthetic — görsel / işitsel / kinestetik'},
              {'on': 'PRS', 'arka': 'Preferred representational system: tercih edilen temsil sistemi'},
              {'on': "Walter Burke Barb (Hughes'a göre)", 'arka': "1920'lerde insanların üç farklı yolla öğrendiğini tanımladı"},
              {'on': 'Satir ve Perls', 'arka': "VAK'ı 1970'lerin başında iletişim stillerini tanımlamak için kullandılar (Hughes'a göre)"},
              {'on': 'Görsel itiraz cümlesi', 'arka': '“Neden göremiyorum, bir şey doğru görünmüyor.”'},
              {'on': 'İşitsel itiraz cümlesi', 'arka': '“Duyuyorum ama kulağa doğru gelmedi.”'},
              {'on': 'Kinestetik itiraz cümlesi', 'arka': '“Anlıyorum ama doğru hissettirmiyor.”'},
              {'on': '3 dk 15 sn', 'arka': "Hughes'a göre duyusal kelimelerin yeni tanışmada ortaya çıktığı süre"},
              {'on': '3.400 saat', 'arka': "Hughes'un duyusal kelime gözlemine dayanak gösterdiği analiz süresi"},
              {'on': 'Görsel kelime örnekleri', 'arka': 'look, see, picture, focus, clarity, envision, outlook, vague, sketchy'},
              {'on': 'İşitsel kelime örnekleri', 'arka': 'hear, listen, sound, say, tell, tone, voice, earshot, rumor'},
              {'on': 'Kinestetik kelime örnekleri', 'arka': 'feel, grasp, hold, pressure, solid, touch, hunch, lukewarm, tension'},
              {'on': 'Uyum sağlamak', 'arka': 'Karşındakinin duyusal tercihini bulup kendi dilini ona uydurmak'},
              {'on': 'Tekniği kullanabilecek meslekler (Hughes)', 'arka': 'Öğretmen, terapist, satışçı, sorgucu'},
              {'on': 'Satış vakası', 'arka': 'İşitsel müşteriye görsel dille konuşan satışçıya işitsel dile geçmesini söylemek'},
              {'on': 'Mahkeme vakası', 'arka': 'Kinestetik tanığa sıcaklık, giysi ve doku sormak, yazara göre daha çok anı açar'},
              {'on': 'Toplantı vakası', 'arka': 'İşitsel patronu “herkes net duydu, iyi ifade ettiniz” gibi işitsel cümlelerle toparlamak'},
              {'on': 'Çevrim içi tercih', 'arka': "Hughes'a göre sosyal medya paylaşımları da duyusal tercihi ele verir"},
              {'on': 'İşitsel evre alıştırması', 'arka': "Bir podcast'i yalnızca konuğun duyusal tercihini bulmak için dinlemek"},
              {'on': '21. hafta görevi', 'arka': 'Yalnızca duyusal kelimeleri dinlemek; Emma Stone alıntısında tercihi bulmak'},
              {'on': 'Türkçe kinestetik ifade', 'arka': '“İçime sinmedi”, “ağır geldi”, “sağlam bir temel”'},
              {'on': "PRS'nin bilimsel durumu", 'arka': 'Kelime ya da göz yönüyle PRS saptanabildiğine dair anlamlı destek bulunamadı'}],
  'gorsel_sorular': [{'gorsel': 'g_yukari',
                      'kirp': [0, 0, 1, 1],
                      'soru': "Klasik NLP'ye göre yukarı yöndeki bakışlar (sağ ya da sol üst) hangi temsil sistemiyle ilişkilendirilir?",
                      'secenekler': ['İşitsel sistemle', 'Görsel sistemle', 'Kinestetik sistemle', 'İç konuşmayla'],
                      'dogru': 1,
                      'aciklama': 'Haritanın iki üst köşesi görsel kanala ayrılır (Vr ve Vc). Bu resimde gözler tam yukarı bakıyor; harita '
                                  "köşeleri tanımlasa da üst bölge görseldir. Bu bir NLP iddiasıdır; PRS'nin göz yönüyle saptanabildiği "
                                  'araştırmalarda desteklenmedi.'},
                     {'gorsel': 'g_kisi_sag_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': "NLP'ye göre bu bakış hangi temsil sisteminin işareti sayılır?",
                      'secenekler': ['Görsel', 'İşitsel', 'Kinestetik', 'Hiçbiri; nötr bakıştır'],
                      'dogru': 2,
                      'aciklama': 'Gözler izleyenin soluna ve aşağı kaymış: kişinin kendi sağ altı. Klasik harita burayı K (duygu, beden '
                                  'hissi) olarak tanımlar. Aynalama kuralını unutma; ayrıca bu bir iddiadır, kanıtlanmış değil.'},
                     {'gorsel': 'g_kisi_sol',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir NLP uygulayıcısı bu yatay bakışı görünce hangi temsil sistemini düşünür?',
                      'secenekler': ['İşitsel', 'Kinestetik', 'Görsel', 'İç ses'],
                      'dogru': 0,
                      'aciklama': 'Gözler izleyenin sağına, yatay: kişinin kendi solu. Orta hat işitsel kanaldır (kişinin solu Ar). Bu '
                                  'iddia araştırmalarda doğrulanmadı.'}]},
 {'id': 'ng03',
  'kitap': 'nlp',
  'bolum': 'NLP Göz Hareketleri',
  'baslik': 'Bilim ne diyor?',
  'alt': "PRS ve göz-yalan iddiası testte: Sharpley'den Wiseman 2012'ye",
  'ozet': "NLP'nin göz hareketleri ve tercih edilen temsil sistemi hakkındaki iddiaları 1980'lerden beri test ediliyor. Bu modülde "
          "Sharpley'in incelemelerini, Elich ve arkadaşlarının deneyini, Buckner ve arkadaşlarının kısmi bulgusunu, ABD Ulusal Araştırma "
          "Konseyi değerlendirmesini ve Wiseman ekibinin 2012'deki üç çalışmasını ayrıntılı öğreniyorsun. Sonunda inancın neden sürdüğünü "
          '(yanıltıcı korelasyon) ve göz okumayı sorumlu biçimde nasıl kullanacağını göreceksin.',
  'dersler': [{'baslik': 'Test edilen iddialar neydi?',
               'metin': 'Bilimsel tartışmayı anlamak için önce iddiaları ayırmak gerekir. Birinci iddia: göz yönü, kişinin o an hangi tür '
                        'bilgiye eriştiğini gösterir (Vr, Vc, Ar, Ac, K, Ad). İkinci iddia: her insanın bir tercih edilen temsil sistemi '
                        '(PRS) vardır ve bu tercih hem kelime seçiminden hem göz yönünden saptanabilir. Üçüncüsü ise popüler bir türevdir: '
                        'sağ elini kullanan biri kendi sağ üstüne (Vc, kurgu) bakıyorsa yalan söylüyor, sol üstüne (Vr, hatırlama) '
                        'bakıyorsa doğruyu söylüyordur. Bu üçüncü iddia klasik NLP haritasının yalan tespitine uygulanmış halidir ve '
                        'özellikle ayrı test edilmiştir. Araştırmalara bakarken hangi iddianın test edildiğine dikkat etmek, sonuçları '
                        'doğru yorumlamanın anahtarıdır.',
               'noktalar': ['İddia 1: göz yönü erişilen bilgi türünü gösterir',
                            'İddia 2: PRS vardır; kelime ve gözden saptanabilir',
                            'İddia 3 (popüler): sağ üst = yalan, sol üst = doğru',
                            'Her çalışmada hangi iddianın test edildiğine bak'],
               'gorseller': ['harita']},
              {'baslik': "Sharpley (1984, 1987): PRS'ye destek bulunamadı",
               'metin': "Christopher Sharpley 1984 ve 1987'de PRS üzerine yapılmış araştırmaları gözden geçirdi. İncelemelerin sonucu "
                        'açıktı: tercih edilen temsil sisteminin ne kelime seçiminden ne de göz yönünden güvenilir biçimde '
                        "saptanabildiğine dair anlamlı destek bulunamadı. Bu önemli bir bulgudur, çünkü PRS fikri NLP'nin iletişim ve uyum "
                        'tekniklerinin önemli bir dayanağıdır. Bu, insanların duyusal kelimeler kullanmadığı anlamına gelmez; sadece bu '
                        'kelimelerden ya da gözlerden kişiye sabit bir “tercih” etiketi yapıştırmanın desteklenmediği anlamına gelir.',
               'noktalar': ['Sharpley incelemeleri: 1984 ve 1987',
                            'PRS kelime seçimiyle saptanamadı',
                            'PRS göz yönüyle de saptanamadı',
                            'İnsanlar duyusal kelime kullanır; ama sabit etiket desteksiz'],
               'gorseller': []},
              {'baslik': 'Elich, Thompson ve Miller (1985): göz ve yüklemler',
               'metin': "Elich, Thompson ve Miller 1985'te göz hareketlerini ve kişilerin kullandığı yüklemleri, yani duyusal fiil ve "
                        "sıfatları birlikte test etti. Amaç, NLP'nin öne sürdüğü gibi göz yönü ile kullanılan duyusal dil arasında tutarlı "
                        'bir eşleşme olup olmadığını görmekti. Sonuç: bu eşleşmeye destek bulunamadı. Yani biri görsel kelimeler '
                        "kullandığında gözlerinin haritanın görsel bölgesine gittiği gösterilemedi. Bu çalışma, göz haritası ile PRS'nin "
                        'birbirini tamamladığı fikrine doğrudan bir darbedir.',
               'noktalar': ['Elich, Thompson & Miller, 1985',
                            'Test edilen: göz hareketi + kullanılan yüklemler',
                            'Sonuç: destek yok',
                            'Göz haritası ile duyusal dil eşleşmesi gösterilemedi'],
               'gorseller': []},
              {'baslik': 'Buckner ve arkadaşları (1987): kısmi destek',
               'metin': "Tablo tamamen tek renk değildir. Buckner ve arkadaşları 1987'de göz hareketlerinin o anki düşüncenin görsel ve "
                        'işitsel bileşenlerine işaret edebileceğini buldu. Ama aynı çalışma kinestetik bileşen için böyle bir ilişki '
                        'bulamadı. Bu yüzden sonuç “kısmi destek” olarak özetlenir. Bu bulgu, gözlerin düşünceyle tamamen ilgisiz '
                        "olmadığını ama NLP'nin altı konumlu haritasının olduğu gibi doğrulanmadığını gösterir. Dürüst bir okuma hem "
                        'olumlu hem olumsuz sonuçları birlikte görmeyi gerektirir.',
               'noktalar': ['Buckner ve ark., 1987',
                            'Görsel ve işitsel bileşen: işaret edebilir',
                            'Kinestetik bileşen: ilişki yok',
                            'Sonuç: kısmi destek, haritanın tamamı değil'],
               'gorseller': []},
              {'baslik': 'ABD Ulusal Araştırma Konseyi / Druckman (1988)',
               'metin': "1988'de ABD Ulusal Araştırma Konseyi (National Research Council) için Druckman'ın yürüttüğü değerlendirme de "
                        "NLP'yi ele aldı. Değerlendirme, erken NLP metinlerinde öne sürülen PRS etkisine çok az destek bulunduğu sonucuna "
                        'vardı. Bu, tek bir laboratuvarın değil, kurumsal düzeyde yapılmış bir gözden geçirmenin vardığı yargıdır. '
                        "Sharpley'in incelemeleriyle birlikte okunduğunda, PRS fikrinin 1980'lerin sonunda zayıf kanıt temeline sahip "
                        'olduğu açıkça görülür.',
               'noktalar': ['Druckman / ABD Ulusal Araştırma Konseyi, 1988',
                            'Erken NLP metinlerindeki PRS etkisine çok az destek',
                            'Kurumsal düzeyde bir değerlendirme',
                            'Sharpley ile aynı yönde sonuç'],
               'gorseller': []},
              {'baslik': 'Wiseman ve ark. (2012), Çalışma 1: yalan söylerken gözler',
               'metin': "Richard Wiseman, Caroline Watt, Leanne ten Brinke, Stephen Porter, Sara-Louise Couper ve Calum Rankin 2012'de "
                        "PLoS ONE dergisinde “The Eyes Don't Have It” başlıklı makaleyi yayımladı. Makale doğrudan göz-yalan iddiasını üç "
                        'çalışmayla test etti. Birinci çalışmada 32 sağ elini kullanan katılımcı bazı sorulara yalan, bazılarına doğru '
                        'cevap verdi ve göz hareketleri kaydedildi. NLP iddiası doğru olsaydı yalan söylerken sağ üste, doğruyu söylerken '
                        'sol üste daha çok bakmaları gerekirdi. Sonuç: sağ üst ve sol üst bakışlarda yalan ile doğru arasında fark '
                        'bulunmadı.',
               'noktalar': ["Makale: “The Eyes Don't Have It”, PLoS ONE, 2012",
                            'Yazarlar: Wiseman, Watt, ten Brinke, Porter, Couper, Rankin',
                            'Çalışma 1: 32 sağ elini kullanan katılımcı',
                            'Yalan ile doğru arasında yukarı bakışlarda fark yok'],
               'gorseller': []},
              {'baslik': 'Wiseman ve ark. (2012), Çalışma 2: kuralı öğrenmek işe yarıyor mu?',
               'metin': 'İkinci çalışma şu soruyu sordu: NLP göz kuralını öğrenen biri yalanı daha iyi yakalayabilir mi? 50 katılımcının '
                        "21'ine NLP'nin göz-yalan kuralı öğretildi, 29'u kontrol grubunda kaldı. Herkes 32 videoyu izleyip yalan mı doğru "
                        "mu olduğunu değerlendirdi. Sonuç: iki grup da şans düzeyinde kaldı, yani 32 videonun yaklaşık 16'sını doğru "
                        'bildi. Üstelik kuralı öğrenen grup kendine daha fazla güvenmedi; iki grubun güveni aynıydı. Kısacası kuralı '
                        'bilmek yalan yakalama başarısını artırmadı.',
               'noktalar': ['50 katılımcı: 21 kural öğrenen, 29 kontrol',
                            '32 video değerlendirildi',
                            'İki grup da şans düzeyinde: ~16/32',
                            'Güven düzeyleri de aynı'],
               'gorseller': []},
              {'baslik': 'Wiseman ve ark. (2012), Çalışma 3: gerçek, yüksek riskli yalanlar',
               'metin': 'Laboratuvar yalanlarının düşük riskli olduğu itirazına karşı üçüncü çalışma gerçek hayattan videolar kullandı: '
                        "kayıp bir yakını için kamuoyuna çağrı yapan 52 kişinin kayıtları. Bunların 26'sının sonradan yalan söylediği, "
                        "26'sının samimi olduğu biliniyordu. Araştırmacılar bu iki gruptaki yukarı bakışları karşılaştırdı. Sonuç yine "
                        "aynıydı: yalancılar ile samimi olanlar arasında yukarı bakışlarda fark yoktu. Üç çalışmanın ortak sonucu: NLP'nin "
                        'göz yönüyle yalan tespiti iddiası desteklenmedi.',
               'noktalar': ['52 gerçek, yüksek riskli kayıp yakını çağrısı videosu',
                            '26 yalancı, 26 samimi',
                            'Yukarı bakışlarda fark yok',
                            'Ortak sonuç: göz-yalan iddiası desteklenmedi'],
               'gorseller': []},
              {'baslik': 'İnanç neden sürüyor? Yanıltıcı korelasyon',
               'metin': 'Wiseman ve arkadaşları, kanıt olmamasına rağmen bu inancın neden yaygın kaldığına da bir açıklama önerdi: '
                        'yanıltıcı korelasyon (illusory correlation). İnsan, kurala uyan örnekleri, mesela yalan söylerken sağ üste bakan '
                        'birini, kolayca hatırlar. Uymayan örnekleri, yani doğruyu söylerken sağ üste bakan ya da yalan söylerken hiç '
                        'yukarı bakmayan kişileri ise unutur. Böylece zihinde var olmayan bir ilişki güçlenir. Bunu kendinde fark etmenin '
                        'yolu, yalnızca isabetleri değil, ıskaları da kaydetmektir. Bir gözlem defteri tutup her tahmininin sonucunu '
                        'yazarsan, beynin seçici hafızasına karşı en iyi korumayı kurarsın.',
               'noktalar': ['Yanıltıcı korelasyon (illusory correlation)',
                            'Uyan örnekler hatırlanır, uymayanlar unutulur',
                            'Var olmayan ilişki zihinde güçlenir',
                            'Korunma: isabetleri ve ıskaları birlikte kaydetmek'],
               'gorseller': []},
              {'baslik': 'Hughes da aynı yerde: yön değil, kişiye özgü sapma',
               'metin': "Chase Hughes da Six-Minute X-Ray'de, belli bir yöne bakışın uydurma anıları ya da yalanı gösterdiği inancının "
                        'güvenilmez bulunduğunu açıkça yazar ve CSI gibi dizilerin bile bu yanılgıya düştüğünü söyler. Onun önerdiği '
                        'yaklaşım, sabit bir harita yerine kişinin kendi temel çizgisini (Eye Home) bulmak ve ondan sapmaları izlemektir. '
                        'Bu, NLP eğitmenlerinin “kalibre et” uyarısıyla da örtüşür. Ancak şunu net tut: sapma tek başına yalan kanıtı '
                        'değildir. Hughes bile sapmayı “olası” aldatma, şüphe ya da uydurma işareti olarak sunar ve güçlü duygusal '
                        'anıların gözleri aşağı çektiğini, görsel bilginin farklı bir yöne bakış getirebileceğini hatırlatır. Bu bölümde '
                        'Eye Home yaklaşımının kendisinin araştırmayla test edildiğine dair bir kaynak da verilmez; bu yüzden sapmayı her '
                        'zaman bağlamla ve başka gözlemlerle birlikte değerlendir.',
               'noktalar': ['Hughes: yön-yalan inancı güvenilmez bulundu',
                            'Alternatifi: kişiye özgü temel çizgi ve sapma',
                            'Sapma = soru işareti, kanıt değil',
                            'Bağlam ve birden fazla gözlem şart'],
               'gorseller': []},
              {'baslik': 'Sorumlu kullanım: neyi yaparsın, neyi yapmazsın?',
               'metin': 'Bu modülden çıkan pratik ders basit. Göz yönünden birinin yalan söylediğine ya da “görsel bir insan” olduğuna '
                        'karar vermezsin. Göz hareketlerini, kişinin o an düşündüğünü ya da bir şeyi hatırlamaya çalıştığını gösteren '
                        "genel bir işaret olarak görebilirsin; Buckner'ın kısmi bulgusu da gözlerle düşünce arasında tamamen kopuk olmayan "
                        'bir ilişkiye işaret eder. Bir değişiklik fark ettiğinde bunu yargı değil merak sebebi say: soruyu açarsın, '
                        'bağlamı sorarsın, başka işaretlere bakarsın. İş görüşmesi, ilişki ya da hukuki bir durum gibi sonuçları ciddi '
                        'olan yerlerde göz hareketini kanıt gibi kullanmak hem bilimsel olarak hatalı hem de karşındakine haksızlıktır.',
               'noktalar': ['Göz yönünden yalan ya da sabit tip etiketi çıkarma',
                            'Göz hareketi = düşünme/hatırlama sürecinin genel işareti',
                            'Değişiklik = merak ve soru sebebi, yargı değil',
                            'Ciddi kararlarda göz hareketini kanıt sayma'],
               'gorseller': []}],
  'puf': ["Bir videoda “bakın, sağ üste baktı, yalan!” yorumu duyduğunda Wiseman 2012'nin üç çalışmasını hatırla: fark bulunamadı.",
          'Kendi tahminlerini bir deftere yaz ve sonradan doğru mu yanlış mı çıktığını işaretle; yanıltıcı korelasyonun panzehiri budur.',
          'Bir araştırma okurken önce hangi iddianın test edildiğini belirle: erişim türü mü, PRS mi, yalan mı?',
          '“Kısmi destek” ile “tam destek” arasındaki farkı kaçırma: Buckner görsel ve işitsel bileşende bir işaret buldu, kinestetikte '
          'bulamadı.',
          'Göz kuralını öğrenmek yalan yakalamayı iyileştirmiyor; bu yüzden kendine aşırı güven duyma.',
          'Birine “sen kesin görselsin” demek yerine konuşmasında hangi kelimeleri sevdiğini merak et; etiket koyma.',
          'Sapma gördüğünde içinden “neden?” diye sor, “yalan” deme.',
          'Önemli bir kararı tek bir sözsüz işarete dayandırma; birden fazla gözlem ve bağlam topla.',
          "Laboratuvar sonuçlarına “ama gerçek hayatta farklıdır” itirazını Wiseman'ın gerçek kayıp yakını çağrıları çalışması karşıladı.",
          "Hughes'un Eye Home yaklaşımını bir gözlem çerçevesi olarak kullan, bir yalan makinesi olarak değil.",
          'Bir eğitmen göz-yalan kuralını kesin bilgi gibi sunuyorsa ondan kaynak iste.',
          'Gözlerin düşünceyle ilgisi olabilir; ama bu, gözlerin içeriği ya da doğruluğu söylediği anlamına gelmez.'],
  'senaryolar': [{'durum': "Bir arkadaşın, bir sevgilinin kendi sağ üstüne bakarak “dün akşam evdeydim” dediğini anlatıyor ve “NLP'ye göre "
                           'kesin yalan” diyor.',
                  'soru': 'En sağlam bilimsel cevap hangisi?',
                  'secenekler': ["Haklısın; sağ üst bakış Wiseman'a göre yalanın kanıtıdır",
                                 "Wiseman 2012'de yukarı bakışlarla yalan arasında fark çıkmadı",
                                 'Sol üste baksaydı yalan olurdu; sağ üst doğruyu gösterir',
                                 'Sadece solaklarda bu kural geçerli; sevgilin sağ elini kullanıyor'],
                  'dogru': 1,
                  'aciklama': 'Wiseman ve arkadaşlarının üç çalışmasında da yalan ile doğru arasında yukarı bakışlarda fark bulunamadı. '
                              'Tek bir bakıştan yalan sonucu çıkarılamaz.'},
                 {'durum': 'Bir şirkette eğitim veren biri, NLP göz kuralını öğrenen yöneticilerin yalanları çok daha iyi yakalayacağını '
                           'iddia ediyor.',
                  'soru': 'Bu iddiayı hangi bulgu doğrudan sınamıştır?',
                  'secenekler': ["Sharpley'in 1984'teki PRS incelemesi",
                                 "Druckman'ın 1988 tarihli NRC değerlendirmesi",
                                 'Wiseman 2012, Çalışma 2: kuralı öğrenen grup da şans düzeyinde',
                                 "Buckner 1987'nin görsel ve işitsel bileşen bulgusu"],
                  'dogru': 2,
                  'aciklama': "Wiseman'ın ikinci çalışmasında kuralı öğrenen 21 kişi ile 29 kişilik kontrol grubu da şans düzeyinde "
                              '(~16/32) kaldı ve güvenleri aynıydı.'},
                 {'durum': 'Biri, laboratuvar yalanlarının önemsiz olduğunu, gerçek ve yüksek riskli yalanlarda NLP göz kuralının işe '
                           'yarayacağını söylüyor.',
                  'soru': 'Bu itiraza en uygun cevap hangisi?',
                  'secenekler': ['Wiseman 52 gerçek kayıp yakını çağrısında da fark bulmadı',
                                 'Haklı; gerçek yalanlar hiç araştırılmadı, bu yüzden bilmiyoruz',
                                 'Gerçek yalanlarda gözler her zaman aşağı bakar, yukarı değil',
                                 'Buckner gerçek yalanlarda kinestetik bir fark buldu'],
                  'dogru': 0,
                  'aciklama': "Wiseman'ın üçüncü çalışması gerçek, yüksek riskli kayıp yakını çağrılarını (26 yalancı, 26 samimi) inceledi "
                              've yukarı bakışlarda fark bulmadı.'},
                 {'durum': 'Bir tanıdığın, “Ben bu kuralı yıllardır kullanıyorum, kaç yalancıyı gözlerinden yakaladım!” diyor; örnek '
                           'olarak hep tuttuğu durumları anlatıyor.',
                  'soru': 'Bu durumu en iyi açıklayan kavram hangisi?',
                  'secenekler': ['Kalibrasyon başarısı', 'Temel çizgi sapması', 'Duyusal uyum', 'Yanıltıcı korelasyon'],
                  'dogru': 3,
                  'aciklama': 'Kurala uyan örnekler hatırlanıp uymayanlar unutulunca var olmayan bir ilişki güçlü görünür. Wiseman ekibi '
                              'inancın bu yanıltıcı korelasyonla sürdüğünü öne sürdü.'},
                 {'durum': 'Bir iş görüşmesinde aday, en büyük başarısını anlatırken bir anda gözlerini daha önce hiç bakmadığı bir yöne '
                           'kaydırıyor.',
                  'soru': 'Sorumlu bir gözlemci ne yapar?',
                  'secenekler': ['Adayın yalan söylediğini not edip elemeye karar verir',
                                 'Bunu bir soru işareti sayar; konuyu açan sorular sorar ve bağlama bakar',
                                 'Adayın görsel tip olduğunu belirleyip görsel sorular sorar',
                                 'Göz hareketini önemsemez, çünkü gözlerin düşünceyle hiçbir ilgisi yoktur'],
                  'dogru': 1,
                  'aciklama': 'Sapma bir merak sebebidir, kanıt değildir. Sorumlu yaklaşım soruyu açmak, bağlamı ve başka işaretleri '
                              'birlikte değerlendirmektir.'},
                 {'durum': 'Bir öğrenci, Buckner ve arkadaşlarının 1987 bulgusunu “NLP haritası tamamen doğrulandı” diye özetliyor.',
                  'soru': 'Bu özeti nasıl düzeltirsin?',
                  'secenekler': ['Doğru; Buckner altı konumun hepsini doğruladı',
                                 'Buckner hiçbir ilişki bulamadı; tamamen olumsuz bir sonuç',
                                 'Görsel ve işitselde işaret buldu, kinestetikte bulamadı: kısmi destek',
                                 'Buckner yalnızca yalan tespitini test etti ve olumlu sonuç aldı'],
                  'dogru': 2,
                  'aciklama': 'Buckner ve ark. göz hareketlerinin görsel ve işitsel bileşenlere işaret edebileceğini buldu ama kinestetik '
                              'için bulamadı; bu kısmi destektir, haritanın tamamının doğrulanması değil.'},
                 {'durum': "Hughes'un Eye Home yaklaşımını öğrenen biri, “Artık sapma görürsem kesin yalan derim, çünkü bu NLP değil, "
                           'kişiye özgü” diyor.',
                  'soru': 'En doğru uyarı hangisi?',
                  'secenekler': ['Sapma da tek başına kanıt değil; duygusal anılar ve bilgi türü yönü değiştirebilir',
                                 'Haklı; kişiye özgü temel çizgiden sapma yalanın kesin kanıtıdır',
                                 'Eye Home yalnızca solak kişilerde işe yarar, sağ elini kullananlarda değil',
                                 'Eye Home bilimsel olarak NLP haritasından çok daha kesin kanıtlanmıştır'],
                  'dogru': 0,
                  'aciklama': 'Hughes bile sapmayı “olası” işaret olarak sunar; güçlü duygusal anıların gözleri aşağı çektiğini ve görsel '
                              'bilginin farklı bir yön getirebileceğini söyler. Bölümde yaklaşımın test edildiğine dair kaynak da '
                              'verilmez.'}],
  'sorular': [{'soru': "Sharpley'in 1984 ve 1987 incelemelerinin PRS hakkındaki sonucu nedir?",
               'secenekler': ['Göz yönüyle saptanabilir ama kelimeyle saptanamaz',
                              'Kelimeyle saptanabilir ama göz yönüyle saptanamaz',
                              'Ne kelimeyle ne göz yönüyle anlamlı destek bulundu',
                              'Her ikisiyle de güçlü biçimde doğrulandı'],
               'dogru': 2,
               'aciklama': "Sharpley'in incelemelerinde PRS için ne kelime seçiminde ne göz yönünde anlamlı destek bulunamadı.",
               'zorluk': 2},
              {'soru': 'Elich, Thompson ve Miller (1985) neyi test etti?',
               'secenekler': ['Göz hareketleri ile kullanılan yüklemleri',
                              'Göz kırpma hızı ile stres düzeyini',
                              'Göz bebeği büyüklüğü ile çekiciliği',
                              'Yalan söylerken ses tonu değişimini'],
               'dogru': 0,
               'aciklama': 'Bu çalışma göz hareketlerini ve kişilerin kullandığı duyusal yüklemleri birlikte test etti; destek bulamadı.',
               'zorluk': 2},
              {'soru': 'Buckner ve arkadaşlarının (1987) bulgusu hangisidir?',
               'secenekler': ['Altı konumun tamamı doğrulandı',
                              'Görsel ve işitselde işaret var, kinestetikte yok',
                              'Gözler yalnızca kinestetik bileşene işaret eder',
                              'Göz hareketi ile düşünce arasında hiçbir ilişki yok'],
               'dogru': 1,
               'aciklama': 'Buckner ve ark. görsel ve işitsel bileşen için işaret buldu, kinestetik için bulamadı; bu kısmi destektir.',
               'zorluk': 2},
              {'soru': "ABD Ulusal Araştırma Konseyi için Druckman'ın (1988) değerlendirmesi PRS hakkında ne dedi?",
               'secenekler': ['Güçlü destek buldu', 'Yalnızca solaklarda destek buldu', 'Değerlendirme yapmadı', 'Çok az destek buldu'],
               'dogru': 3,
               'aciklama': 'Değerlendirme, erken NLP metinlerindeki PRS etkisine çok az destek olduğu sonucuna vardı.',
               'zorluk': 2},
              {'soru': 'Wiseman ve arkadaşlarının 2012 makalesinin adı nedir?',
               'secenekler': ["The Eyes Don't Have It", 'Frogs into Princes', 'The Structure of Magic', 'Eyes as Windows'],
               'dogru': 0,
               'aciklama': "Makale PLoS ONE'da “The Eyes Don't Have It” başlığıyla yayımlandı.",
               'zorluk': 2},
              {'soru': "Wiseman 2012'nin birinci çalışmasında kaç sağ elini kullanan katılımcı vardı?",
               'secenekler': ['21', '32', '50', '52'],
               'dogru': 1,
               'aciklama': 'Birinci çalışmada 32 sağ elini kullanan katılımcı yalan ve doğru cevaplar verdi.',
               'zorluk': 3},
              {'soru': "Wiseman 2012, Çalışma 1'in sonucu nedir?",
               'secenekler': ['Yalancılar daha çok sağ üste baktı',
                              'Yalancılar daha çok sol üste baktı',
                              'Yukarı bakışlarda yalan/doğru farkı yok',
                              'Yalancılar neredeyse hiç yukarı bakmadı'],
               'dogru': 2,
               'aciklama': 'Sağ üst ve sol üst bakışlarda yalan ile doğru arasında fark bulunmadı.',
               'zorluk': 1},
              {'soru': "Wiseman 2012, Çalışma 2'de kaç kişiye NLP göz kuralı öğretildi?",
               'secenekler': ['29', '32', '50', '21'],
               'dogru': 3,
               'aciklama': "50 katılımcının 21'ine kural öğretildi; 29'u kontrol grubundaydı.",
               'zorluk': 3},
              {'soru': "Wiseman 2012, Çalışma 2'de grupların başarısı nasıldı?",
               'secenekler': ['İkisi de şans düzeyinde, ~16/32',
                              'Kuralı öğrenenler 28/32 doğru bildi',
                              'Kontrol grubu çok daha başarılıydı',
                              'Kuralı öğrenenler daha emin ve isabetliydi'],
               'dogru': 0,
               'aciklama': 'İki grup da şans düzeyinde kaldı (~16/32) ve güven düzeyleri aynıydı.',
               'zorluk': 2},
              {'soru': "Wiseman 2012, Çalışma 2'de grupların güven düzeyi için ne bulundu?",
               'secenekler': ['Kuralı öğrenenler çok daha güvenliydi',
                              'İki grubun güveni aynıydı',
                              'Kontrol grubu kendine hiç güvenmedi',
                              'Güven ölçülmedi'],
               'dogru': 1,
               'aciklama': 'Kuralı öğrenmek ne isabeti ne de güveni değiştirdi; iki grubun güveni aynıydı.',
               'zorluk': 2},
              {'soru': "Wiseman 2012, Çalışma 3'te hangi tür videolar incelendi?",
               'secenekler': ['Laboratuvarda çekilmiş oyunculu sahneler',
                              'Televizyon yarışması kayıtları',
                              'Kayıp yakını için yapılan gerçek kamuoyu çağrıları',
                              'Sorgu odası kamera kayıtları'],
               'dogru': 2,
               'aciklama': '52 gerçek, yüksek riskli kayıp yakını çağrısı videosu incelendi: 26 yalancı, 26 samimi.',
               'zorluk': 2},
              {'soru': "Çalışma 3'teki 52 videonun dağılımı nasıldı?",
               'secenekler': ['32 yalancı, 20 samimi', '21 yalancı, 31 samimi', '16 yalancı, 36 samimi', '26 yalancı, 26 samimi'],
               'dogru': 3,
               'aciklama': 'Videoların yarısı yalancılara, yarısı samimi kişilere aitti: 26 ve 26.',
               'zorluk': 3},
              {'soru': 'Wiseman ekibine göre göz-yalan inancı neden sürüyor?',
               'secenekler': ['Yanıltıcı korelasyon yüzünden',
                              'Kanıtların gizlenmesi yüzünden',
                              'Solakların çok olması yüzünden',
                              'Göz kırpma hızının etkisi yüzünden'],
               'dogru': 0,
               'aciklama': 'Uyan örnekleri hatırlayıp uymayanları unutmak, var olmayan bir ilişkiyi güçlü gösterir: yanıltıcı korelasyon.',
               'zorluk': 2},
              {'soru': 'Yanıltıcı korelasyona karşı en iyi korunma yolu hangisi?',
               'secenekler': ['Yalnızca çarpıcı örnekleri hatırlamak',
                              'İsabetleri ve ıskaları birlikte kaydetmek',
                              'Kuralı daha çok kişiye öğretmek',
                              'Yalnızca kendi sezgine güvenmek'],
               'dogru': 1,
               'aciklama': 'Tahminlerin hepsini sonuçlarıyla birlikte kaydetmek seçici hafızanın etkisini azaltır.',
               'zorluk': 2},
              {'soru': "Hughes Six-Minute X-Ray'de göz yönü ile yalan arasındaki popüler inanç hakkında ne der?",
               'secenekler': ['Kesin olarak doğrulandığını',
                              'Yalnızca polislerde işe yaradığını',
                              'Güvenilmez bulunduğunu',
                              'Hiç değinmez'],
               'dogru': 2,
               'aciklama': 'Hughes bu inancın güvenilmez bulunduğunu yazar ve CSI gibi dizilerin bile bu yanılgıya düştüğünü söyler.',
               'zorluk': 1},
              {'soru': "Hughes'un sabit harita yerine önerdiği yaklaşım nedir?",
               'secenekler': ['Göz bebeği ölçümünü her soruda yapmak',
                              'Yalnızca kişinin el tercihine bakmak',
                              'Ses tonundaki titremeyi analiz etmek',
                              'Kişiye özgü temel çizgi ve ondan sapma'],
               'dogru': 3,
               'aciklama': "Hughes kişinin Eye Home'unu (temel çizgisini) bulup ondan sapmaları izlemeyi önerir.",
               'zorluk': 1},
              {'soru': 'Temel çizgiden sapma hakkında en doğru ifade hangisi?',
               'secenekler': ['Bir soru işaretidir; bağlam ve başka gözlem gerekir',
                              'Yalanın kesin ve tek başına yeterli kanıtıdır',
                              'Yalnızca solaklarda anlam taşır',
                              'Hiçbir bilgi vermez, tamamen gürültüdür'],
               'dogru': 0,
               'aciklama': 'Hughes bile sapmayı “olası” işaret olarak sunar; tek başına kanıt değildir.',
               'zorluk': 2},
              {'soru': 'Wiseman 2012 makalesinin üç çalışmasının ortak sonucu nedir?',
               'secenekler': ['Göz-yalan iddiası yalnızca gerçek yalanlarda doğrulandı',
                              "NLP'nin göz-yalan iddiası desteklenmedi",
                              'Kuralı öğrenmek yalan yakalamayı iki katına çıkardı',
                              'Sol üst bakış doğruluğun güvenilir işaretidir'],
               'dogru': 1,
               'aciklama': 'Üç çalışmada da göz yönü ile yalan arasında bir ilişki bulunamadı.',
               'zorluk': 1},
              {'soru': 'Buckner 1987 bulgusundan çıkarılabilecek en dengeli sonuç hangisi?',
               'secenekler': ['Gözler düşünceyle tamamen ilgisizdir',
                              'NLP haritası olduğu gibi doğrudur',
                              'İlişki olabilir, ama harita doğrulanmadı',
                              'Kinestetik konum en güvenilir olanıdır'],
               'dogru': 2,
               'aciklama': 'Görsel ve işitsel bileşende bir işaret bulundu; ama kinestetikte bulunamadı ve altı konumlu harita olduğu gibi '
                           'doğrulanmadı.',
               'zorluk': 3},
              {'soru': 'Hangisi PRS hakkındaki bilimsel bulgularla UYUMLUDUR?',
               'secenekler': ['PRS göz yönünden güvenilir biçimde okunur',
                              'PRS kelime seçiminden kesin olarak belirlenir',
                              "NRC değerlendirmesi PRS'yi güçlü buldu",
                              "PRS'ye dair anlamlı destek bulunamadı"],
               'dogru': 3,
               'aciklama': "Sharpley, Elich ve ark. ve NRC/Druckman değerlendirmeleri PRS'ye anlamlı destek bulamadı.",
               'zorluk': 2},
              {'soru': 'Bir araştırmayı okurken ilk sorman gereken soru hangisi?',
               'secenekler': ['Hangi iddia test edilmiş?',
                              'Yazarlar kaç kitap yazmış?',
                              'Çalışma hangi ülkede yapılmış?',
                              'Makale kaç sayfa?'],
               'dogru': 0,
               'aciklama': 'Erişim türü, PRS ve yalan iddiaları farklıdır; hangisinin test edildiğini bilmeden sonuç yorumlanamaz.',
               'zorluk': 1},
              {'soru': 'Wiseman 2012 makalesi hangi dergide yayımlandı?',
               'secenekler': ['Nature', 'PLoS ONE', 'Science', 'Psychological Bulletin'],
               'dogru': 1,
               'aciklama': "Makale PLoS ONE'da yayımlandı.",
               'zorluk': 3}],
  'kartlar': [{'on': 'Sharpley (1984, 1987)', 'arka': 'PRS için ne kelime seçiminde ne göz yönünde anlamlı destek bulunamadı'},
              {'on': 'Elich, Thompson & Miller (1985)', 'arka': 'Göz hareketi ve kullanılan yüklemleri test etti; destek yok'},
              {'on': 'Buckner ve ark. (1987)',
               'arka': 'Gözler görsel ve işitsel bileşene işaret edebilir, kinestetiğe değil: kısmi destek'},
              {'on': 'Druckman / NRC (1988)', 'arka': 'Erken NLP metinlerindeki PRS etkisine çok az destek'},
              {'on': "“The Eyes Don't Have It”", 'arka': 'Wiseman ve ark., 2012, PLoS ONE; göz-yalan iddiasını 3 çalışmayla test etti'},
              {'on': 'Wiseman 2012 yazarları', 'arka': 'Wiseman, Watt, ten Brinke, Porter, Couper, Rankin'},
              {'on': 'Çalışma 1', 'arka': '32 sağ elini kullanan katılımcı; yukarı bakışlarda yalan/doğru farkı yok'},
              {'on': 'Çalışma 2', 'arka': '50 kişi (21 kural öğrenen, 29 kontrol), 32 video; iki grup da ~16/32, güven aynı'},
              {'on': 'Çalışma 3', 'arka': '52 gerçek kayıp yakını çağrısı (26 yalancı, 26 samimi); yukarı bakışlarda fark yok'},
              {'on': 'Wiseman 2012 ortak sonucu', 'arka': "NLP'nin göz-yalan iddiası desteklenmedi"},
              {'on': 'Yanıltıcı korelasyon', 'arka': 'Uyan örnekleri hatırlayıp uymayanları unutarak var olmayan bir ilişkiye inanmak'},
              {'on': 'Yanıltıcı korelasyona karşı', 'arka': 'İsabetleri ve ıskaları birlikte kaydet'},
              {'on': "Hughes'un göz-yalan yorumu", 'arka': 'Bu inanç güvenilmez bulundu; CSI gibi diziler bile bu yanılgıya düştü'},
              {'on': "Hughes'un alternatifi", 'arka': 'Kişiye özgü temel çizgi (Eye Home) ve ondan sapma'},
              {'on': 'Sapma = ?', 'arka': 'Soru işareti; kanıt değil. Bağlam ve başka gözlemler gerekir'},
              {'on': 'Üç ayrı iddia', 'arka': '1) Göz yönü = erişim türü 2) PRS kelime/gözden saptanır 3) Sağ üst = yalan'},
              {'on': 'Kısmi destek nedir?', 'arka': 'Bir iddianın bazı parçaları desteklenir, tamamı desteklenmez (ör. Buckner 1987)'},
              {'on': 'Gerçek hayat itirazına cevap', 'arka': 'Wiseman Çalışma 3: gerçek, yüksek riskli yalanlarda da fark yok'},
              {'on': 'Sorumlu kullanım', 'arka': 'Göz hareketini yargı değil merak sebebi say; ciddi kararlarda kanıt olarak kullanma'},
              {'on': 'Kuralı öğrenmek işe yaradı mı?', 'arka': 'Hayır; ne isabeti ne güveni değiştirdi (Wiseman Çalışma 2)'}],
  'gorsel_sorular': [{'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir dizide dedektif, bu bakışı görünce şüphelinin yalan söylediğini ilan ediyor. Bilimsel bulgular bu '
                              'çıkarım için ne der?',
                      'secenekler': ["Wiseman 2012'ye göre bu bakış yalanın güçlü kanıtıdır",
                                     'Yukarı bakışlarla yalan arasında fark bulunamadı',
                                     'Bu bakış yalnızca solaklarda yalanı gösterir',
                                     'Buckner 1987 bu bakışı yalanla eşleştirdi'],
                      'dogru': 1,
                      'aciklama': 'Resimde kişi kendi sağ üstüne bakıyor (resimde kişinin sağı izleyenin solunda görünür). Klasik harita '
                                  "buna Vc der; popüler türev bunu yalan sayar. Ama Wiseman ve ark. 2012'nin üç çalışmasında yukarı "
                                  'bakışlarla yalan arasında fark bulunamadı.'},
                     {'gorsel': 'g_kisi_sol_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir arkadaşın bu bakışı görüp “sol üst, demek ki kesin doğru söylüyor” diyor. En doğru değerlendirme '
                              'hangisi?',
                      'secenekler': ['Doğru; sol üst bakış dürüstlüğün kanıtıdır',
                                     'Yanlış; sol üst bakış her zaman yalanı gösterir',
                                     'Bu bakış doğruluk hakkında güvenilir bilgi vermez',
                                     'Yalnızca göz kırpma hızıyla birlikte kesin kanıttır'],
                      'dogru': 2,
                      'aciklama': 'Resimde kişi kendi sol üstüne bakıyor (Vr iddiası). Wiseman 2012, yalan ile doğru arasında yukarı '
                                  'bakışlarda fark bulmadı; yani bu bakış ne yalanın ne doğruluğun kanıtıdır.'},
                     {'gorsel': 'g_kisi_sag_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'NLP haritası bu bakışı K (duygu) olarak etiketler. Buckner ve ark. (1987) bu konum için ne buldu?',
                      'secenekler': ['Kinestetik bileşen için bir ilişki bulamadı',
                                     'Kinestetik bileşeni en güçlü biçimde doğruladı',
                                     'Bu bakışın yalanı gösterdiğini buldu',
                                     'Bu konumu hiç incelemedi, yalnızca işitseli inceledi'],
                      'dogru': 0,
                      'aciklama': 'Resimde kişi kendi sağ alt köşesine bakıyor (resimde kişinin sağı izleyenin solunda). Buckner ve ark. '
                                  'görsel ve işitsel bileşende bir işaret buldu ama kinestetik bileşen için bulamadı.'}]},
 {'id': 'ng04',
  'kitap': 'nlp',
  'bolum': 'NLP Göz Hareketleri',
  'baslik': 'Six-Minute X-Ray ile göz okuma',
  'alt': "Hughes'un “Gözler” bölümü: kırpma hızı, GHT, Eye Home, göz kapağı hızı, göz bebeği, onay bakışı, kaş selamı",
  'ozet': "Chase Hughes, Six-Minute X-Ray'in 4. bölümünde gözlerin konuşma boyunca ne kadar çok şey ele verdiğini anlatır. Bu modülde "
          'bölümün tamamını öğreniyorsun: göz kırpma hızı ve sayma formülü, Gestural Hemispheric Tendency (GHT), Eye Home ve temel çizgi, '
          "duygusal anılarda aşağı bakış, Shutter Speed, göz bebeği, onay bakışları, kaş selamı ve Compass Notes not sistemi. Hughes'un "
          'iddialarını “yazara göre” çerçevesinde, NLP haritasından farkıyla birlikte ele alıyoruz.',
  'dersler': [{'baslik': 'Göz teması, değişimin önemi ve kırpma hızının değerleri',
               'metin': 'Hughes bölüme, konuşmaların çoğunda göz teması kurduğumuzu hatırlatarak başlar: uzmanlara göre konuşurken zamanın '
                        "yaklaşık %50'sinde, dinlerken %70'inde göz teması kurarız. Bu yüzden yalnızca gözleri incelemek bile yazara göre "
                        'odadaki herkesten fazla bilgi verir. İlk konu göz kırpma hızıdır (blink rate). Kitaba göre sohbetlerde tipik hız '
                        'dakikada dokuz civarındadır; on iki normal sayılır ve yirmiye kadar çıkması pek bir şey ifade etmez. Stresli '
                        'durumlarda dakikada yetmişe kadar çıkabilir; Hughes kendi SAT matematik sınavında hızının yetmişlerin üstünde '
                        'olduğunu tahmin eder. Sakin, odaklı, ilgili ya da rahatken ise dakikada üçe kadar düşebilir; sizi saran bir film '
                        'izlerken ya da büyüleyici bir sohbette olduğu gibi. Yazara göre bu değişim bilinç dışında olur ve kontrol etmesi '
                        'çok zordur; bu yüzden stres, rahatsızlık, ilgi ve odak için güvenilir bir göstergedir.',
               'noktalar': ['Göz teması: konuşurken ~%50, dinlerken ~%70 (uzmanlara göre)',
                            "Tipik hız ~9/dk; 12 normal; 20'ye kadar önemsiz",
                            "Stres: 70/dk'ya kadar çıkabilir",
                            "Sakinlik, odak, ilgi: 3/dk'ya kadar düşebilir",
                            'Bilinç dışı ve kontrolü zor (yazara göre)'],
               'gorseller': []},
              {'baslik': 'Sayma formülü ve sahada kırpma hızı',
               'metin': 'Hızı ölçmek istersen formül basit: kişiyle göz teması kurarken yaklaşık on beş saniye boyunca kaç kez kırptığını '
                        'say ve dörtle çarp. Kalabalık bir gruba konuşuyorsan göz teması kurduğun farklı kişilerdeki kırpmaları aynı on '
                        'beş saniyede sayıp dörtle çarparsın; bu sana tüm dinleyicinin ortalamasını verir. Ama Hughes saymak zorunda '
                        'olmadığını da söyler: sohbetin başında kişinin hızına bakıp “hızlı, orta ya da yavaş” diye karar ver, sonra '
                        'değişimleri izle. İlgisini çeken bir şeyden bahsettiğinde hızın yavaşladığını, stres ya da itiraz doğduğunda '
                        "hızlandığını görürsün. Kitaptaki pazarlık örneğinde imzalanan bir sözleşmeden söz edilince hız dakikada 12'den "
                        "60'a fırlar; ama bunun stres mi yoksa pazarlığı kaybetme korkusu mu olduğunu anlamak için bağlamı bilmen gerekir. "
                        'Hughes jüri danışmanlığında avukatlara, hikâyeye odaklanan jüri üyelerinde yavaş, duygusal anlatımda '
                        'etkilenenlerde hızlı kırpma aramayı öğretir; satışta da itirazları önceden görmeyi önerir. Pratik için ünlülerin '
                        'hassas konularda sıkıştırıldığı videoları izlemeyi tavsiye eder.',
               'noktalar': ['Formül: 15 saniyede kırpma sayısı × 4',
                            'Grupta: farklı kişilerdeki kırpmaları topla × 4 = ortalama',
                            'Pratik yol: başta hızlı/orta/yavaş diye etiketle, sonra değişimi izle',
                            'Yavaşlama = ilgi/odak; hızlanma = stres/itiraz',
                            'Değişimin nedeni için bağlam şart (12→60 sözleşme örneği)'],
               'gorseller': []},
              {'baslik': 'Yön-yalan inancı ve Gestural Hemispheric Tendency (GHT)',
               'metin': 'Hughes, internette ve polis dizilerinde dolaşan bir bilginin yanlış olduğunu söyler: belli bir yöne bakışın '
                        'uydurma anıları ya da yalanı gösterdiği inancı. Yazara göre CSI gibi diziler bile bu yanılgıya düştü ve bu yöntem '
                        'güvenilmez bulundu; ama uzmanlar göz hareketleriyle ilgili bazı alışkanlıkların güvenilir olduğunda anlaştı. '
                        "Bunlardan biri GHT'dir (Gestural Hemispheric Tendency, jestlerde yarım küre eğilimi). Hughes'a göre insanlar "
                        'olumlu ve olumsuz anılara farklı yönlere bakarak erişir: bir araba kazasını ya da hoşlanmadığı eski eşini anlatan '
                        'biri bir tarafa, harika bir tatili ya da sevdiği bir filmi anlatan biri diğer tarafa bakar. Üstelik konuşurken '
                        'genellikle aynı taraftaki eliyle jest yapar. Hughes el tercihi ile bakılan taraf arasında güçlü bir ilişki '
                        'görmediğini, herkesin farklı olduğunu söyler. Yazara göre konuşmanın ilk 60 saniyesinde kişinin olumlu bilgi için '
                        'hangi tarafı kullandığını belirleyebilirsin; bu bölümde GHT için ayrıca bir araştırma kaynağı gösterilmez.',
               'noktalar': ['Hughes: yön = yalan inancı güvenilmez bulundu',
                            'GHT: olumlu ve olumsuz anılar farklı taraflarda',
                            'Kişi aynı taraftaki eliyle jest yapar (yazara göre)',
                            "El tercihiyle güçlü ilişki yok (Hughes'un gözlemi)",
                            'İlk 60 saniyede belirlenebilir (yazara göre)'],
               'gorseller': []},
              {'baslik': "GHT'yi kullanmak: bayi örneği, olumsuz taraf ve not",
               'metin': "Hughes'un örneğinde yağmurlu bir sabah, kamyonet almak isteyen bir müşteri son alışverişindeki kötü deneyimi "
                        'anlatırken gözleri kendi soluna gidiyor ve sol eliyle küçük jestler yapıyor. Eleme yoluyla müşterinin '
                        '“sağ-olumlu” (right-positive) olduğu sonucuna varılıyor. Kapanışta satışçının fiziksel olarak müşterinin olumlu '
                        'tarafına kayması ve faydaları anlatırken o tarafta jest yapması öneriliyor; böylece müşterinin gözlerinin ve '
                        'bedeninin olumlu çağrışımlar yönüne gitmesi amaçlanıyor. Dikkat: kitaptaki yön ifadesi karışık; önce “senin sağın '
                        '(onun solu)” deniyor, ardından “onun sağ tarafına” kayıldığı söyleniyor. İlkeye göre karşısında oturan biri için '
                        'kişinin sağı senin solundadır. Hughes olumsuz tarafı da kullanmayı önerir: bir rakipten söz ederken ya da '
                        'terapide davranışını değiştirmesi gereken bir hastaya değişmemenin sonuçlarını anlatırken o tarafa eğilmek. Bu, '
                        'karşı tarafın farkında olmadığı çağrışımları yönlendirmeye dönük bir ikna taktiğidir; dürüst kullanım, önerinin '
                        "kendisinin karşı tarafın gerçekten işine yaradığı durumlarla sınırlıdır. Compass Notes'ta GHT “ght-lp” "
                        '(sol-olumlu) ya da “ght-rp” (sağ-olumlu) diye yazılır.',
               'noktalar': ['Olumsuz anı solda + sol el jesti → eleme ile sağ-olumlu',
                            'Kapanışta kişinin olumlu tarafına kay ve o tarafta jest yap (kitabın önerisi)',
                            'Kitabın örneğinde sağ-sol ifadesi karışık; ilke: kişinin sağı senin solun',
                            'Olumsuz taraf: rakip ya da istenmeyen sonuç anlatılırken (kitabın önerisi)',
                            'Not: ght-lp / ght-rp'],
               'gorseller': []},
              {'baslik': 'Eye Home: saat kadranı ve kendi üzerinde deneme',
               'metin': "Hughes'a göre bir şeyi hatırlarken ya da düşünürken insanlar belli bir yöne bakar. Yüzü bir saat kadranı gibi "
                        "düşün: müşterin bir saat boyunca her soruda gözlerini kendi sağına, Hughes'un ifadesiyle “onun saat üçüne” "
                        "götürüyorsa, onun Eye Home'u (göz yuvası) orasıdır. Eye Home, kişinin anı ve bilgi çağırırken genellikle baktığı "
                        'yerdir; ama farklı türde bilgiler farklı yönlere bakış getirebilir. Hughes başta buna pek inanmadığını, on kitap '
                        'yazmış davranış uzmanı arkadaşı Greg Hartley ile oturunca ikna olduğunu anlatır. Kendin dene: en sevdiğin '
                        'şarkının altıncı kelimesini düşün; gözlerin kıpırdadı mı? Şimdi evine en yakın alışveriş merkezini düşün; önünde '
                        'dururken sağdan üçüncü mağaza hangisi? Biri kelime belleği, diğeri büyük olasılıkla görsel bellek olduğu için '
                        'gözlerin iki soruda farklı yönlere gitmiş olabilir.',
               'noktalar': ['Eye Home = kişinin bilgi çağırırken genellikle baktığı yer',
                            'Yüz bir saat kadranı gibi düşünülür (Hughes: kişinin sağı = saat 3)',
                            'Farklı bilgi türleri farklı yön getirebilir',
                            "Hughes'u ikna eden: Greg Hartley",
                            "Deneme: şarkının 6. kelimesi ve AVM'de sağdan 3. mağaza"],
               'gorseller': []},
              {'baslik': 'Temel çizgi, sapma ve jüri seçimi transkripti',
               'metin': "Eye Home'u belirlediğinde aslında bir temel çizgi (baseline) çıkarmış olursun: kişinin normal koşullarda nasıl "
                        "davrandığı. Hughes'un örneğinde Eye Home'u saat üç olan bir müşteri kredi notu sorulunca gözlerini saat dokuza "
                        'kaydırıyor; bu, temel çizgiden bir sapmadır ve yazara göre olası aldatma, şüphe ya da uydurmaya işaret eder. '
                        'Kitaptaki hayali jüri seçimi transkriptinde Matilda Thompson adını sorulunca gözlerini hiç kıpırdatmaz, çünkü bu '
                        'kolay bilgi için zihnindeki “dosya memurunu” (file clerk) göndermesi gerekmez. Bölgede ne kadar yaşadığı, polis '
                        'hakkındaki düşünceleri ve günde kaç kişiyle ilgilendiği sorularında gözleri hep saat dokuza gider: demek ki Eye '
                        "Home'u saat dokuz. Aile içi şiddet mağduru olup olmadığı sorulunca ise gözleri önce saat üçe, sonra aşağı gider "
                        "ve “Ah, hayır. Hayır, olmadım” der. Hughes'a göre avukat bu önemli işareti kaçırmıştır. Ama dikkat: bu soru güçlü "
                        "duygular uyandırabilecek bir sorudur ve Hughes'un kendi uyarısına göre duygusal anılar gözleri aşağı çeker; sapma "
                        'burada bir soru işaretidir, yalanın kanıtı değil.',
               'noktalar': ['Temel çizgi (baseline) = kişinin normal koşullardaki davranışı',
                            'Sapma = olası aldatma, şüphe ya da uydurma (yazara göre), kanıt değil',
                            'Kolay bilgi (ad) için göz hareketi gerekmez',
                            'Matilda: Eye Home saat 9; aile içi şiddet sorusunda saat 3 + aşağı',
                            'Duygusal soru aşağı bakışı açıklayabilir: bağlama bak'],
               'gorseller': []},
              {'baslik': 'Duygusal anılarda aşağı bakış ve farklı bellek türleri',
               'metin': "Hughes'un Eye Home ile ilgili verdiği önemli uyarı şudur: güçlü duygusal anılar gözlerimizi aşağı çeker. Yazar "
                        'bunu tüm kültürlerde gördüğünü söyler. Biriyle duygusal bir olay hakkında konuşuyorsan ya da ondan duygusal '
                        "anılarını hatırlamasını istiyorsan bu aşağı bakışı sık sık görürsün. Ayrıca Eye Home'u saat iki olan birinin çok "
                        'görsel ya da duygusal bellek gerektiren sorularda başka bir yere bakabileceğini aklında tutman gerekir. Bu yüzden '
                        'konuşma ilerledikçe gözlerin nereye gittiğine dair veri noktası toplamaya devam edersin; birkaç dakika sonra '
                        "temel çizgin oturur ve kritik sapmaları fark etmeye hazır olursun. Compass Notes'ta Eye Home, Davranış "
                        "Pusulası'nın merkezinden kişinin baktığı yöne çizilen küçük bir okla işaretlenir; böylece sonraki görüşmelerde de "
                        'bu bilgiye dönebilirsin.',
               'noktalar': ['Güçlü duygusal anılar → aşağı bakış (Hughes: tüm kültürlerde)',
                            "Görsel ya da duygusal bellek Eye Home'dan farklı yön getirebilir",
                            'Veri noktası toplamaya konuşma boyunca devam et',
                            'Not: pusula merkezinden bakış yönüne küçük ok'],
               'gorseller': []},
              {'baslik': 'Shutter Speed: göz kapağı hızı ve havuz kuralı',
               'metin': 'Kırpma hızı gözlerin ne sıklıkla kırpıldığını, Shutter Speed (deklanşör hızı) ise ne kadar hızlı kırpıldığını '
                        "ölçer. Terim kameranın deklanşöründen gelir; davranış profillemede göz kapağının hızını anlatır. Hughes'a göre "
                        "göz kapağı hızı bir korku ölçüsüdür. Korkak ünü olan bir hayvanı, mesela bir chihuahua'yı düşün: memelilerde "
                        'evrim sayesinde göz kapakları hızlanır ki yaklaşan bir yırtıcıyı göremediğimiz süre kısalsın. Hayvan ne kadar '
                        'korkarsa yırtıcıyla o kadar ilgilenir ve gözlerini mümkün olduğunca açık tutmak için kapakları istemsizce '
                        'hızlanır. İnsanlarda da korku göz kapaklarının daha hızlı kapanıp açılmasına yol açar; konuşmada hızdaki değişim '
                        'korkunun ortaya çıkışını ya da azalışını gösterebilir. Yazara göre davranışta hız neredeyse her zaman korku '
                        'demektir. Hughes buradan bir yan ders çıkarır: karşındakinin memeli beyni de senin davranışını bilinç dışında '
                        'okur. Bu yüzden konuşurken asla bir yüzme havuzunun içindeyken hareket edeceğinden daha hızlı hareket etme; '
                        'böylece bilinç dışı korku sinyali yaymazsın.',
               'noktalar': ['Blink rate = sıklık; Shutter Speed = kapağın hızı',
                            'Shutter Speed bir korku ölçüsü (yazara göre)',
                            'Chihuahua örneği: yırtıcıyı görememe süresini kısaltmak',
                            'Hız değişimi: korkunun gelişi ya da azalışı',
                            'Havuz kuralı: havuzdakinden hızlı hareket etme'],
               'gorseller': []},
              {'baslik': 'Göz bebeği büyümesi (pupil dilation)',
               'metin': "Göz bebekleri ışığa tepki verir; ama Hughes'a göre görsel uyaranlara, duygusal tepkilere ve uyarılmaya da tepki "
                        'verir. Kendi göz bebeklerimizin boyutunu fark etmediğimiz ve kontrol edemediğimiz için yazar bunu son derece '
                        'güvenilir bir bilinç dışı davranış sayar. Işığın değişmediği bir ortamda göz bebeğindeki daralma ve büyümenin '
                        'fiziksel değil psikolojik olduğu varsayılabilir. Tehdit karşısında göz bebekleri olabildiğince büyür: savaşmak ya '
                        'da kaçmak için en fazla ışığı almak üzere. Birinden hoşlandığımızda ona bakarken göz bebeklerimiz büyür; '
                        'sevdiğimiz bir şeyi görüp duyduğumuzda büyür, sevmediğimiz bir şeyde daralır. Hughes sorgu kurslarında polislere '
                        'şüphelilere fotoğraf gösterip göz bebeği tepkisini izlemeyi öğrettiğini, kanlı bir olay yeri fotoğrafında büyüme '
                        'görmenin kişinin suçun sonucuna dair hisleri hakkında fikir verdiğini söyler; bu yorumu “yazara göre” diye oku. '
                        "Göz bebeği ölçümü (pupillometry) alanının öncüsü olarak Eckhard Hess'i anar; Hess'in deneyleri göz bebeği ve "
                        'hayvanlarda damgalanma (imprinting) konusunda temel bilgi sağlamıştır. Kitaba göre yeni doğan bebeklerin göz '
                        'bebekleri ebeveynlerine bakınca büyür ve göz bebekleri büyük birini daha çekici bulmaya yatkınızdır. Parlak '
                        'ışıkta göz bebeği boyutunu yok say; açık renk gözlerde değişim daha kolay görülür.',
               'noktalar': ['Işık sabitse değişim psikolojik sayılır',
                            'Tehdit ve hoşlanma → büyüme; hoşlanmama → daralma (yazara göre)',
                            'Eckhard Hess: pupillometry öncüsü',
                            'Bebekler ebeveynlerine bakarken göz bebekleri büyür (kitaba göre)',
                            'Parlak ışıkta yok say; açık renk gözlerde daha kolay görülür'],
               'gorseller': []},
              {'baslik': 'Onay bakışları (confirmation glances)',
               'metin': 'Birden fazla kişiyle konuşurken biri, konuşmadan hemen önce ya da hemen sonra kısa bir an üçüncü kişiye bakar: '
                        "buna onay bakışı denir. Hughes'a göre bu bakış, kişinin fikrini diğerine teyit ettirdiğini ya da onayını sözsüzce "
                        'yokladığını gösterir. Bakış konuşmadan ÖNCE geliyorsa, bakılan kişi büyük olasılıkla karar vericidir ve ikna '
                        'edilebilir. Konuşmadan SONRA geliyorsa, bakılan kişi yine karar vericidir ama son sözü de o söyler. Mahkemede bir '
                        'tanığın konuştuktan sonra salondaki birine bakması büyük bir uyarı işareti olabilir ya da o kişiyle konuşman '
                        'gerektiğini gösterebilir. Yazara göre jüriler ilk günün sonundan önce kendi “karar vericilerini” seçer ve önemli '
                        'bir gerçek ya da dönüm noktası konuşulduğunda onay bakışları onlara yönelir. Sorguda iki şüpheli varsa ve biri '
                        'konuşmadan önce diğerine bakıyorsa bu olası aldatmayı işaretler; iki sorgucu ve bir şüpheli varsa olası aldatma, '
                        'şüphelinin cevaptan SONRA diğer sorguya bakmasında görülür, hikâyesine ikisinin de inandığından emin olmak için. '
                        'Hughes bu davranışın kültürden bağımsız olduğunu söyler; bir ünlünün röportajında bakışlarının sunucuya mı '
                        'seyirciye mi gittiğine bakarak kimi daha çok memnun etmek istediğini görebilirsin.',
               'noktalar': ['Önce bakış: bakılan kişi karar verici ve ikna edilebilir',
                            'Sonra bakış: bakılan kişi karar verici ve son söz onda',
                            'Jüriler ilk gün bitmeden karar vericilerini seçer (yazara göre)',
                            'Sorgu: 2 şüpheli → önce bakış; 2 sorgucu → sonra bakış = olası aldatma',
                            'Ünlü röportajı: sunucu mu seyirci mi?'],
               'gorseller': []},
              {'baslik': 'Kaş selamı (eyebrow flash) ve davranışsal sürükleme',
               'metin': "Kızgın bir yüz ifadesi yap: kaşların aşağı ve birbirine doğru çekilir. Hughes'a göre primatlar uzun otların "
                        'üstünden yüzleriyle tehdit olmadıklarını, dostça ve açık olduklarını göstermek için bir hareket yapardı. Kaş '
                        'selamı kızgınlığın tersidir: kaşlar yukarı ve birbirinden uzağa kalkar. Görmekten heyecan duyduğun biriyle '
                        'karşılaştığında kaşların tehdit olmadığını göstermek için bilinç dışında yukarı “flaş” yapar. Hughes bir deney '
                        'önerir: bugün biriyle tanışırken bilerek kaş selamı yap; yazara göre karşındakinin aynı selamı bilinç dışında '
                        'geri verme olasılığı yaklaşık yüzde doksandır. Beden ile ruh hali arasındaki ilişkiye de değinir: hareket ruh '
                        'hali yaratır, ruh hali de hareket. Karşındaki kaş selamını geri verdiğinde uyumlu, tehdit içermeyen ve açık '
                        'davranışlar sergilemeye başlamıştır. Hughes bunu “davranışsal sürükleme” (behavioral entrainment) dediği yöntemin '
                        'ilk adımı olarak görür: konuşma ilerledikçe kişiyi giderek artan sayıda uyumlu davranışa yönlendirmek. Sıcak bir '
                        'selam olarak kullanmak doğaldır; karşındakinin iradesini aşmaya dönük bir araca çevirmemek gerekir.',
               'noktalar': ['Kızgınlık: kaşlar aşağı ve birbirine doğru',
                            'Kaş selamı: kaşlar yukarı ve ayrı, tehdit olmadığını gösterir',
                            'Geri verilme olasılığı ~%90 (yazara göre)',
                            'Hareket ruh hali yaratır, ruh hali hareket',
                            'Davranışsal sürükleme (behavioral entrainment): uyumlu davranışları artırmak'],
               'gorseller': []},
              {'baslik': 'Compass Notes, Davranış Pusulası ve bölümün özeti',
               'metin': 'Hughes not ve kayıt tutmaya çok önem verir ve görüşme sırasında tuttuğu notların karşı tarafça çözülememesini '
                        'ister. Bunun için “Compass Notes” adını verdiği sembol sistemini geliştirmiştir; kişinin bütün davranış profili '
                        '“Davranış Pusulası” (Behavior Compass) denen küçük bir dairenin içine sığar. Kırpma hızı için pusulaya “Br” '
                        'yazılır; sohbetin başında hız normalse yanına kısa çizgi (-), hızlıysa yukarı ok, yavaşsa aşağı ok konur. Değişim '
                        'olduğunda yeni ok eklenir ve değişimin nedeni belirlenebildiyse ok daire içine alınır. GHT için “ght-lp” ya da '
                        '“ght-rp”, Eye Home için merkezden bakış yönüne küçük bir ok çizilir. Kaş selamı “Ef” ile yazılır; kişi açılıştaki '
                        'selamına karşılık verdiyse yanına onay işareti konur, belli bir konuya kaş selamıyla tepki verdiyse örneğin '
                        '“Ef-faiz oranı” diye not edilir. Bölümün özetinde Hughes yalnızca gözleri çalışıp bunu tek becerin yapsan bile '
                        "insanların %95'inden iyi olacağını iddia eder. Asıl vurgusu ise şudur: insan okumak davranışları görmekten ibaret "
                        'değildir; değişimleri izlemek ve o değişimin nedenini bulmaktır.',
               'noktalar': ['Compass Notes: çözülemeyen sembol not sistemi',
                            'Br: - normal, ↑ hızlı, ↓ yavaş; değişimde yeni ok; nedeni bilinirse ok daire içinde',
                            'ght-lp / ght-rp; Eye Home: merkezden ok',
                            'Ef ✓ = selama karşılık; Ef-konu = o konuya kaş selamı',
                            'Özet: değişimi izle ve nedenini bul'],
               'gorseller': []}],
  'puf': ['Sohbetin ilk dakikasında karşındakinin kırpma hızını “hızlı, orta, yavaş” diye etiketle; sonrası için referansın olsun.',
          'Ölçmen gerekirse 15 saniye say, dörtle çarp; sayarken konuşmayı aksatma.',
          'Bir konuyu açtığında kırpma hızlanırsa hemen yorum yapma; önce o konunun neden gerginlik yaratabileceğini düşün.',
          'Sunum yaparken dinleyicilerin kırpma hızına bak; yavaşlama ilginin, hızlanma sıkılma ya da stresin işareti olabilir (yazara '
          'göre).',
          'Kolay bilgi (ad, doğum yeri) sorarken gözlerin kıpırdamaması normaldir; temel çizgiyi zorlayıcı ama tarafsız sorularla çıkar.',
          'Eye Home için birkaç tarafsız soru sor ve gözlerin nereye gittiğini aklında tut; tek soruya dayanma.',
          "Duygusal bir konuda aşağı bakış gördüğünde bunu sapma sanma; Hughes'a göre duygusal anılar gözleri aşağı çeker.",
          'Karşından bakarken kişinin sağının senin solun olduğunu unutma; GHT tarafını not ederken kişinin kendi tarafını yaz.',
          'Kendi hareketlerini yavaşlat: havuzda hareket edeceğinden hızlı hareket etmemek, karşına sakinlik sinyali verir.',
          'Parlak ışıkta göz bebeği yorumu yapma; ışığın sabit olduğu ortamlarda dene.',
          'Grup görüşmelerinde kimin kime baktığını izle; konuşmadan önce ve sonra bakılan kişi büyük olasılıkla karar vericidir (yazara '
          'göre).',
          'Tanışırken samimi bir kaş selamı yap; karşılık gelirse sohbet sıcak başlar.',
          'Gözlemlerini kısa sembollerle not al (Br↑, ght-rp, Ef✓); sonraki görüşmede işine yarar.',
          'Bir sapma gördüğünde “yakaladım” değil “neden?” de; açık uçlu bir soruyla konuyu biraz daha aç.'],
  'senaryolar': [{'durum': 'Bir müzakerede karşı tarafın kırpma hızı başta normal. İmzaladıkları eski bir sözleşmeden söz ettiğinde hızın '
                           'birden çok arttığını fark ediyorsun.',
                  'soru': "Hughes'un yaklaşımına en uygun ilk adım hangisi?",
                  'secenekler': ['Yalan söylediklerine karar verip hemen masadan kalkmak',
                                 'Bunu stres noktası olarak not edip nedenini anlamaya çalışmak',
                                 'Kırpma hızının önemsiz olduğunu düşünüp hiç dikkate almamak',
                                 'Aynı konuyu ısrarla tekrar edip baskıyı daha da artırmak'],
                  'dogru': 1,
                  'aciklama': "Hughes'a göre hızlanma bir stres ya da itiraz göstergesidir; ama bunun stres mi yoksa pazarlığı kaybetme "
                              'korkusu mu olduğunu anlamak için bağlamı bilmek gerekir. Doğru adım nedeni anlamaktır.'},
                 {'durum': 'Kalabalık bir gruba eğitim veriyorsun. On beş saniye boyunca göz teması kurduğun birkaç kişide toplam 5 kırpma '
                           'sayıyorsun.',
                  'soru': "Hughes'un formülüne göre grubun yaklaşık ortalama kırpma hızı nedir ve bu ne anlatabilir?",
                  'secenekler': ['Dakikada 5; grup derin biçimde odaklanmış',
                                 'Dakikada 60; grup kesinlikle yalan söylüyor',
                                 'Dakikada 20; grup gergin ve sıkılmış',
                                 'Dakikada 20; yazara göre normal aralıkta'],
                  'dogru': 3,
                  'aciklama': "5 × 4 = dakikada 20. Kitaba göre 12 normal sayılır ve 20'ye kadar çıkması pek bir şey ifade etmez."},
                 {'durum': 'Bir jüri seçiminde aday, kolay sorulara gözleri kendi soluna giderek cevap veriyor. Geçmişte yaşadığı '
                           'travmatik bir olay sorulduğunda gözleri aşağı iniyor.',
                  'soru': 'Sorumlu bir gözlemcinin değerlendirmesi hangisi olur?',
                  'secenekler': ['Duygusal soruda aşağı bakış beklenebilir; soru işareti sayıp bağlama bakmak',
                                 'Aşağı bakış temel çizgiden sapmadır, bu yüzden aday kesinlikle yalan söylüyor',
                                 'Gözleri sola gittiği için aday solaktır ve tüm cevapları güvenilmezdir',
                                 'Aşağı bakış kinestetik tip olduğunu gösterir; ona dokunma soruları sorulmalı'],
                  'dogru': 0,
                  'aciklama': "Hughes'a göre güçlü duygusal anılar gözleri aşağı çeker. Sapma tek başına kanıt değildir; bağlam ve başka "
                              'gözlemler gerekir.'},
                 {'durum': 'Bir müşteri eski bayisindeki kötü deneyimi anlatırken gözleri kendi soluna gidiyor ve sol eliyle jest yapıyor. '
                           'Sen tam karşısında oturuyorsun.',
                  'soru': "GHT'ye göre müşterinin olumlu tarafı hangisidir ve sen hangi yöne kaymalısın?",
                  'secenekler': ['Olumlu taraf onun solu; sen kendi sağına kaymalısın',
                                 'Olumlu taraf onun sağı; sen de kendi sağına kaymalısın',
                                 'Olumlu taraf onun sağı; karşıdan bakarken bu senin solun',
                                 'GHT yalnızca el tercihine bağlı; önce hangi eliyle yazdığını sor'],
                  'dogru': 2,
                  'aciklama': 'Olumsuz anı solda ise eleme yoluyla kişi sağ-olumludur. Karşısında oturan biri için onun sağı senin '
                              'solundadır. Kitaptaki örnekte bu yön ifadesi karışık verilmiştir; ilke budur.'},
                 {'durum': 'Üç kişilik bir toplantıda bir müdüre soru soruyorsun. Müdür cevap vermeden hemen önce kısa bir an yanındaki '
                           'genel müdüre bakıyor.',
                  'soru': "Hughes'a göre bu bakış neyi düşündürür?",
                  'secenekler': ['Müdürün yalan söylediğini kesin olarak gösterir',
                                 'Genel müdür karar vericidir ve büyük olasılıkla ikna edilebilir',
                                 'Müdür karar vericidir ve genel müdürü önemsemiyordur',
                                 'Genel müdür toplantıdan sıkılmıştır ve ayrılmak istiyordur'],
                  'dogru': 1,
                  'aciklama': 'Konuşmadan önce gelen onay bakışında, bakılan kişi büyük olasılıkla karar vericidir ve ikna edilebilir. '
                              'Konuşmadan sonra gelirse karar verici son sözü de söyleyen kişidir.'},
                 {'durum': 'Bir sorguda iki sorgucu ve bir şüpheli var. Şüpheli bir soruyu cevapladıktan sonra kısa bir an diğer sorgucuya '
                           'bakıyor.',
                  'soru': 'Hughes bu davranışı nasıl yorumlar ve en dengeli tutum hangisidir?',
                  'secenekler': ['Olası aldatma işareti; tek başına kanıt değil, bağlama bak',
                                 'Kesin yalan kanıtı; şüpheliyi hemen suçlu ilan et',
                                 'Hiçbir anlamı yok; onay bakışları yalnızca jürilerde görülür',
                                 'Şüphelinin diğer sorgucudan hoşlandığını kesin olarak gösterir'],
                  'dogru': 0,
                  'aciklama': "Hughes'a göre iki sorgucu varken cevaptan sonra gelen onay bakışı olası aldatmayı işaretler; hikâyesine "
                              'ikisinin de inandığından emin olmak ister. Yine de bu bir işarettir, kanıt değil.'},
                 {'durum': 'Bir satış görüşmesinde müşteriye yeni bir ürün gösteriyorsun. Oda aydınlık ama ışık sabit; müşterinin göz '
                           'bebeklerinin belirgin biçimde büyüdüğünü fark ediyorsun.',
                  'soru': "Hughes'a göre bu gözlemi nasıl değerlendirirsin?",
                  'secenekler': ['Müşteri üründen hoşlanmadı; hemen başka bir ürüne geç',
                                 'Göz bebeği tepkisi yalnızca tehdit anlamına gelir; müşteri korkuyor',
                                 'Göz bebekleri hiçbir koşulda yorumlanamaz',
                                 'Not edilmeye değer bir ilgi işareti; diğer sinyallerle birlikte bak'],
                  'dogru': 3,
                  'aciklama': "Hughes'a göre satışta göz bebeği büyümesi not edilmeye değer bir tepkidir; sevilen şeyler büyümeye, "
                              'sevilmeyenler daralmaya yol açar. Işık sabitse değişim psikolojik sayılabilir; yine de tek işarete '
                              'dayanma.'},
                 {'durum': 'Bir arkadaşın, tanıştığı herkesi “kaş selamıyla” test edip karşılık vermeyenleri “soğuk insan” diye '
                           'etiketlemeye başladığını söylüyor.',
                  'soru': 'Bu modüle göre en yerinde yorum hangisi?',
                  'secenekler': ['Haklı; kaş selamına karşılık vermeyen herkes düşmancadır',
                                 'Kaş selamına karşılık gelmemesi tek başına kişilik yargısı için yetmez',
                                 'Kaş selamı kızgınlık ifadesidir, bu yüzden hiç kullanılmamalıdır',
                                 'Kaş selamı yalnızca primatlarda görülür, insanlarda anlamı yoktur'],
                  'dogru': 1,
                  'aciklama': "Hughes'a göre kaş selamına karşılık verilme olasılığı yüksektir (~%90), ama bu bir olasılıktır. Tek bir "
                              'davranıştan kişilik yargısı çıkarmak, bölümün “değişimi izle, nedenini bul” ilkesine aykırıdır.'}],
  'sorular': [{'soru': "Hughes'un aktardığı uzman görüşüne göre konuşurken ve dinlerken göz teması oranları nedir?",
               'secenekler': ['Konuşurken %70, dinlerken %50',
                              'Konuşurken %50, dinlerken %70',
                              'Her ikisinde de %90',
                              'Konuşurken %30, dinlerken yaklaşık %40'],
               'dogru': 1,
               'aciklama': "Kitaba göre uzmanlar konuşurken zamanın %50'sinde, dinlerken %70'inde göz teması kurulmasını önerir.",
               'zorluk': 2},
              {'soru': 'Kitaba göre sohbetlerde tipik göz kırpma hızı dakikada yaklaşık kaçtır?',
               'secenekler': ['Dakikada 3', 'Dakikada 30', 'Dakikada 9', 'Dakikada 70'],
               'dogru': 2,
               'aciklama': 'Tipik hız dakikada dokuz civarındadır; on iki normal, yirmiye kadar önemsiz sayılır.',
               'zorluk': 1},
              {'soru': "Hughes'a göre stresli durumlarda kırpma hızı dakikada kaça kadar çıkabilir?",
               'secenekler': ['Yaklaşık 20', 'Yaklaşık 12', 'Yaklaşık 35-40', 'Yaklaşık 70'],
               'dogru': 3,
               'aciklama': 'Stresli konuşma ve durumlarda kırpma hızı dakikada yetmişe kadar çıkabilir.',
               'zorluk': 2},
              {'soru': "Hughes'un kırpma hızı formülü hangisidir?",
               'secenekler': ['60 saniye say, ikiye böl',
                              '15 saniye say, dörtle çarp',
                              '30 saniye say, üçle çarp',
                              '10 saniye say, altıyla çarp'],
               'dogru': 1,
               'aciklama': 'Yaklaşık 15 saniyedeki kırpma sayısı dörtle çarpılır.',
               'zorluk': 1},
              {'soru': 'Hughes saymak istemeyenlere ne önerir?',
               'secenekler': ['Kırpma hızını tamamen görmezden gelmeyi',
                              'Yalnızca gözlüklü kişileri izlemeyi',
                              'Başta hızı kabaca etiketleyip değişimi izlemeyi',
                              'Karşındakine doğrudan kaç kez kırptığını sormayı'],
               'dogru': 2,
               'aciklama': 'Sohbetin başında hızı kabaca etiketleyip sonra değişimleri izlemek yeterlidir.',
               'zorluk': 1},
              {'soru': "Hughes'un pazarlık örneğinde sözleşmeden söz edilince kırpma hızı nasıl değişti?",
               'secenekler': ["9'dan 3'e düştü", "20'den 12'ye düştü", "12'den 20'ye çıktı", "12'den 60'a fırladı"],
               'dogru': 3,
               'aciklama': "Sözleşmeden söz edilince hız dakikada 12'den yaklaşık 60'a fırlar; bu bir olumsuz tepkiyi düşündürür ama "
                           'nedeni için bağlam gerekir.',
               'zorluk': 2},
              {'soru': 'Jüri danışmanlığında bir hikâyeye tamamen odaklanmış jüri üyelerinde hangi kırpma hızı aranır?',
               'secenekler': ['Yavaş kırpma', 'Hızlı kırpma', 'Hiç değişmeyen kırpma', 'Düzensiz, kesik kırpma'],
               'dogru': 0,
               'aciklama': 'Hughes avukatlara hikâyeye odaklananlarda yavaş kırpma aramayı öğretir; duygusal anlatımda etkilenenler ise '
                           'hızlı kırpar.',
               'zorluk': 2},
              {'soru': 'GHT kısaltmasının açılımı nedir?',
               'secenekler': ['Göz Hareketi Tanılama Testi',
                              'General Hemispheric Tilt',
                              'Gestural Hemispheric Tendency',
                              'Gaze and Head Turning'],
               'dogru': 2,
               'aciklama': 'GHT, Gestural Hemispheric Tendency yani jestlerde yarım küre eğilimidir.',
               'zorluk': 1},
              {'soru': "Hughes'a göre GHT'de kişi olumlu ve olumsuz anıları anlatırken ne yapar?",
               'secenekler': ['Her iki anıda da aynı tarafa bakar',
                              'Yalnızca olumsuz anılarda gözlerini kapatır',
                              'Olumlu anılarda hiç el jesti yapmaz, donar',
                              'Farklı yöne bakar, o taraftaki elle jest yapar'],
               'dogru': 3,
               'aciklama': 'Olumlu ve olumsuz anılar farklı taraflardadır; kişi genellikle baktığı taraftaki eliyle jest yapar.',
               'zorluk': 2},
              {'soru': 'Hughes GHT ile el tercihi arasındaki ilişki hakkında ne der?',
               'secenekler': ['Güçlü bir ilişki görmediğini',
                              'Sağ elini kullananların hep sağ-olumlu olduğunu',
                              'Solakların hep sol-olumlu olduğunu',
                              'El tercihinin tek belirleyici olduğunu'],
               'dogru': 0,
               'aciklama': 'Hughes herkesin farklı olduğunu ve bakılan taraf ile el tercihi arasında güçlü bir ilişki görmediğini söyler.',
               'zorluk': 2},
              {'soru': "Hughes'a göre bir kişinin olumlu tarafı ne kadar sürede belirlenebilir?",
               'secenekler': ['İlk 6 dakikada', 'İlk 60 saniyede', 'İlk 15 saniyede', 'İlk görüşmenin sonunda'],
               'dogru': 1,
               'aciklama': 'Yazara göre konuşmanın ilk 60 saniyesinde olumlu bilgi için kullanılan taraf belirlenebilir.',
               'zorluk': 2},
              {'soru': '“ght-lp” notu ne anlama gelir?',
               'secenekler': ['Göz hareketi yavaş', 'Kişi sağ-olumlu', 'Kişi yalan söylüyor olabilir', 'Kişi sol-olumlu'],
               'dogru': 3,
               'aciklama': 'lp = left-positive, yani sol-olumlu; rp = right-positive, sağ-olumlu.',
               'zorluk': 1},
              {'soru': "Hughes'a göre Eye Home nedir?",
               'secenekler': ['Kişinin bilgi çağırırken genellikle baktığı yer',
                              'Kişinin en sık göz kırptığı konuşma anı',
                              'Göz bebeğinin loş ışıktaki dinlenme boyutu',
                              'Kişinin yalnızca yalan söylerken baktığı yer'],
               'dogru': 0,
               'aciklama': 'Eye Home, kişinin anı ve bilgi çağırırken genellikle baktığı yöndür.',
               'zorluk': 1},
              {'soru': "Hughes'u Eye Home konusunda ikna eden kişi kimdir?",
               'secenekler': ['Eckhard Hess', 'Greg Hartley', 'Richard Bandler', 'Walter Burke Barb'],
               'dogru': 1,
               'aciklama': 'Hughes, on kitap yazmış davranış uzmanı arkadaşı Greg Hartley ile oturunca ikna olduğunu anlatır.',
               'zorluk': 2},
              {'soru': "Hughes'un önerdiği kendi üzerinde Eye Home denemesi hangisidir?",
               'secenekler': ["Gözlerini kapatıp yavaşça 10'a kadar saymak ve nefes almak",
                              'Aynada kendi göz bebeğine bir dakika boyunca bakmak',
                              "Şarkının 6. kelimesini ve AVM'de sağdan 3. mağazayı düşünmek",
                              'Bir dakika boyunca hiç kırpmadan karşıya bakıp durmak'],
               'dogru': 2,
               'aciklama': 'Biri kelime belleği, diğeri görsel bellek olduğu için gözler iki soruda farklı yönlere gidebilir.',
               'zorluk': 2},
              {'soru': "Hughes'a göre temel çizgi (baseline) nedir?",
               'secenekler': ['Kişinin yalan söylerken gösterdiği davranış',
                              'Kişinin en stresli anındaki davranışı',
                              'Kişinin ilk cümlesi',
                              'Kişinin normal koşullardaki davranışı'],
               'dogru': 3,
               'aciklama': 'Temel çizgi, birinin normal koşullar altında nasıl davrandığıdır.',
               'zorluk': 1},
              {'soru': 'Jüri transkriptinde Matilda adını söylerken gözleri neden kıpırdamaz?',
               'secenekler': ['Kolay bilgi olduğu için zihinsel arama gerekmez',
                              'Avukattan korktuğu ve donup kaldığı için',
                              'Adını uydurduğu ve yalan söylediği için',
                              'Adının görsel bir anı olarak saklandığı için'],
               'dogru': 0,
               'aciklama': 'Ad gibi kolay bilgiler için zihindeki “dosya memurunu” göndermeye gerek yoktur.',
               'zorluk': 2},
              {'soru': "Hughes'a göre güçlü duygusal anılar gözleri hangi yöne çeker?",
               'secenekler': ['Yukarı', 'Sağa', 'Aşağı', 'Sola'],
               'dogru': 2,
               'aciklama': 'Hughes, güçlü duygusal anıların gözleri aşağı çektiğini ve bunu tüm kültürlerde gördüğünü söyler.',
               'zorluk': 1},
              {'soru': 'Shutter Speed neyi ölçer?',
               'secenekler': ['Dakikadaki göz kırpma sıklığını',
                              'Göz bebeğinin büyüme miktarını',
                              'Bakışın bir noktada kalma süresini',
                              'Göz kapağının kapanıp açılma hızını'],
               'dogru': 3,
               'aciklama': 'Kırpma hızı sıklığı, Shutter Speed ise kapağın ne kadar hızlı kırpıldığını ölçer.',
               'zorluk': 1},
              {'soru': "Hughes'a göre Shutter Speed hangi duygunun ölçüsüdür?",
               'secenekler': ['Korku', 'Mutluluk', 'Şaşkınlık', 'Tiksinti'],
               'dogru': 0,
               'aciklama': 'Yazara göre göz kapağı hızı bir korku ölçüsüdür; davranışta hız neredeyse her zaman korku demektir.',
               'zorluk': 1},
              {'soru': "Hughes'un “havuz kuralı” nedir?",
               'secenekler': ['Havuz kenarında kimseyle göz teması kurma',
                              'Havuzda hareket edeceğinden hızlı hareket etme',
                              'Önemli sohbetleri suyun içinde, sakin yap',
                              'Havuzdaki gibi yavaş konuşmaktan kaçın'],
               'dogru': 1,
               'aciklama': 'Bilinç dışı korku sinyali vermemek için asla havuzdaymış gibi olandan daha hızlı hareket etmemek önerilir.',
               'zorluk': 2},
              {'soru': 'Pupillometry alanının öncüsü olarak Hughes kimi anar?',
               'secenekler': ['Greg Hartley', 'Richard Wiseman', 'Eckhard Hess', 'Fritz Perls'],
               'dogru': 2,
               'aciklama': 'Eckhard Hess göz bebeği ve hayvanlarda damgalanma üzerine deneyleriyle bu alanın öncüsüdür.',
               'zorluk': 2},
              {'soru': "Hughes'a göre ne zaman göz bebeği boyutunu yok sayabilirsin?",
               'secenekler': ['Kişi gözlüklüyken', 'Kişi otururken', 'Kişi konuşurken', 'Işık parlakken'],
               'dogru': 3,
               'aciklama': 'Parlak ışık göz bebeğindeki dalgalanmaları görmeyi engeller; bu durumda boyut yok sayılır.',
               'zorluk': 2},
              {'soru': "Onay bakışı konuşmadan SONRA geliyorsa Hughes'a göre bakılan kişi için ne söylenebilir?",
               'secenekler': ['Karar vericidir ve son söz ondadır',
                              'Karar verici değildir',
                              'İkna edilmesi en kolay kişidir',
                              'Toplantıyla ilgisi yoktur'],
               'dogru': 0,
               'aciklama': 'Konuşmadan sonra bakılan kişi karar vericidir ve son söz de ondadır.',
               'zorluk': 2},
              {'soru': "Hughes'un “davranışsal sürükleme” (behavioral entrainment) dediği şey nedir?",
               'secenekler': ['Karşındakinin konuşma hızını taklit etmek',
                              'Kırpma hızını sayarak ritim tutmak',
                              'Kişiyi konuşmayı kesmeye zorlamak',
                              'Kişiyi giderek artan uyumlu davranışa yönlendirmek'],
               'dogru': 3,
               'aciklama': 'Kaş selamının geri verilmesi, kişiyi giderek artan sayıda uyumlu davranışa yönlendirme yönteminin ilk '
                           'adımıdır.',
               'zorluk': 3}],
  'kartlar': [{'on': 'Göz teması oranları (uzmanlara göre)', 'arka': 'Konuşurken ~%50, dinlerken ~%70'},
              {'on': 'Tipik kırpma hızı', 'arka': "Dakikada ~9; 12 normal; 20'ye kadar önemsiz"},
              {'on': 'Stresli kırpma hızı', 'arka': "Dakikada 70'e kadar"},
              {'on': 'Sakin/odaklı kırpma hızı', 'arka': "Dakikada 3'e kadar"},
              {'on': 'Kırpma hızı formülü', 'arka': '15 saniyedeki kırpma × 4'},
              {'on': 'Kırpma hızlanması', 'arka': 'Stres ya da itiraz işareti; nedeni için bağlam gerek'},
              {'on': 'Kırpma yavaşlaması', 'arka': 'İlgi ve odak işareti (yazara göre)'},
              {'on': 'Br notu', 'arka': '- normal, ↑ hızlı, ↓ yavaş; değişimde yeni ok; nedeni bulunduysa ok daire içinde'},
              {'on': 'GHT', 'arka': 'Gestural Hemispheric Tendency: olumlu ve olumsuz anılar farklı taraflarda, aynı taraf eliyle jest'},
              {'on': 'ght-lp / ght-rp', 'arka': 'Sol-olumlu / sağ-olumlu'},
              {'on': "GHT'yi belirleme süresi", 'arka': 'İlk 60 saniye (yazara göre)'},
              {'on': 'GHT ve el tercihi', 'arka': 'Hughes güçlü bir ilişki görmedi'},
              {'on': 'GHT bayi örneğindeki yön karışıklığı',
               'arka': 'Kitap önce “senin sağın (onun solu)” sonra “onun sağı” diyor; ilke: kişinin sağı karşıdakinin solu'},
              {'on': 'Eye Home', 'arka': 'Kişinin bilgi çağırırken genellikle baktığı yer; saat kadranıyla tarif edilir'},
              {'on': 'Greg Hartley', 'arka': "Hughes'u Eye Home konusunda ikna eden, on kitap yazmış davranış uzmanı"},
              {'on': 'Eye Home denemesi', 'arka': "Şarkının 6. kelimesi (kelime belleği) ve AVM'de sağdan 3. mağaza (görsel bellek)"},
              {'on': 'Temel çizgi (baseline)', 'arka': 'Kişinin normal koşullardaki davranışı'},
              {'on': 'Temel çizgiden sapma', 'arka': "Hughes'a göre olası aldatma, şüphe ya da uydurma; kanıt değil"},
              {'on': 'Dosya memuru (file clerk)', 'arka': 'Bilgi çağırmak için zihne gönderilen “memur”; kolay bilgide gerekmez'},
              {'on': 'Matilda Thompson', 'arka': 'Hayali jüri adayı: Eye Home saat 9; aile içi şiddet sorusunda saat 3 + aşağı'},
              {'on': 'Duygusal anılar', 'arka': 'Gözleri aşağı çeker (Hughes: tüm kültürlerde)'},
              {'on': 'Shutter Speed', 'arka': 'Göz kapağının hızı; yazara göre korku ölçüsü'},
              {'on': 'Chihuahua örneği', 'arka': 'Korkan memelinin göz kapakları, yırtıcıyı göremediği süreyi kısaltmak için hızlanır'},
              {'on': 'Havuz kuralı', 'arka': 'Havuzda hareket edeceğinden daha hızlı hareket etme'},
              {'on': 'Göz bebeği büyümesi', 'arka': 'Tehdit, hoşlanma, sevilen uyaran (yazara göre); daralma = hoşlanmama'},
              {'on': 'Eckhard Hess', 'arka': 'Pupillometry öncüsü; göz bebeği ve hayvanlarda damgalanma deneyleri'},
              {'on': 'Onay bakışı: önce / sonra', 'arka': 'Önce: karar verici, ikna edilebilir. Sonra: karar verici, son söz onda'},
              {'on': 'Kaş selamı', 'arka': 'Kaşlar yukarı ve ayrı; tehdit olmadığını gösterir; ~%90 karşılık (yazara göre)'},
              {'on': 'Ef notu', 'arka': 'Ef ✓ = açılış selamına karşılık; “Ef-konu” = o konuya kaş selamı'},
              {'on': 'Bölümün ana fikri', 'arka': 'Davranışı görmek yetmez; değişimi izle ve nedenini bul'}],
  'gorsel_sorular': [{'gorsel': 'g_merkez',
                      'kirp': [0, 0, 1, 1],
                      'soru': "Bir avukat jüri adayına adını soruyor ve aday cevap verirken gözleri bu resimdeki gibi. Hughes'a göre bunun "
                              'en olası açıklaması nedir?',
                      'secenekler': ['Aday büyük olasılıkla yalan söylüyor',
                                     'Kolay bilgi için zihinsel aramaya gerek yok',
                                     'Aday duygusal bir anıyı hatırlıyor',
                                     "Adayın Eye Home'u tam ortadır"],
                      'dogru': 1,
                      'aciklama': "Gözler tam karşıya, merkeze bakıyor. Hughes'un transkriptinde Matilda adını söylerken gözlerini "
                                  'kıpırdatmaz; çünkü ad gibi kolay bilgiler için zihindeki “dosya memurunu” göndermek gerekmez.'},
                     {'gorsel': 'g_asagi',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir kişi yakın bir kaybını anlatırken gözleri bu resimdeki gibi. Hughes bu bakış için ne hatırlatır?',
                      'secenekler': ['Bu bakış kesin bir yalan işaretidir',
                                     'Bu bakış kişinin sol-olumlu olduğunu gösterir',
                                     'Güçlü duygusal anılar gözleri aşağı çeker',
                                     'Bu bakış göz bebeğinin daraldığını gösterir'],
                      'dogru': 2,
                      'aciklama': "Gözler tam aşağı bakıyor. Hughes'a göre güçlü duygusal anılar gözleri aşağı çeker ve bunu tüm "
                                  'kültürlerde görmüştür; bu yüzden duygusal bir konuda aşağı bakışı sapma sanmamak gerekir.'},
                     {'gorsel': 'g_kisi_sag',
                      'kirp': [0, 0, 1, 1],
                      'soru': "Bu kişinin Eye Home'u birçok tarafsız soruda kendi solu olarak belirlendi. Kredi notunu sorduğunda gözleri "
                              "bu resimdeki yöne gidiyor. Hughes'un çerçevesine göre en dengeli yorum hangisi?",
                      'secenekler': ['Temel çizgiden sapma; soru işareti, konuyu nazikçe aç',
                                     'Temel çizgiyle uyumlu; dikkat çeken bir değişiklik yok',
                                     'Kesin yalan; görüşmeyi hemen bitir',
                                     'Kişi solak olduğu için bakış önemsiz'],
                      'dogru': 0,
                      'aciklama': 'Resimde gözler izleyenin soluna, yani kişinin kendi sağına gidiyor (resimde kişinin sağı izleyenin '
                                  "solunda görünür). Bu, Eye Home'dan (kişinin solu) bir sapmadır; Hughes bunu olası şüphe ya da uydurma "
                                  'işareti sayar. Ama sapma tek başına kanıt değildir: soruyu açmak ve bağlama bakmak gerekir.'},
                     {'gorsel': 'g_kisi_sol',
                      'kirp': [0, 0, 1, 1],
                      'soru': "Bu kişinin Eye Home'u kendi solu olarak belirlendi. Bir soruda gözleri bu resimdeki gibi gidiyor. Bu, temel "
                              'çizgiden sapma mı?',
                      'secenekler': ['Evet; bu bakış tam ters yöne kaydı',
                                     'Evet; yatay bakış her zaman sapmadır',
                                     'Hayır; ama bu kişi kesin doğru söylüyor',
                                     "Hayır; bakış kişinin kendi Eye Home'una uyuyor"],
                      'dogru': 3,
                      'aciklama': "Resimde gözler izleyenin sağına, yani kişinin kendi soluna gidiyor; bu onun Eye Home'udur, dolayısıyla "
                                  'sapma yok. Ama temel çizgiye uymak da doğruluğun kanıtı değildir; yalnızca dikkat çeken bir değişiklik '
                                  'olmadığını gösterir.'},
                     {'gorsel': 'g_kisi_sol_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir müşteri eski bayisindeki kötü deneyimini anlatırken gözleri bu resimdeki yöne gidiyor ve aynı taraftaki '
                              "eliyle jest yapıyor. Hughes'un GHT yaklaşımına göre bu ne düşündürür?",
                      'secenekler': ['Müşteri sol-olumludur',
                                     'Müşteri sağ-olumludur',
                                     'Müşteri kesin yalan söylüyor',
                                     'Müşteri işitsel bir kişidir'],
                      'dogru': 1,
                      'aciklama': 'Resimde gözler izleyenin sağına ve aşağı, yani kişinin kendi sol tarafına gidiyor. Olumsuz anı sol '
                                  "tarafta ise Hughes eleme yoluyla kişiyi sağ-olumlu sayar. Bu Hughes'un gözlemine dayanan bir "
                                  'yaklaşımdır; bölümde araştırma kaynağı verilmez.'},
                     {'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': "Hughes'a göre bu tür tek bir yönlü bakıştan yalan sonucu çıkarmak hakkında ne söylenebilir?",
                      'secenekler': ['Hughes bunu en güvenilir yalan işareti sayar',
                                     "Hughes bunun yalnızca CSI'da doğru olduğunu söyler",
                                     'Hughes yön-yalan inancının güvenilmez bulunduğunu söyler',
                                     'Hughes bunu yalnızca solaklar için geçerli sayar'],
                      'dogru': 2,
                      'aciklama': 'Resimde kişi kendi sağ üstüne bakıyor. Hughes, belli bir yöne bakışın yalanı ya da uydurma anıyı '
                                  'gösterdiği inancının güvenilmez bulunduğunu, CSI gibi dizilerin bile bu yanılgıya düştüğünü yazar.'}]},
 {'id': 'ng05',
  'kitap': 'nlp',
  'bolum': 'NLP Göz Hareketleri',
  'baslik': 'Uygulama atölyesi: gözlem ve kalibrasyon',
  'alt': "Hughes'un eğitim evreleri, göz haftaları ve tetikleyici sorularla kişiye özgü harita",
  'ozet': "Bilgi tek başına işe yaramaz; Hughes'un deyişiyle asıl işi beceri yapar. Bu atölyede Six-Minute X-Ray'in eğitim planındaki göz "
          've dil alıştırmalarını, sessiz izleme egzersizini ve NLP tetikleyici sorularıyla adım adım kalibrasyonu çalışıyorsun. Bol '
          'görsel soruyla yön okuma, aynalama ve kaydetme pratiği yapacaksın; her adımda tek bir göz hareketinden kesin sonuç çıkarmamayı '
          'da.',
  'dersler': [{'baslik': "Bilgiden beceriye: Hughes'un dört eğitim evresi",
               'metin': 'Hughes eğitim planı bölümüne, davranış üzerine kitap okuyup her şeyi çözdüğünü sanan okur ile bunu gerçekten '
                        'yapan kişi arasındaki farkı vurgulayarak başlar: “Bilgi hiçbir şey yapmaz, her şeyi beceri yapar.” 6MX eğitimini '
                        'dört evreye ayırır. Görsel evrede konuşurken davranış gözlemleme becerini büyütürsün. İşitsel evrede satır '
                        'aralarını dinlemeyi ve dilin ele verdiklerini yakalamayı öğrenirsin. Yanıt evresinde görsel ve işitsel ipuçlarına '
                        "göre kendi dilini değiştirmeyi çalışırsın. Zihinsel evrede ise bütün bir Davranış Pusulası'nı kafanda oluşturup "
                        'bilgileri konuşmada bilinç dışı tepkilere dönüştürürsün. Bu atölye, bu evrelerin göz ve duyusal dil ile ilgili '
                        'kısımlarını uygulamalı hale getirir.',
               'noktalar': ['“Bilgi hiçbir şey yapmaz, her şeyi beceri yapar.” (Hughes)',
                            'Görsel evre: konuşurken davranış gözlemi',
                            'İşitsel evre: dilin ele verdiklerini dinlemek',
                            'Yanıt evresi: dili ipuçlarına göre değiştirmek',
                            'Zihinsel evre: pusulayı kafada kurup otomatikleştirmek'],
               'gorseller': []},
              {'baslik': 'Görsel evre: dörtlü yöntem ve tuğla tuğla ilerlemek',
               'metin': "Görsel evre Hughes'un “dörtlü yöntem” (quadrant method) dediği yönteme dayanır: kitaptaki görünür davranışlardan "
                        'birkaçını seçip konuşmalarda profillemeye başlarsın. Aynı anda en fazla dört davranışla sınırla; bazıları tek bir '
                        'davranışla başlamayı tercih edebilir. Yazara göre bu evre davranışları gözlemek otomatikleşsin diye en az iki ay '
                        'sürmelidir. Bir davranışı otomatik olarak fark etmeye başladığında onu dörtlüden çıkarır, yerine yenisini '
                        'koyarsın. Örneğin bütün bir haftayı yalnızca göz kırpma hızına ayırabilirsin: izlediğin videolar, sohbetlerin, '
                        'restoranda karşı masadaki insanlar. Bu otomatikleşince ikinci bir davranış eklersin ve bir iki hafta yalnızca bu '
                        'ikisini izlersin. Hughes bunu ev inşa etmeye benzetir: her tuğla iyice oturmadan bir sonrakini koymazsın.',
               'noktalar': ['Dörtlü (quadrant) yöntem: aynı anda en fazla 4 davranış',
                            'Görsel evre en az 2 ay sürmeli (yazara göre)',
                            'Otomatikleşen davranış çıkar, yenisi girer',
                            'Örnek: bir hafta yalnızca kırpma hızı',
                            'Tuğla tuğla: önceki oturmadan yenisini ekleme'],
               'gorseller': []},
              {'baslik': 'Sessiz izleme egzersizi: önce gör, sonra bağlamı bul',
               'metin': "Hughes'un sevdiği bir alıştırma: partnerinle bir film gecesi yap ama oyuncu olmayan, gerçek insanların olduğu bir "
                        'realite şovu ya da benzeri bir program seç. Bölümü iki kez izle. İlkinde ses tamamen kapalıyken kırpma hızındaki '
                        'değişimleri kimin daha çok yakalayacağı üzerine yarışın. İkincisinde sesi açın ve gözlemlediğiniz değişime hangi '
                        'bağlamın yol açtığını bulun. Yazara göre ilk izleme beynini yalnızca davranışı fark etmeye alıştırır ve ona '
                        '“nefes alma alanı” bırakır; ikinci izleme davranış ile bağlamı birbirine bağlar, böylece bir sonraki gözlem '
                        "kolaylaşır. Bunu çocuklarınla, bir arkadaşınla ya da Hughes'un şakayla dediği gibi davranış meraklısıysan bir "
                        '“randevu gecesi” olarak yapabilirsin. Bu egzersizin değeri, gözlemi (ne oldu?) ile yorumu (neden oldu?) bilinçli '
                        'olarak ayırmasıdır.',
               'noktalar': ['Gerçek insanların olduğu bir program seç',
                            '1. izleme: ses kapalı, kırpma değişimlerini yakala',
                            '2. izleme: ses açık, değişimin bağlamını bul',
                            'Önce gözlem, sonra yorum: ikisini ayır',
                            'Partner, çocuk ya da arkadaşla yapılabilir'],
               'gorseller': []},
              {'baslik': 'Göz haftaları: planın göze ayrılan adımları',
               'metin': "Hughes'un 25 haftalık örnek planında gözlere ayrılmış haftalar var. 2. hafta: tanıştığın herkeste GHT'yi "
                        'profille; fikirlerini sunarken o yöne kayabileceğini fark et ve ters yöne kaydığında karşındakinin yüz ifadesini '
                        'izle. 3. hafta: her konuşmada göz kapağı hızı ve kırpma hızını profille; hızlanma ve yavaşlamaları gördüğün '
                        'anları mümkün olduğunca not et. 4. hafta: onay bakışlarına bak, dikkatin kime gittiğini ve birinin onay için '
                        'başkasına bakıp bakmadığını izle; kendini tanıtırken ya da market kasasında bile kaş selamı yapıp kimin otomatik '
                        'olarak karşılık verdiğini gör. 15. haftada Hughes önemli bir uyarı yapar: aldatma çoğu insanın sandığı gibi '
                        'değildir; “aldatma” davranışlarını çoğu zaman kişi yalnızca stresliyken görürüz, bu yüzden bir “stres dedektörü” '
                        'olmayı öğren. 24. haftada her etkileşim için küçük not kâğıtlarına dörtlüler çizip en zorlandığın davranışlarla '
                        'başlarsın; 25. haftada kendi başına bir Davranış Pusulası doldurabilmen ve gerçek insanların olduğu bir programda '
                        'pusuladaki kaç öğeyi yakalayabileceğini denemen beklenir.',
               'noktalar': ['2. hafta: GHT; o yöne kay, ters yönde yüz ifadesini izle',
                            '3. hafta: Shutter Speed ve kırpma hızı, değişimleri not et',
                            '4. hafta: onay bakışları ve kaş selamı (kasada bile)',
                            '15. hafta: “aldatma” davranışları çoğu zaman sadece stres',
                            '24-25. hafta: not kâğıdında dörtlüler, sonra tam pusula'],
               'gorseller': []},
              {'baslik': 'Eye Home ve temel çizgi alıştırması',
               'metin': "Eye Home'u önce kendinde dene: en sevdiğin şarkının altıncı kelimesini ve evine en yakın alışveriş merkezinde "
                        'sağdan üçüncü mağazayı düşün; gözlerinin iki soruda farklı yönlere gidip gitmediğine dikkat et. Sonra bir '
                        'arkadaşınla çalış: önce adı gibi kolay sorular sor (gözlerin kıpırdamaması normal), sonra biraz düşünmeyi '
                        'gerektiren tarafsız sorulara geç: bir yerde ne kadar yaşadığı, günde kaç kişiyle görüştüğü gibi. Gözlerinin '
                        "çoğunlukla gittiği yeri onun Eye Home'u olarak not et; görsel ya da duygusal bellek isteyen soruların farklı bir "
                        "yön getirebileceğini de kaydet. Hughes'un jüri transkriptini model al: hangi soruda gözler nereye gitti, bunu "
                        "satır satır yaz. Son olarak duygusal bir konuda aşağı bakışı ayrı işaretle; Hughes'a göre bu tüm kültürlerde "
                        'görülür ve sapma sayılmamalıdır. Bu alıştırmanın amacı kimseyi yakalamak değil, temel çizgi kavramını kendi '
                        'gözünle görmektir.',
               'noktalar': ["Kendinde dene: şarkının 6. kelimesi, AVM'de sağdan 3. mağaza",
                            'Kolay sorular: göz hareketi beklenmez',
                            "Tarafsız düşünme soruları: Eye Home'u ortaya çıkarır",
                            'Soru-yön eşleşmesini satır satır yaz',
                            'Duygusal konuda aşağı bakışı ayrıca işaretle'],
               'gorseller': []},
              {'baslik': 'NLP tetikleyici sorularıyla adım adım kalibrasyon',
               'metin': 'NLP eğitmenleri haritanın her kişide kalibre edilmesi gerektiğini söyler. Bunu bir alıştırmaya dönüştürmek için '
                        'şu adımları izleyebilirsin. 1) Kişiye hangi elini kullandığını sor; solaklarda tarafların ters olabileceğini '
                        'aklında tut. 2) Rahat bir ortam kur ve bunun bir oyun olduğunu söyle; sınav havası gerginlik yaratır. 3) Her '
                        'konum için iki üç tetikleyici soru sor: Vr için evinin pencere sayısı ya da birinin göz rengi; Vc için mor '
                        'benekli fil; Ar için sevdiği bir şarkıyı içinden mırıldanmak; Ac için bir melodiyi tersten çalmak; K için sıcak '
                        'bir banyonun hissi; Ad için kendine cesaret veren bir cümle ya da alfabeyi bir harften saymak. 4) Her soruda '
                        'gözün gittiği yönü KİŞİNİN KENDİ açısından kaydet; karşıdan baktığın için sağ ve solu aynala. 5) Sonuçlardan o '
                        'kişiye özgü bir harita çıkar ve klasik haritayla karşılaştır; uymayan konumları da not et. 6) Bu haritayı yalan '
                        'tespitine çevirme: araştırmalar göz yönü ile yalan arasında bir ilişki bulmadı.',
               'noktalar': ['1) El tercihini sor (solakta ters olabilir)',
                            '2) Rahat, oyun havasında bir ortam kur',
                            '3) Her konum için 2-3 tetikleyici soru',
                            '4) Yönü kişinin kendi açısından kaydet (aynala)',
                            '5) Kişiye özgü harita çıkar, klasik haritayla karşılaştır',
                            '6) Yalan tespitine çevirme'],
               'gorseller': []},
              {'baslik': 'Gözlem defteri: isabetleri ve ıskaları birlikte yaz',
               'metin': 'Hughes kendini not ve kayıt konusunda takıntılı biri olarak tanımlar ve gelişim günlükleri tutmanın süreci '
                        'hızlandıracağını söyler. Bu alışkanlığı bilimsel bir korumayla birleştir. Her gözleminde dört sütun tut: soru ya '
                        'da konu, gözlenen davranış (yön, kırpma hızı vb.), tahminin ve sonradan öğrendiğin gerçek. Böylece yalnızca tutan '
                        'tahminlerini değil tutmayanları da görürsün. Wiseman ve arkadaşları göz-yalan inancının, uyan örnekleri '
                        'hatırlayıp uymayanları unutmaktan doğan yanıltıcı korelasyonla sürdüğünü öne sürdü; defter bu tuzağa karşı en '
                        'pratik panzehirdir. Birkaç hafta sonra hangi gözlemlerin gerçekten işe yaradığını kendi verinle '
                        'değerlendirebilirsin.',
               'noktalar': ['Hughes: günlük tutmak gelişimi hızlandırır',
                            'Dört sütun: konu, davranış, tahmin, gerçek',
                            'Iskaları da yaz',
                            'Yanıltıcı korelasyona karşı panzehir'],
               'gorseller': []},
              {'baslik': 'İşitsel evre: kulakla çalışmak',
               'metin': 'İşitsel evrede yalnızca dil bilgisi ararsın; bunun güzel yanı televizyon, podcast, röportaj, çevrim içi videolar '
                        've gündelik sohbetlerle yapılabilmesidir. Hughes bu evrede zamirleri, sıfatları ve duyusal tercihi dinlemeyi '
                        "önerir; bu atölye için en önemlisi duyusal tercihtir. Bir podcast'i yalnızca konuğun duyusal tercihini bulmak "
                        'için dinle. Hughes ayrıca bir TV konuşmasını gözlerin kapalı dinlemeyi önerir; görüntü olmadan kulağın kelimelere '
                        'daha iyi odaklanır. Yazara göre birkaç aylık pratikten sonra görsel becerileri işitsel becerilerin üstüne '
                        'katmanlarsın ve bu birleşim bir “süper güç” gibi hissettirmeye başlar. Bu pratiği yaparken duyduğun duyusal '
                        'kelimeleri görsel, işitsel ve kinestetik diye üç sütunda say; bir sohbette hangi sütunun ağır bastığını görmek '
                        'kulağını hızla eğitir.',
               'noktalar': ['İşitsel evre: TV, podcast, röportaj, video, sohbet',
                            'Dinlenecekler: zamirler, sıfatlar, duyusal tercih',
                            "Podcast'i yalnızca duyusal tercih için dinle",
                            'Gözler kapalı dinle: kulak kelimeye odaklanır',
                            'Kelimeleri V/A/K sütunlarında say'],
               'gorseller': []},
              {'baslik': 'Yanıt evresi: gözlemi dile çevirmek',
               'metin': 'Yanıt evresinde odak, karşındakinin davranışlarına uygun olarak kendi iletişimini değiştirmektir. Hughes '
                        "başlangıçta bir Davranış Pusulası'nı TV izlerken doldurmayı, doldururken videoyu durdurup topladığın bilgilere "
                        'göre kendini nasıl farklı ifade edeceğini yazmayı ve sesli prova etmeyi önerir. Pusulayı geliştirirken kendine '
                        'sorman gereken sorulardan bazıları bu ünitenin konularıyla doğrudan ilgilidir: “Onun duyusal kelimeleriyle nasıl '
                        'bağ kuracağım?”, “Ondan bir şey isterken hangi yöne eğileceğim?” (GHT) ve “Şu konudan söz edilirken şu davranışı '
                        'gördüm; bu, uyumunu nasıl etkiler?” Yazara göre pratik ilerledikçe bu sorular otomatikleşir ve bu, sandığın kadar '
                        'uzun sürmez. Burada sağlıklı çizgi şudur: gözlemi karşındakini daha iyi anlamak ve onun anladığı dilden konuşmak '
                        'için kullan, onu iradesi dışında bir yere itmek için değil.',
               'noktalar': ['Pusulayı TV izlerken doldur, durdur, ifadeni yeniden yaz',
                            'Yazdığını sesli prova et',
                            'Soru: duyusal kelimeleriyle nasıl bağ kurarım?',
                            'Soru: hangi yöne eğilirim? (GHT)',
                            'Soru: hangi konuda hangi davranışı gördüm?'],
               'gorseller': []},
              {'baslik': 'Zihinsel evre: veri toplamayı otomatikleştirmek',
               'metin': 'Zihinsel evrede Hughes teknikleri bilinç dışına yerleştirmek için yine adım adım gitmeyi önerir. İlk iş olarak '
                        'kırpma hızındaki değişimleri belleğine kaydetmeye başla; kırpma hızını neyin değiştirdiğini ezberledikçe '
                        'iletişiminin ve dilinin kendiliğinden değişmeye başlayacağını söyler. Bu evrenin ilk önceliği veri edinmedir: '
                        'gözlediğin davranış profillerini hatırlamak ve gerçek zamanda onlara göre davranmak. Zamanını diğer üç evreyi '
                        "birleştirerek bunları bilinç dışı bir sürece dönüştürmeye ayırırsın. Yıl boyunca bir Davranış Pusulası'nı yanında "
                        'tutup becerilerini keskinleştirmeye devam etmeni önerir.',
               'noktalar': ['İlk adım: kırpma hızı değişimlerini belleğe kaydet',
                            'Öncelik: veri edinme ve gerçek zamanda kullanma',
                            'Üç evreyi birleştirip otomatikleştir',
                            'Pusulayı yıl boyu yanında tut'],
               'gorseller': []},
              {'baslik': 'Sorumlu gözlemcinin kontrol listesi',
               'metin': 'Bütün bu alıştırmaları bir araya getiren basit bir kontrol listesi: Birincisi, önce temel çizgi; kişinin '
                        'normalini bilmeden hiçbir değişikliği yorumlama. İkincisi, tek sinyal yetmez; göz yönü, kırpma hızı ve diğer '
                        'işaretler aynı anda ve aynı konu etrafında birikiyorsa dikkat et. Üçüncüsü, bağlam şart; duygusal bir soru aşağı '
                        "bakış, sınav gerginliği hızlı kırpma getirebilir. Dördüncüsü, Hughes'un 15. hafta uyarısını unutma: “aldatma” "
                        "sanılan davranışlar çoğu zaman yalnızca strestir. Beşincisi, göz yönünden yalan sonucu çıkarma; Wiseman 2012'nin "
                        'üç çalışması bunu desteklemedi. Altıncısı, bir sapma gördüğünde yargı yerine soru üret: konuyu nazikçe aç, dinle '
                        've gözlem defterine yaz.',
               'noktalar': ['Önce temel çizgi',
                            'Tek sinyal yetmez; birikime bak',
                            'Bağlam şart (duygu, gerginlik)',
                            '“Aldatma” davranışı çoğu zaman stres (Hughes, 15. hafta)',
                            'Göz yönü yalan kanıtı değil (Wiseman 2012)',
                            'Sapma → soru üret, yargı değil'],
               'gorseller': []}],
  'puf': ['Bu hafta yalnızca bir davranış seç (ör. kırpma hızı) ve her yerde onu izle; ikinci davranışı ancak ilki otomatikleşince ekle.',
          "Aynı anda dörtten fazla davranışı izlemeye çalışma; Hughes'un dörtlü kuralı bu yüzden var.",
          'Bir realite şovunu önce sessiz, sonra sesli izle: önce davranışı yakala, sonra nedenini bul.',
          'Kalibrasyonda gördüğün yönü hemen “kişinin kendi açısından” yaz; sonradan çevirmeye çalışırsan karıştırırsın.',
          'Tetikleyici soruları sohbet içinde, oyun havasında sor; sınav havası gerginlik ve hızlı kırpma getirir.',
          'Kalibrasyon için kolay sorular (adın ne?) işe yaramaz; biraz düşünmeyi gerektiren tarafsız sorular seç.',
          'Kalibrasyon sonucunu klasik haritayla karşılaştır; uymayan konumlar bir hata değil, o kişinin örüntüsüdür.',
          'Gözlem defterine tahminini ve sonradan öğrendiğin gerçeği birlikte yaz; ıskaları da say.',
          'Market kasasında samimi bir kaş selamı dene; kaç kişinin karşılık verdiğini gör.',
          "Bir podcast'i yalnızca duyusal kelimeler için dinle ve V/A/K sütunlarına çentik at.",
          'TV izlerken arada durdurup “bu kişiye nasıl konuşurdum?” diye bir cümle yaz ve sesli söyle.',
          'Hızlı kırpma ya da yön değişimi gördüğünde önce “bu kişi stresli olabilir mi?” diye düşün.',
          'Birini okuduğunu düşündüğünde bunu ona karşı kullanma; amacın anlamak ve daha iyi iletişim kurmak olsun.'],
  'senaryolar': [{'durum': 'Kalibrasyon alıştırmasında arkadaşına “Evinin kaç penceresi var?” diye soruyorsun. Karşında oturuyorsun ve '
                           'gözlerinin senin sağına, yukarı kaydığını görüyorsun.',
                  'soru': 'Defterine ne yazmalısın?',
                  'secenekler': ['Vr sorusu: kişinin kendi sol üstü',
                                 'Vr sorusu: kişinin kendi sağ üstü',
                                 'Vr sorusu: kişi yalan söyledi',
                                 'Vr sorusu: kişi işitsel bir tip olabilir'],
                  'dogru': 0,
                  'aciklama': 'Gözlemcinin sağı kişinin kendi soludur. Yön her zaman kişinin kendi açısından kaydedilir; yorum yerine '
                              'gözlem yazılır.'},
                 {'durum': 'Kalibrasyonun sonunda arkadaşının haritası klasik haritadan farklı çıkıyor: hatırlama sorularında sol üst '
                           'yerine sağ üste bakıyor.',
                  'soru': 'Bu sonucu nasıl değerlendirirsin?',
                  'secenekler': ['Arkadaşın soruları yanlış anlamış; alıştırmayı baştan yap',
                                 'Arkadaşın hatırlama sorularında yalan söylemiş olmalı',
                                 'Bu onun kişisel örüntüsü olabilir; not et ve sorularla doğrula',
                                 'Klasik harita kesin doğru olduğu için arkadaşın sonuçları geçersiz'],
                  'dogru': 2,
                  'aciklama': 'NLP eğitmenleri bile haritanın bir genelleme olduğunu söyler; kişiye özgü örüntü farklı çıkabilir. Bu bir '
                              'hata ya da yalan işareti değil, kalibrasyonun amacıdır.'},
                 {'durum': 'Partnerinle bir realite şovunu sesi kapalı izliyorsunuz. Bir yarışmacının kırpma hızının bir anda arttığını '
                           'ikiniz de fark ediyorsunuz.',
                  'soru': "Hughes'un egzersizine göre bir sonraki adım ne olmalı?",
                  'secenekler': ['Yarışmacının yalan söylediğine karar verip bölümü kapatmak',
                                 'Sahneyi sesli izleyip değişime yol açan bağlamı bulmak',
                                 'Kırpma hızını önemsemeyip yalnızca göz bebeklerine bakmak',
                                 'Aynı sahneyi ses kapalı defalarca izleyip saymaya devam etmek'],
                  'dogru': 1,
                  'aciklama': 'Egzersizin ikinci adımı bölümü sesli izleyip gözlenen değişimin bağlamını bulmaktır; bu, davranış ile '
                              'bağlamı birbirine bağlar.'},
                 {'durum': 'Görsel evreye yeni başladın ve hevesle aynı anda yedi farklı davranışı (kırpma, GHT, göz bebeği, onay bakışı, '
                           'kaş selamı vb.) izlemeye çalışıyorsun; hiçbirini tam yakalayamıyorsun.',
                  'soru': "Hughes'un önerisine göre ne yapmalısın?",
                  'secenekler': ['Daha da fazla davranış ekleyip yoğunluğu artırmak',
                                 'Görsel evreyi tamamen atlayıp işitsel evreye geçmek',
                                 'Yalnızca videolarla çalışıp gerçek sohbetlerde hiç denememek',
                                 'En fazla dört, hatta tek davranışa inip sırayla eklemek'],
                  'dogru': 3,
                  'aciklama': "Hughes'un dörtlü yönteminde aynı anda en fazla dört davranış izlenir; bazıları tek davranışla başlar. Bir "
                              'davranış otomatikleşince yenisi eklenir.'},
                 {'durum': 'Bir arkadaşınla Eye Home çalışırken ona adını soruyorsun; gözleri hiç kıpırdamıyor. Arkadaşın “Demek ki Eye '
                           "Home'um yok” diyor.",
                  'soru': 'Ona ne söylersin?',
                  'secenekler': ['Ad gibi kolay bilgi arama gerektirmez; düşündüren sorular soralım',
                                 "Eye Home'u olmayan kişiler genellikle yalan söylemeye yatkındır",
                                 "Gözlerin kıpırdamıyorsa Eye Home'un tam ortadadır, başka soruya gerek yok",
                                 'Bu, senin kinestetik bir tip olduğunu kesin olarak gösterir'],
                  'dogru': 0,
                  'aciklama': "Hughes'un transkriptinde de ad sorusunda göz hareketi olmaz; kolay bilgi için zihinsel arama gerekmez. Eye "
                              "Home'u ortaya çıkarmak için biraz düşünmeyi gerektiren tarafsız sorular sorulur."},
                 {'durum': 'Bir iş görüşmesinde aday bir soruya cevap verirken gözlerini temel çizgisinden farklı bir yöne kaydırıyor ve '
                           'kırpma hızı artıyor.',
                  'soru': 'Kontrol listesine göre en sorumlu davranış hangisi?',
                  'secenekler': ['Adayın yalan söylediğine karar verip görüşmeyi hızla bitirmek',
                                 'Stres olabileceğini düşünüp konuyu nazikçe açmak, not almak',
                                 'Adayın gözlerine daha yakından bakıp onu sıkıştırmak',
                                 'Hiçbir şey not etmeden konuyu tamamen değiştirmek'],
                  'dogru': 1,
                  'aciklama': "Hughes'a göre “aldatma” sanılan davranışlar çoğu zaman yalnızca strestir ve göz yönünden yalan sonucu "
                              'çıkarılamaz. Doğru yaklaşım merakla soru üretmek ve not almaktır.'},
                 {'durum': 'Yanıt evresi alıştırmasında bir röportaj izliyorsun. Konuk sürekli “içime sinmedi”, “ağır geldi”, “sağlam bir '
                           'temel” gibi ifadeler kullanıyor.',
                  'soru': 'Videoyu durdurup yazacağın en uygun cümle hangisi?',
                  'secenekler': ['“Size bu projenin genel resmini net bir şekilde göstereyim.”',
                                 '“Bu fikir kulağa nasıl geliyor, biraz konuşalım mı?”',
                                 '“Bunun size sağlam ve rahat hissettirmesi için ne lazım?”',
                                 '“Projenin vizyonuna birlikte bakalım, ufku görelim.”'],
                  'dogru': 2,
                  'aciklama': 'Konuğun dili kinestetik. Yanıt evresinde onun duyusal kelimeleriyle bağ kuran cümle yazılır: sağlam, rahat, '
                              'hissettirmek.'},
                 {'durum': 'Gözlem defterini inceliyorsun: göz yönüne dayanarak yaptığın on tahminin üçü tuttu, yedisi tutmadı; ama '
                           'aklında yalnızca tutan üçü kalmıştı.',
                  'soru': 'Bu deneyim hangi kavramı en iyi gösterir?',
                  'secenekler': ['Davranışsal sürükleme', 'Duyusal uyum', 'Onay bakışı', 'Yanıltıcı korelasyon'],
                  'dogru': 3,
                  'aciklama': 'Uyan örnekleri hatırlayıp uymayanları unutmak yanıltıcı korelasyondur; Wiseman ekibi göz-yalan inancının '
                              'bununla sürdüğünü öne sürdü. Defter bu tuzağı görünür kılar.'}],
  'sorular': [{'soru': "Hughes'a göre eğitim planının özünü anlatan söz hangisidir?",
               'secenekler': ['“Bilgi hiçbir şey yapmaz, her şeyi beceri yapar.”',
                              '“Gözler ruhun penceresidir, gerisi ayrıntıdır.”',
                              '“Her yalan mutlaka bir göz hareketi bırakır.”',
                              '“Az gözlem, çok yorum; sezgine güven.”'],
               'dogru': 0,
               'aciklama': 'Hughes okumakla yapmak arasındaki farkı vurgular: bilgi tek başına işe yaramaz, beceri her şeyi yapar.',
               'zorluk': 1},
              {'soru': "Hughes'un 6MX eğitim evreleri sırasıyla hangileridir?",
               'secenekler': ['İşitsel, görsel, zihinsel, yanıt',
                              'Görsel, işitsel, yanıt, zihinsel',
                              'Zihinsel, görsel, işitsel ve en son yanıt',
                              'Yanıt, görsel, zihinsel, işitsel'],
               'dogru': 1,
               'aciklama': 'Dört evre sırasıyla görsel, işitsel, yanıt ve zihinseldir.',
               'zorluk': 2},
              {'soru': 'Görsel evrede aynı anda en fazla kaç davranış izlenmesi önerilir?',
               'secenekler': ['İki', 'Altı ya da yedi', 'Dört', 'On'],
               'dogru': 2,
               'aciklama': 'Dörtlü yöntemde aynı anda en fazla dört davranış izlenir; bazıları tek davranışla başlar.',
               'zorluk': 1},
              {'soru': "Hughes'a göre görsel evre en az ne kadar sürmelidir?",
               'secenekler': ['Bir hafta', 'On gün', 'Altı ay', 'İki ay'],
               'dogru': 3,
               'aciklama': 'Davranışları gözlemek otomatikleşsin diye görsel evre en az iki ay sürmelidir.',
               'zorluk': 2},
              {'soru': 'Sessiz izleme egzersizinde ilk izleme nasıl yapılır?',
               'secenekler': ['Ses kapalı, kırpma değişimi yakalanır',
                              'Ses açık, yalnızca diyaloglar dinlenir',
                              'Gözler kapalı, yalnızca ses dinlenir',
                              'Hızlandırılmış, yalnızca yüzlere bakılır'],
               'dogru': 0,
               'aciklama': 'İlk izlemede ses kapalıdır ve kırpma değişimleri yakalanır; ikinci izlemede ses açılıp bağlam bulunur.',
               'zorluk': 1},
              {'soru': 'Sessiz izleme egzersizinde neden gerçek insanların olduğu bir program seçilir?',
               'secenekler': ['Daha kısa oldukları için',
                              'Davranışlar doğal, oynanmamış olsun diye',
                              'Seslerinin daha net olması için',
                              'Göz bebeklerinin ekranda daha büyük görünmesi için'],
               'dogru': 1,
               'aciklama': 'Hughes oyuncu olmayan, gerçek insanların olduğu programları önerir; oyunculuk davranışları yapay hale '
                           'getirebilir.',
               'zorluk': 2},
              {'soru': "Hughes'un planında GHT'ye ayrılan hafta hangisidir?",
               'secenekler': ['4. hafta', '15. hafta', '2. hafta', '21. hafta'],
               'dogru': 2,
               'aciklama': "2. hafta tanışılan herkeste GHT'yi profillemeye ayrılmıştır.",
               'zorluk': 2},
              {'soru': 'Planın 3. haftasında hangi göz davranışları çalışılır?',
               'secenekler': ['Onay bakışları ve kaş selamı',
                              'Göz bebeği ve göz teması',
                              'GHT ve Eye Home',
                              'Göz kapağı hızı ve kırpma hızı'],
               'dogru': 3,
               'aciklama': '3. hafta her konuşmada Shutter Speed ve kırpma hızını profillemeye ayrılmıştır.',
               'zorluk': 2},
              {'soru': 'Planın 4. haftasında kaş selamı hangi ortamda bile denenebilir?',
               'secenekler': ['Market kasasında', 'Yalnızca iş toplantısında', 'Yalnızca aile içinde', 'Yalnızca telefonda'],
               'dogru': 0,
               'aciklama': 'Hughes kendini tanıtırken ya da kasa kuyruğunda bile kaş selamı yapıp kimin karşılık verdiğini görmeyi önerir.',
               'zorluk': 1},
              {'soru': 'Hughes 15. haftada aldatma hakkında hangi uyarıyı yapar?',
               'secenekler': ['Aldatma davranışları her zaman yalanı gösterir',
                              '“Aldatma” davranışları çoğu zaman sadece strestir',
                              'Aldatma yalnızca gözlerden okunur',
                              'Aldatmayı yalnızca polisler görebilir'],
               'dogru': 1,
               'aciklama': "Hughes'a göre aldatma davranışı sanılanları çoğu zaman kişi yalnızca stresliyken görürüz; bu yüzden “stres "
                           'dedektörü” olmayı önerir.',
               'zorluk': 2},
              {'soru': 'Kalibrasyonun ilk adımı olarak kişiye ne sorulur?',
               'secenekler': ['Gözlerinin hangi renk olduğu',
                              'Doğum tarihi ve burcu',
                              'Hangi elini kullandığı',
                              'En sevdiği rengin ne olduğu'],
               'dogru': 2,
               'aciklama': 'Klasik harita sağ elini kullananlar için çizildiğinden ve solaklarda taraflar ters olabileceğinden önce el '
                           'tercihi sorulur.',
               'zorluk': 2},
              {'soru': 'Kalibrasyonda gözün yönü hangi açıdan kaydedilmelidir?',
               'secenekler': ['Gözlemcinin kendi açısından',
                              'Odadaki kapının yönüne göre',
                              'Saat kadranına göre rastgele',
                              'Kişinin kendi açısından'],
               'dogru': 3,
               'aciklama': 'Harita kişinin kendi açısından tanımlanır; karşıdan bakan gözlemci sağ ve solu aynalayarak kaydetmelidir.',
               'zorluk': 2},
              {'soru': 'Kalibrasyonda Ac konumu için hangi tetikleyici soru kullanılır?',
               'secenekler': ['Bir melodiyi tersten çalınca nasıl olur?',
                              'Evinin kaç penceresi var?',
                              'Sıcak bir banyonun bedende bıraktığı his nasıldır?',
                              'Alfabeyi M harfinden say.'],
               'dogru': 0,
               'aciklama': 'Hiç duyulmamış bir sesi zihinde kurmak işitsel kurgudur (Ac).',
               'zorluk': 2},
              {'soru': 'Kalibrasyon sonucu klasik haritadan farklı çıkarsa ne yapılır?',
               'secenekler': ['Sonuç tamamen atılır ve test baştan tekrarlanır',
                              'Uymayan konumlar kişisel örüntü olarak not edilir',
                              'Kişinin yalan söylediği sonucuna varılır',
                              'Klasik harita kişiye olduğu gibi, zorla uygulanır'],
               'dogru': 1,
               'aciklama': 'Kalibrasyonun amacı kişiye özgü haritayı bulmaktır; uymayan konumlar hata değil, veridir.',
               'zorluk': 2},
              {'soru': 'Gözlem defterinde hangi dört sütun önerilir?',
               'secenekler': ['Tarih, saat, yer ve hava durumu',
                              'Ad, yaş, meslek ve yaşadığı şehir',
                              'Konu, davranış, tahmin, gerçek',
                              'Renk, ses, koku ve tat izlenimi'],
               'dogru': 2,
               'aciklama': 'Konu, gözlenen davranış, tahmin ve sonradan öğrenilen gerçek; böylece ıskalar da görünür olur.',
               'zorluk': 2},
              {'soru': "Hughes'a göre işitsel evrede hangi üç şey dinlenir?",
               'secenekler': ['Ses tonu, konuşma hızı ve vurgu yeri',
                              'Fiiller, edatlar ve bağlaçlar',
                              'Kahkaha, iç çekiş ve öksürük',
                              'Zamirler, sıfatlar, duyusal tercih'],
               'dogru': 3,
               'aciklama': 'Hughes işitsel evrede zamirleri, sıfatları ve duyusal tercihi dinlemeyi önerir.',
               'zorluk': 2},
              {'soru': "Hughes'un işitsel evre için önerdiği alıştırmalardan biri hangisidir?",
               'secenekler': ['Bir TV konuşmasını gözler kapalı dinlemek',
                              'Sessiz bir filmi baştan sona izlemek',
                              'Aynada kendi yüzünü dakikalarca izlemek',
                              'Yalnızca yazılı röportaj metinleri okumak'],
               'dogru': 0,
               'aciklama': "Hughes bir TV konuşmasını gözler kapalı dinlemeyi önerir; ayrıca podcast'i yalnızca duyusal tercih için "
                           'dinlemek de bir alıştırmadır.',
               'zorluk': 2},
              {'soru': 'Yanıt evresinde Davranış Pusulası nasıl çalışılır?',
               'secenekler': ['Yalnızca kitaptan ezberlenir, pratik yapılmaz',
                              'TV izlerken doldurulur, ifade yeniden yazılır',
                              'Yalnızca gerçek müşterilerle canlı denenir',
                              'Bir kez doldurulup bir daha hiç bakılmaz'],
               'dogru': 1,
               'aciklama': 'Hughes pusulayı TV izlerken doldurmayı, durdurup ifadeni yeniden yazmayı ve sesli prova etmeyi önerir.',
               'zorluk': 2},
              {'soru': 'Zihinsel evrenin ilk önceliği nedir?',
               'secenekler': ['Kitaptaki yeni davranışları öğrenmek',
                              'Kitabı baştan sona yeniden okumak',
                              'Veri edinmek ve gerçek zamanda kullanmak',
                              'Görsel evreyi en baştan tekrarlamak'],
               'dogru': 2,
               'aciklama': "Hughes'a göre bu evrenin ilk önceliği gözlenen profilleri hatırlamak ve gerçek zamanda kullanmaktır.",
               'zorluk': 3},
              {'soru': "Zihinsel evrede Hughes'un önerdiği ilk somut adım hangisidir?",
               'secenekler': ['Göz bebeği değişimlerini fotoğraflamak',
                              'Onay bakışlarını saymak',
                              'GHT tarafını yüksek sesle söylemek',
                              'Kırpma hızı değişimlerini belleğe kaydetmek'],
               'dogru': 3,
               'aciklama': 'Hughes kırpma hızı değişimlerini ve nedenlerini ezberlemeyi ilk adım olarak önerir.',
               'zorluk': 3},
              {'soru': 'Sorumlu gözlemcinin kontrol listesinde ilk madde hangisidir?',
               'secenekler': ['Önce temel çizgi', 'Önce yalanı yakala', 'Önce el tercihini değiştir', 'Önce kararını ver'],
               'dogru': 0,
               'aciklama': 'Kişinin normalini bilmeden hiçbir değişiklik yorumlanmaz.',
               'zorluk': 1},
              {'soru': 'Kontrol listesine göre bir sapma gördüğünde ne yapmalısın?',
               'secenekler': ['Kişiyi hemen yüzleştirip açıklama istemek',
                              'Soru üretip konuyu nazikçe açmak',
                              'Görmezden gelip konuyu değiştirmek',
                              'Sapmayı yalanın kanıtı olarak kaydetmek'],
               'dogru': 1,
               'aciklama': 'Sapma bir merak sebebidir: konuyu nazikçe aç, dinle ve gözlem defterine yaz.',
               'zorluk': 1}],
  'kartlar': [{'on': "Hughes'un eğitim sözü", 'arka': '“Bilgi hiçbir şey yapmaz, her şeyi beceri yapar.”'},
              {'on': 'Dört evre', 'arka': 'Görsel → işitsel → yanıt → zihinsel'},
              {'on': 'Dörtlü (quadrant) yöntem', 'arka': 'Aynı anda en fazla 4 davranış izle; otomatikleşeni çıkar, yenisini ekle'},
              {'on': 'Görsel evre süresi', 'arka': 'En az 2 ay (yazara göre)'},
              {'on': 'Tuğla benzetmesi', 'arka': 'Her davranış iyice oturmadan bir sonrakini ekleme'},
              {'on': 'Sessiz izleme: 1. tur', 'arka': 'Ses kapalı; kırpma değişimlerini yakala'},
              {'on': 'Sessiz izleme: 2. tur', 'arka': 'Ses açık; değişimin bağlamını bul'},
              {'on': '2. hafta', 'arka': 'GHT profili; o yöne kay, ters yönde yüz ifadesini izle'},
              {'on': '3. hafta', 'arka': 'Shutter Speed ve kırpma hızı; değişimleri not et'},
              {'on': '4. hafta', 'arka': 'Onay bakışları ve kaş selamı (kasa kuyruğunda bile)'},
              {'on': '15. hafta uyarısı', 'arka': '“Aldatma” davranışları çoğu zaman sadece stres; stres dedektörü ol'},
              {'on': '24. ve 25. hafta', 'arka': 'Not kâğıdında dörtlüler; sonra tek başına tam Davranış Pusulası'},
              {'on': 'Kalibrasyon adım 1', 'arka': 'El tercihini sor; solakta taraflar ters olabilir'},
              {'on': 'Kalibrasyon adım 4', 'arka': 'Yönü kişinin kendi açısından kaydet; karşıdan bakarken aynala'},
              {'on': 'Kalibrasyon adım 5', 'arka': 'Kişiye özgü harita çıkar, klasik haritayla karşılaştır'},
              {'on': 'Kalibrasyon adım 6', 'arka': 'Haritayı yalan tespitine çevirme'},
              {'on': 'Kalibrasyonda kolay sorular', 'arka': 'İşe yaramaz; göz hareketi gerektirmez. Düşündüren tarafsız sorular seç'},
              {'on': 'Gözlem defteri sütunları', 'arka': 'Konu, davranış, tahmin, gerçek'},
              {'on': 'İşitsel evrede dinlenenler', 'arka': 'Zamirler, sıfatlar, duyusal tercih'},
              {'on': 'Gözler kapalı dinleme', 'arka': 'Görüntü olmadan kulak kelimelere daha iyi odaklanır'},
              {'on': 'Yanıt evresi alıştırması', 'arka': "TV'de pusulayı doldur, durdur, ifadeni yeniden yaz, sesli prova et"},
              {'on': 'Yanıt evresi soruları',
               'arka': 'Duyusal kelimeleriyle nasıl bağ kurarım? Hangi yöne eğilirim? Hangi konuda hangi davranış?'},
              {'on': 'Zihinsel evre önceliği', 'arka': 'Veri edinme ve gerçek zamanda kullanma'},
              {'on': 'Kontrol listesi özeti', 'arka': 'Temel çizgi, birikim, bağlam, stres, göz≠yalan, soru üret'}],
  'gorsel_sorular': [{'gorsel': 'g_kisi_sol',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Karşında oturan arkadaşın bir kalibrasyon sorusunda gözlerini resimdeki gibi kaydırıyor. Defterine hangi '
                              'yönü yazmalısın?',
                      'secenekler': ['Kişinin kendi sağı', 'Kişinin kendi solu', 'Kişinin sağ üstü', 'Tam karşıya, merkeze'],
                      'dogru': 1,
                      'aciklama': 'Gözler izleyenin sağına, yatay kaymış. Aynalama kuralı: resimde kişinin sağı izleyenin solunda görünür. '
                                  'Yani kişi kendi soluna bakıyor; defter her zaman kişinin kendi açısından tutulur.'},
                     {'gorsel': 'g_kisi_sol_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Kalibrasyonda “Evinin kaç penceresi var?” sorusuna gözler resimdeki gibi gitti. Bu, klasik haritanın Vr '
                              'beklentisiyle uyumlu mu?',
                      'secenekler': ['Hayır; Vr için kişinin sağ üstü beklenir',
                                     'Hayır; Vr yatay bir konumdur',
                                     'Evet; harita Vr için kişinin sol üstünü bekler',
                                     'Evet; ama bu kişinin yalan söylemediğini kanıtlar'],
                      'dogru': 2,
                      'aciklama': 'Gözler izleyenin sağına ve yukarı: kişinin kendi sol üstü. Aynalama kuralı: resimde kişinin sağı '
                                  "izleyenin solunda görünür. Klasik harita Vr'yi kişinin sol üstüne koyar; yani bu gözlem haritayla "
                                  'uyumlu. Ama uyum doğruluğun kanıtı değildir.'},
                     {'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': '“Mor benekli bir fil hayal et” dediğinde gözler resimdeki gibi gitti. Kalibrasyon defterine en uygun kayıt '
                              'hangisi?',
                      'secenekler': ['Vc sorusu → kişinin sağ üstü (haritayla uyumlu)',
                                     'Vc sorusu → kişinin sol üstü (haritayla uyumlu)',
                                     'Vc sorusu → kişinin sağ üstü (haritadan farklı)',
                                     'Vc sorusu → kişi büyük olasılıkla yalan söylüyor'],
                      'dogru': 0,
                      'aciklama': 'Gözler izleyenin soluna ve yukarı: kişinin kendi sağ üstü. Aynalama kuralı: resimde kişinin sağı '
                                  "izleyenin solunda görünür. Klasik harita Vc'yi kişinin sağ üstüne koyar, bu yüzden kayıt “haritayla "
                                  'uyumlu” olur.'},
                     {'gorsel': 'g_kisi_sag',
                      'kirp': [0, 0, 1, 1],
                      'soru': '“Tanıdık bir sesi hatırla” (Ar) sorusunda gözler resimdeki gibi gitti. Klasik harita Ar için kişinin solunu '
                              'bekler. Bu sonucu nasıl yorumlarsın?',
                      'secenekler': ['Kişi yalan söylüyor, çünkü Ar konumu dışında baktı',
                                     'Kişi soruyu yanlış anladı, bu sonucu tamamen sil',
                                     "Bu kesinlikle Ac'dir; kişi sesi baştan uyduruyor",
                                     'Kişisel bir örüntü olabilir; daha çok soruyla doğrula'],
                      'dogru': 3,
                      'aciklama': 'Gözler izleyenin soluna, yatay: kişinin kendi sağı. Aynalama kuralı: resimde kişinin sağı izleyenin '
                                  'solunda görünür. Bu, klasik haritanın Ar beklentisinden farklı. Kalibrasyonun amacı tam da bu tür '
                                  'kişisel farkları bulmaktır; tek gözlemden sonuç çıkarmadan daha fazla soruyla doğrula.'},
                     {'gorsel': 'g_kisi_sol_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': '“Alfabeyi M harfinden itibaren say” (Ad) dediğinde gözler resimdeki gibi gitti. Bu kayıt klasik haritaya '
                              'göre nasıl?',
                      'secenekler': ['Uyumlu: Ad kişinin sol altındadır',
                                     'Uyumsuz: Ad kişinin sağ altındadır',
                                     'Uyumsuz: Ad kişinin sol üstündedir',
                                     'Ad konumu haritada tanımlı değildir'],
                      'dogru': 0,
                      'aciklama': 'Gözler izleyenin sağına ve aşağı: kişinin kendi sol altı. Aynalama kuralı: resimde kişinin sağı '
                                  "izleyenin solunda görünür. Klasik harita Ad'yi (iç ses) kişinin sol altına koyar; kayıt uyumlu."},
                     {'gorsel': 'g_kisi_sag_alt',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Solak bir arkadaşına “Sıcak bir banyonun hissini düşün” (K) dediğinde gözleri resimdeki gibi gitti. En '
                              'doğru yorum hangisi?',
                      'secenekler': ["Kesin K'dir; solak olması hiçbir şeyi değiştirmez",
                                     'Haritayla örtüşüyor; ama solakta taraflar ters olabilir',
                                     'Solak olduğu için bu kesinlikle Ad konumudur',
                                     'Arkadaşın aslında hiçbir şey hissetmiyor, rol yapıyor'],
                      'dogru': 1,
                      'aciklama': 'Gözler izleyenin soluna ve aşağı: kişinin kendi sağ altı. Aynalama kuralı: resimde kişinin sağı '
                                  "izleyenin solunda görünür. Sağ elini kullananlar için çizilen haritada bu K'dir; ama solaklarda "
                                  'taraflar ters olabileceğinden diğer konumları da çalışmadan sonuca varma.'},
                     {'gorsel': 'g_yukari',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir kalibrasyon sorusunda gözler resimdeki gibi gitti. Defterine en doğru kayıt hangisi?',
                      'secenekler': ['Kişinin sağ üst köşesi',
                                     'Kişinin sol üst köşesi',
                                     'Tam yukarı; sağ/sol yok',
                                     'Aşağıya doğru, duygusal anı'],
                      'dogru': 2,
                      'aciklama': 'Gözler ne sağa ne sola, tam yukarı bakıyor. Gözlemi olduğu gibi kaydet: “tam yukarı”. Yorumu sonra, '
                                  'örüntü oluşunca yaparsın.'},
                     {'gorsel': 'g_merkez',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Kalibrasyona “Adın ne?” diye başladın ve kişi resimdeki gibi cevap verdi. Bu ne anlama gelir?',
                      'secenekler': ["Kişinin Eye Home'u tam ortada, merkezdedir",
                                     'Kişi kalibrasyona açıkça direniyor',
                                     'Kişi yalan söylemeye hazırlanıyor',
                                     'Kolay bilgi; daha düşündürücü sorular seç'],
                      'dogru': 3,
                      'aciklama': "Gözler tam karşıya bakıyor. Hughes'un transkriptinde de ad sorusunda gözler kıpırdamaz; kolay bilgi "
                                  'için zihinsel arama gerekmez. Kalibrasyon için düşünmeyi gerektiren sorular kullanılır.'},
                     {'gorsel': 'g_asagi',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Bir alıştırmada arkadaşın çocukken kaybettiği köpeğini anlatırken gözleri resimdeki gibi. Gözlem defterine '
                              'nasıl not edersin?',
                      'secenekler': ['Duygusal konu: aşağı bakış; sapma sayılmaz',
                                     'Temel çizgiden sapma: büyük olasılıkla yalan',
                                     'Ad konumu: iç sesle konuşuyor',
                                     'Kinestetik tip: bundan sonra yalnızca his dili kullan'],
                      'dogru': 0,
                      'aciklama': "Gözler tam aşağı bakıyor. Hughes'a göre güçlü duygusal anılar gözleri aşağı çeker; bu yüzden duygusal "
                                  'bir konudaki aşağı bakış ayrıca işaretlenir ve sapma sayılmaz.'},
                     {'gorsel': 'g_kisi_sag_ust',
                      'kirp': [0, 0, 1, 1],
                      'soru': 'Kalibrasyonda “Dün akşam ne yedin?” (hatırlama) sorusunda gözler resimdeki gibi gitti; birkaç hatırlama '
                              'sorusunda da aynı yön tekrarlandı. Bundan ne çıkar?',
                      'secenekler': ['Kişi tüm hatırlama sorularında yalan söylemiş',
                                     'Kişi hatırlama yerine her şeyi hayal ediyor',
                                     'Bu kişinin hatırlamada kendi sağ üstünü kullandığı',
                                     'Kişi kesinlikle solaktır'],
                      'dogru': 2,
                      'aciklama': 'Gözler izleyenin soluna ve yukarı: kişinin kendi sağ üstü. Aynalama kuralı: resimde kişinin sağı '
                                  'izleyenin solunda görünür. Klasik harita bunu Vc der; ama tekrarlanan hatırlama sorularında aynı yön, '
                                  'bu kişinin örüntüsünün haritadan farklı olduğunu gösterir. Yalan sonucu çıkarılamaz; Wiseman 2012 '
                                  'yukarı bakışla yalan arasında fark bulmadı.'}]}]
