"""Yerel sunucu güvenliği ve kayıt bütünlüğü (P0). Gerçek veri/ klasörüne dokunmaz: geçici klasör kullanır.
Çalıştır: python3 -m unittest discover -s tests -v
"""
import http.client, json, os, sys, tempfile, threading, time, unittest
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
import main  # noqa: E402
from http.server import ThreadingHTTPServer  # noqa: E402


class SunucuTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gecici = tempfile.mkdtemp(prefix="strategum_test_")
        main.VERI = cls.gecici
        main.ILERLEME = os.path.join(cls.gecici, "ilerleme.json")
        cls.srv = ThreadingHTTPServer(("127.0.0.1", 0), main.Isleyici)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        for f in os.listdir(self.gecici):
            os.remove(os.path.join(self.gecici, f))

    def istek(self, yontem, yol, govde=None, basliklar=None, host=None):
        c = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        h = {"Host": host or f"127.0.0.1:{self.port}"}
        h.update(basliklar or {})
        c.request(yontem, yol, body=govde, headers=h)
        r = c.getresponse(); b = r.read(); c.close()
        return r.status, dict(r.getheaders()), b

    def yaz(self, veri, rev=None, ekstra=None):
        h = {"Content-Type": "application/json", "X-Strategum": "1"}
        if rev: h["X-Strategum-Rev"] = rev
        h.update(ekstra or {})
        return self.istek("POST", "/api/ilerleme", json.dumps(veri).encode(), h)

    def test_baska_siteden_yazma_reddedilir(self):
        # Eski davranış: text/plain + başka Origin kabul ediliyordu (ilerleme {"xp":0} ile eziliyordu)
        st, _, _ = self.istek("POST", "/api/ilerleme", b'{"surum":3,"xp":0}', {"Content-Type": "text/plain", "Origin": "https://kotu.example"})
        self.assertEqual(st, 403)
        st, _, _ = self.istek("POST", "/api/ilerleme", b'{"surum":3,"xp":0}', {"Content-Type": "application/json", "X-Strategum": "1", "Origin": "https://kotu.example"})
        self.assertEqual(st, 403)
        self.assertFalse(os.path.exists(main.ILERLEME))

    def test_eski_pencere_ayni_kokenden_yazabilir(self):
        # 6.4 penceresi güncelleme sırasında başlıksız ama kendi Origin'iyle yazar: kabul (veri kaybı olmasın)
        st, _, _ = self.istek("POST", "/api/ilerleme", b'{"surum":3,"xp":5}', {"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{self.port}"})
        self.assertEqual(st, 200)
        # Origin'siz ve başlıksız: red
        st, _, _ = self.istek("POST", "/api/ilerleme", b'{"surum":3,"xp":6}', {"Content-Type": "application/json"})
        self.assertEqual(st, 403)

    def test_baska_siteden_kapatma_reddedilir(self):
        st, _, _ = self.istek("POST", "/api/kapat", b"{}", {"Content-Type": "text/plain"})
        self.assertEqual(st, 403)

    def test_dns_rebinding_host_reddedilir(self):
        st, _, _ = self.istek("GET", "/api/ilerleme", host=f"kotu.example:{self.port}")
        self.assertEqual(st, 403)

    def test_veri_klasoru_servis_edilmez(self):
        with open(main.ILERLEME, "w") as f: f.write('{"surum":3}')
        st, _, _ = self.istek("GET", "/veri/ilerleme.json")
        self.assertEqual(st, 404)

    def test_on_denetim_izni_yok(self):
        st, h, _ = self.istek("OPTIONS", "/api/ilerleme", basliklar={"Origin": "https://kotu.example", "Access-Control-Request-Method": "POST"})
        self.assertEqual(st, 403); self.assertNotIn("Access-Control-Allow-Origin", h)

    def test_gecersiz_ilerleme_reddedilir(self):
        for g in ([1, 2], {"xp": 0}, "metin"):
            st, _, _ = self.yaz(g)
            self.assertEqual(st, 400, g)

    def test_rev_ve_cakisma(self):
        st, h, _ = self.istek("GET", "/api/ilerleme"); self.assertEqual(h.get("X-Strategum-Rev"), "0")
        st, _, b = self.yaz({"surum": 3, "xp": 10}, rev="0"); self.assertEqual(st, 200)
        rev_a = json.loads(b)["rev"]
        # pencere B aynı anda eski rev ile yazmaya çalışır → 409, dosya değişmez
        st, _, b = self.yaz({"surum": 3, "xp": 99}, rev="0"); self.assertEqual(st, 409)
        self.assertEqual(json.loads(b)["rev"], rev_a)
        self.assertEqual(json.load(open(main.ILERLEME))["xp"], 10)
        # açık onayla zorla yazma
        st, _, _ = self.yaz({"surum": 3, "xp": 99}, rev="0", ekstra={"X-Strategum-Zorla": "1"}); self.assertEqual(st, 200)
        self.assertEqual(json.load(open(main.ILERLEME))["xp"], 99)
        # GET yeni rev'i bildirir
        st, h, _ = self.istek("GET", "/api/ilerleme"); self.assertNotIn(h.get("X-Strategum-Rev"), ("0", rev_a))

    def test_gunluk_yedek_onceki_hali_saklar(self):
        with open(main.ILERLEME, "w") as f: f.write('{"surum":3,"xp":500}')
        st, h, _ = self.istek("GET", "/api/ilerleme")
        st, _, _ = self.yaz({"surum": 3, "xp": 0}, rev=h["X-Strategum-Rev"]); self.assertEqual(st, 200)
        yedek = os.path.join(self.gecici, "yedek_" + time.strftime("%Y%m%d") + ".json")
        self.assertEqual(json.load(open(yedek))["xp"], 500)   # günün ilk yazımı yedeği ezmedi

    def test_yerel_sayfa_yazabilir(self):
        st, _, _ = self.yaz({"surum": 3, "xp": 1}, ekstra={"Origin": f"http://127.0.0.1:{self.port}"})
        self.assertEqual(st, 200)
        st, _, _ = self.istek("GET", "/api/ilerleme", host=f"localhost:{self.port}")
        self.assertEqual(st, 200)


if __name__ == "__main__":
    unittest.main()
