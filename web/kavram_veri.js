/* Strategum — kavram dersleri (öğrenme döngüsü verisi).
   Her kavram mevcut ders/kart/soru kimliklerine bağlanır; yeni üretilen öğeler "tur: ozgun" ile işaretlenir.
   Kimlikler kalıcıdır: ilerleme kayıtları (P.kavramlar) bu kimliklere yazılır, başlığa ya da dile değil. */
window.KAVRAMLAR = [
  {
    id: "gozlem-cikarim",
    baslik: "Gözlem ve çıkarım",
    konu: "gozlem",
    kitap: "beden",            // renk ve kart başlığı için ana kitap
    dil: "tr",
    sure_dk: 15,
    hedef: "Bir sahneyi anlatırken doğrudan görüleni, ondan yapılan yorumu ve bilinmeyeni ayrı ayrı söyleyebilmek.",
    kisa: "Gözlem, bir kamera kaydında görünecek şeydir: kollar göğüste, bakış pencereye, söylenen cümle. Çıkarım ise bu görüntüye senin eklediğin anlamdır: “sıkıldı”, “karşı çıkıyor”, “yalan söylüyor”. İkisini karıştırınca bir tahmini olgu gibi kullanırsın.",
    derin: [
      { baslik: "Neden karıştırıyoruz?", metin: "Bir davranışı görür görmez ona anlam ekleriz; bu hızlıdır ve çoğu zaman işe yarar. Sorun, eklediğimiz anlamın gördüğümüz şeyle aynı kesinlikte hissedilmesidir. “Kollarını kavuşturdu” bir kayıttır; “fikre karşı çıktı” bir hipotezdir. Hipotezi olgu gibi kullanınca yanlış soruyu sorar, yanlış tepki verir ve karşındakini haksız yere etiketlersin." },
      { baslik: "Pease'in üç kuralı", metin: "Pease, tek bir jesti tek bir kelimeye benzetir: anlam ancak cümlede, yani en az üç jestlik bir kümede ortaya çıkar. Sözün bedenle uyumlu olup olmadığına ve hareketin hangi bağlamda yapıldığına bakılır. Kitabın örneğinde soğuk bir günde otobüs durağında kollarını kavuşturmuş biri büyük ihtimalle savunmada değil, üşüyordur.", kaynak: [["bd02", 3], ["bd02", 4], ["bd02", 5]] },
      { baslik: "Olağan hâl (temel çizgi)", metin: "Bir değişimi okuyabilmek için kişinin olağan hâlini bilmek gerekir. Bazı insanlar zaten kollarını kavuşturarak oturur ya da az göz teması kurar (bu cümle Strategum açıklamasıdır). Karanlık Psikoloji, isim ve adres gibi basit sorular sırasında kişinin yüzüne, sesine ve göz temasına bakıp bunu temel çizgi olarak kullanmayı önerir. Hughes'un sessiz izleme alıştırması da aynı ayrımı çalıştırır: önce ne olduğunu gör, sonra bağlamı bul.", kaynak: [["kp42", 3], ["ng05", 2]] },
      { baslik: "Sınır: çıkarım yanlış değildir, test edilmemiştir", metin: "Çıkarım yapmamak mümkün değil ve gerekli de değil. Amaç, çıkarımı bir olasılık olarak tutmak ve doğrulamaktır: daha fazla gözlem, bağlam ve en önemlisi soru sormak. Fiziksel kısıtlar da yanıltabilir: Pease'in örneğinde elinde artrit olan biri ağrıdan kaçınmak için eli hafif sıkar; gevşek tokalaşma burada zayıf karakter göstermez.", kaynak: [["bd02", 6]] },
    ],
    kural: {
      ifade: "Önce gördüğünü söyle, sonra en az iki yorum üret, sonra neyi bilmediğini yaz.",
      kosul: "Birinin niyeti, duygusu ya da tutumu hakkında tek bir anlık gözleme dayanarak karar vermek üzereyken; özellikle kişiyi ve olağan hâlini tanımıyorsan.",
      istisna: "Birden çok işaret, bağlam ve olağan hâlden sapma birlikte görülüyorsa yorum güçlenir. Yine de kesinlik değil, olasılık olarak kalır.",
    },
    ornek: { tur: "ozgun", metin: "Satış görüşmesinde müşteri fiyatı duyduğu anda kollarını kavuşturdu, geriye yaslandı ve “Hmm, bakarız” dedi. Gözlem: aynı anda üç işaret ve kaçamak bir söz. Olası yorum: fiyat konusunda tereddüt. Bilinmeyen: bütçesi ve karar yetkisi. Uygun hamle: “Fiyat tarafında aklınıza takılan bir şey var mı?” diye sormak." },
    karsi_ornek: { tur: "ozgun", metin: "Kış günü dışarıdaki bir masada oturan arkadaşın kollarını göğsünde kavuşturmuş, omuzlarını kaldırmış; konuşma da keyifli akıyor. Aynı “kapalı kollar = itiraz” yorumu burada işlemeyebilir: tek bir işaret var, hava soğuk ve söz ile beden çelişmiyor. Pease'in otobüs durağı örneğindeki gibi bağlam, aynı hareketi başka bir cümleye çevirir.", kaynak: [["bd02", 5]] },
    bagli: {
      kartlar: ["bd02:k0", "bd02:k2", "kp42:k6", "ng05:k6", "ng05:k23"],
      sorular: ["bd02:s8"],
    },
    hatirla: {
      id: "h1",
      soru: "Kitaba bakmadan kendi cümlenle anlat: Bir sahnede gözlemi çıkarımdan nasıl ayırırsın? Kısa bir örnek de ver.",
      beklenen: [
        "Gözlem: kamerada görünecek, başkasının da doğrulayabileceği davranış ya da söz",
        "Çıkarım: davranışa eklenen anlam, niyet ya da duygu tahmini",
        "Yorum tek işaretten değil; kümeden, bağlamdan ve uyumdan yapılır",
        "Bilinmeyeni ayrıca söylemek: olağan hâl, sebep, kişinin düşüncesi",
      ],
      ipuclari: ["Bir kamera ne kaydedebilir, neyi kaydedemez?", "Pease'in üç kuralını hatırla: küme, uyum, …"],
    },
    sahne: {
      id: "ece",
      tur: "ozgun",
      metin: "Toplantıda Ece kollarını göğsünde birleştirdi ve pencereye baktı.",
      adimlar: [
        {
          id: "e1", tip: "coklu", soru: "Doğrudan ne gördük? Yalnızca sahnede görülenleri seç.",
          secenekler: [
            { t: "Ece kollarını göğsünde birleştirdi.", d: true, n: "Gözlem: kayıtta görünür." },
            { t: "Ece fikre karşı çıktı.", d: false, n: "Çıkarım: niyet tahmini; sahnede kimse itiraz etmedi." },
            { t: "Ece pencereye baktı.", d: true, n: "Gözlem: bakış yönü görülebilir." },
            { t: "Ece sıkıldı.", d: false, n: "Çıkarım: bir duygu tahmini." },
            { t: "Ece toplantıyı dinlemiyordu.", d: false, n: "Çıkarım: pencereye bakmak dinlememek demek değildir." },
          ],
          ipuclari: ["Her seçenek için sor: bunu bir kamera kaydedebilir mi?", "Duygu ve niyet bildiren fiiller (sıkılmak, karşı çıkmak) genellikle çıkarımdır."],
        },
        {
          id: "e2", tip: "coklu", en_az: 2, soru: "Hangi yorumlar mümkün? Savunulabilir olanlardan en az ikisini seç.",
          secenekler: [
            { t: "Söylenen fikre katılmıyor olabilir.", d: true, n: "Mümkün, ama tek başına kanıtlanmış değil." },
            { t: "Üşüyor olabilir.", d: true, n: "Mümkün: bağlam (oda sıcaklığı) bilinmiyor." },
            { t: "Söyleneni tartıyor, düşünüyor olabilir.", d: true, n: "Mümkün: bakışını uzağa çevirmek düşünürken de görülür." },
            { t: "Dışarıdaki bir sese ya da harekete bakmış olabilir.", d: true, n: "Mümkün: bakışın sebebi sahnede yok." },
            { t: "Kesinlikle yalan söylüyor.", d: false, n: "Savunulamaz: kesinlik iddiası ve sahnede konuşma bile yok." },
          ],
          ipuclari: ["Aynı duruşu üç farklı ortamda düşün: soğuk bir oda, sıkıcı bir sunum, zor bir soru.", "Kesinlik bildiren kelimeler (kesinlikle, her zaman) savunulabilir bir yorumu bozar."],
        },
        {
          id: "e3", tip: "coklu", soru: "Neyi bilmiyoruz? Sahneden öğrenemeyeceğimiz bilgileri seç.",
          secenekler: [
            { t: "Ece'nin o anda ne düşündüğü", d: true, n: "Bilinmiyor: düşünce görülmez." },
            { t: "Bu duruşun Ece için olağan olup olmadığı", d: true, n: "Bilinmiyor: olağan hâli (temel çizgi) yok." },
            { t: "Hareketin konuşmanın hangi anında başladığı", d: true, n: "Bilinmiyor: zamanlama bağlamın parçasıdır." },
            { t: "Odanın sıcaklığı", d: true, n: "Bilinmiyor: Pease'in bağlam kuralı tam olarak bunu sorar." },
            { t: "Ece'nin kollarının göğsünde olduğu", d: false, n: "Biliyoruz: bu doğrudan gözlem." },
          ],
          ipuclari: ["Bilinmeyen; sebep, olağan hâl, zamanlama ve ortamla ilgilidir.", "Sahnede açıkça söylenen bir şeyi “bilinmiyor” sayma."],
        },
        {
          id: "e4", tip: "tek", soru: "Bu sahne için en savunulabilir özet hangisi?",
          secenekler: [
            { t: "Ece fikre karşı çıktı.", n: "Karşı çıkma olası yorumlardan biri, ama cümle bunu doğrulamıyor. Bir kol duruşu ve bir bakış niyeti kanıtlamaz." },
            { t: "Ece kollarını kavuşturup pencereye baktı; bu itiraz, üşüme ya da düşünme olabilir, hangisi olduğunu henüz bilmiyoruz.", n: "Gözlemi, birden fazla yorumu ve bilinmeyeni birlikte söylüyor." },
            { t: "Ece toplantıdan sıkıldı ve dikkati dağıldı.", n: "İki ayrı çıkarımı olgu gibi birbirine bağlıyor." },
            { t: "Ece'nin beden dili hiçbir şey ifade etmez.", n: "Aşırı düzeltme: gözlem bilgi taşır, yalnızca tek başına kesinlik vermez." },
          ],
          dogru: 1,
          gerekce: "Savunulabilir özet üç parçalıdır: görülen davranış, en az iki olası yorum ve açıkça söylenen bilinmeyen.",
          ipuclari: ["Hangi seçenek kuralın üç parçasını da içeriyor?", "Tek bir yorumu kesin gibi söyleyen seçenekleri ele."],
        },
      ],
    },
    siniflandir: {
      etiketler: [["gozlem", "Gözlem"], ["cikarim", "Çıkarım"], ["bilinmiyor", "Bilinmiyor"]],
      aciklama: "Gözlem: sahnede görülen ya da duyulan. Çıkarım: sahneye eklenen yorum. Bilinmiyor: sahneden öğrenilemeyecek bilgi.",
      setler: [
        {
          id: "s-muzakere", tur: "ozgun", baglam: "Müzakere",
          sahne: "Fiyat teklifini duyunca karşı taraftaki Kerem kaşlarını kaldırdı, not almayı bıraktı ve “Bu rakamı ekibimle konuşmam lazım” dedi.",
          maddeler: [
            { id: "m1", t: "Kerem kaşlarını kaldırdı.", c: "gozlem", n: "Görülen bir yüz hareketi." },
            { id: "m2", t: "Kerem teklifi yüksek buldu.", c: "cikarim", n: "Kaş kaldırmak şaşkınlık, dikkat ya da itiraz olabilir; bu bir yorum." },
            { id: "m3", t: "Kerem ekibine danışacağını söyledi.", c: "gozlem", n: "Söylenen söz de gözlemdir: duyuldu." },
            { id: "m4", t: "Kerem'in karar yetkisinin olup olmadığı", c: "bilinmiyor", n: "Sahneden öğrenilemez; sorulması gerekir." },
            { id: "m5", t: "Kerem zaman kazanmaya çalışıyor.", c: "cikarim", n: "“Ekibimle konuşmam lazım” gerçek bir süreç de olabilir." },
          ],
        },
        {
          id: "s-bulusma", tur: "ozgun", baglam: "Arkadaş buluşması",
          sahne: "Kafede buluştuğun Selin konuşurken iki kez telefonuna baktı, sonra telefonu ters çevirip masaya koydu.",
          maddeler: [
            { id: "b1", t: "Selin iki kez telefonuna baktı.", c: "gozlem", n: "Görülen davranış ve sayısı." },
            { id: "b2", t: "Selin bu buluşmadan sıkıldı.", c: "cikarim", n: "Telefona bakmanın başka sebepleri olabilir." },
            { id: "b3", t: "Selin'in telefonda ne gördüğü", c: "bilinmiyor", n: "Ekran sahnede görünmüyor." },
            { id: "b4", t: "Selin telefonu ters çevirip masaya koydu.", c: "gozlem", n: "Görülen davranış." },
            { id: "b5", t: "Telefonu ters çevirmesi dikkatini sana vermek istediğini gösterir.", c: "cikarim", n: "Olası ve olumlu bir yorum, ama yine yorum." },
          ],
        },
      ],
      ipuclari: ["Önce sor: bunu sahnede görebilir ya da duyabilir miydim?", "Görülemiyor ama sahne cevap da vermiyorsa “bilinmiyor”; bir anlam ekliyorsan “çıkarım”."],
    },
    uygula: [
      {
        id: "u1", tur: "ozgun", baglam: "İş",
        durum: "Yeni ekip arkadaşın Deniz, haftalık toplantıda senin önerini sunarken telefonuna bir şeyler yazıyor. Toplantıdan sonra ona bir şey söylemek istiyorsun.",
        soru: "Gözlem ile çıkarımı ayıran en uygun cümle hangisi?",
        secenekler: [
          { t: "“Sunum sırasında telefona yazdığını gördüm; öneriye dair aklında bir şey varsa duymak isterim.”", n: "Önce gözlemi söylüyor, sonra yorum yerine soru soruyor." },
          { t: "“Önerimi önemsemediğini fark ettim.”", n: "Bir çıkarımı “fark ettim” diyerek olgu gibi sunuyor." },
          { t: "“Telefonla oynaman çok saygısızcaydı.”", n: "Gözlemi atlayıp doğrudan yargıya gidiyor; Deniz not alıyor olabilir." },
          { t: "Hiçbir şey söylememek; beden dili zaten her şeyi anlattı.", n: "Doğrulanmamış bir çıkarımla karar veriyor." },
        ],
        dogru: 0,
        gerekce: "Gözlemi isimlendirip yorumu bir soruya çevirmek, karşı tarafa kendi açıklamasını yapma alanı bırakır.",
        ipuclari: ["Hangi cümle yalnızca kameranın kaydedebileceği şeyi söylüyor?", "Yorumu iddia etmek ile sormak arasındaki farka bak."],
      },
      {
        id: "u2", tur: "ozgun", baglam: "Kitap kulübü",
        durum: "Kitap kulübünde Ali, senin yorumundan hemen sonra kaşlarını çattı ve defterine bir şeyler yazmaya başladı.",
        soru: "En iyi sonraki adım hangisi?",
        secenekler: [
          { t: "Ali'nin itiraz ettiğini varsayıp görüşünü savunmaya geçmek.", n: "Çıkarıma göre hareket ediyor; Ali katılıyor da olabilir." },
          { t: "“Not aldığını gördüm, farklı bir okuman var mı?” diye sormak.", n: "Gözleme dayanıp yorumu karşı tarafa bırakıyor." },
          { t: "Kaş çatmanın öfke olduğunu bildiğin için konuyu kapatmak.", n: "Tek bir işareti kesin anlam gibi okuyor; yoğunlaşırken de kaş çatılır." },
          { t: "Ali söz almasın diye hızla konuyu değiştirmek.", n: "Doğrulanmamış bir yorumdan kaçınma davranışı üretiyor." },
        ],
        dogru: 1,
        gerekce: "Kaş çatmak yoğunlaşma, şaşkınlık ya da itiraz olabilir; sormak hangisi olduğunu öğrenmenin en kısa yoludur.",
        ipuclari: ["Kaş çatmanın en az üç farklı sebebini düşün.", "Hangi seçenek bilinmeyeni öğrenmeye çalışıyor?"],
      },
    ],
    // sonradan, farklı bağlamda sınama (gecikmeli tekrar): ilk çalışmadan en az bir gün sonra
    gecikmeli: [
      {
        id: "g1", tip: "tek", tur: "ozgun", baglam: "Spor salonu",
        durum: "Spor salonunda ağırlık kaldırırken antrenörün başını iki yana salladı.",
        soru: "Gözlemi yorumdan en iyi ayıran iç ses hangisi?",
        secenekler: [
          { t: "“Başını salladı; tekniğimde bir sorun görmüş olabilir ya da başka bir şeye tepki veriyor olabilir. Sorayım.”", n: "Gözlem + iki yorum + doğrulama." },
          { t: "“Yine beceremedim, beni beğenmiyor.”", n: "Kendine yönelik bir çıkarımı olgu gibi kabul ediyor." },
          { t: "“Baş sallamak her zaman olumsuzluk demektir.”", n: "Tek işarete sabit anlam yüklüyor; bağlamı yok sayıyor." },
          { t: "“Beni küçümsüyor, salon değiştirmeliyim.”", n: "Doğrulanmamış bir yorumla büyük bir karar veriyor." },
        ],
        dogru: 0,
      },
      {
        id: "g2", tip: "siniflandir", tur: "ozgun", baglam: "Komşu",
        sahne: "Asansörde komşun Mert selamına kısa bir “merhaba” ile karşılık verdi ve kulaklığını taktı.",
        maddeler: [
          { id: "k1", t: "Mert kısa bir “merhaba” dedi.", c: "gozlem", n: "Duyulan söz." },
          { id: "k2", t: "Mert sana kırgın.", c: "cikarim", n: "Kısa selamın pek çok sebebi olabilir." },
          { id: "k3", t: "Mert'in o gün nasıl bir gün geçirdiği", c: "bilinmiyor", n: "Sahneden öğrenilemez." },
          { id: "k4", t: "Mert kulaklığını taktı.", c: "gozlem", n: "Görülen davranış." },
          { id: "k5", t: "Mert konuşmak istemiyor.", c: "cikarim", n: "Olası ama doğrulanmamış bir yorum." },
        ],
      },
      {
        id: "g3", tip: "tek", tur: "ozgun", baglam: "İş mülakatı",
        durum: "Bir iş mülakatında aday sorulara cevap verirken sık sık gözlerini kaçırıyor.",
        soru: "En savunulabilir sonuç hangisi?",
        secenekler: [
          { t: "Aday yalan söylüyor.", n: "Göz kaçırmak tek başına yalanı göstermez; kaynaklar bunu özellikle uyarır." },
          { t: "Aday kendine güvenmiyor, elenmeli.", n: "Bir yorumdan doğrudan karar üretiyor." },
          { t: "Göz temasının az olduğu açık; bunun utangaçlık, kültür, yorgunluk ya da kaçamaklık olup olmadığını anlamak için olağan hâline ve sözlerine bakmak gerekir.", n: "Gözlemi, alternatifleri ve doğrulama yolunu söylüyor." },
          { t: "Göz teması hiçbir şey ifade etmez.", n: "Aşırı düzeltme: gözlem bilgi taşır, kesinlik taşımaz." },
        ],
        dogru: 2,
      },
    ],
    kartlar: [
      { id: "k0", on: "Birinin niyeti hakkında tek bir anlık gözleme dayanarak karar vermek üzeresin. Önce ne yaparsın?", arka: "Önce gördüğünü söyle, en az iki yorum üret, neyi bilmediğini yaz.", ornek: "Kollar göğüste + pencereye bakış → itiraz, üşüme ya da düşünme olabilir; olağan hâli bilinmiyor.", istisna: "Birden çok işaret, bağlam ve olağan hâlden sapma birlikteyse yorum güçlenir; yine de olasılıktır." },
      { id: "k1", on: "Bir ifadenin gözlem mi çıkarım mı olduğunu hangi tek soruyla ayırırsın?", arka: "“Bunu bir kamera kaydedebilir mi?” Kaydedebiliyorsa gözlem, kaydedemiyorsa çıkarım.", ornek: "“Telefonuna iki kez baktı” gözlem; “sıkıldı” çıkarım.", istisna: "Söylenen söz de gözlemdir; ama sözün altındaki niyet yine çıkarımdır." },
    ],
  },
];
