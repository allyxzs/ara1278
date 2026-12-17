import json
import os
import sys
import unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from assistente_treinamento.core import analyze, DEMO
from assistente_treinamento.grafico import svg
from assistente_treinamento.server import handle
from assistente_treinamento.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_demo_summary(self):
        r = analyze(DEMO)
        self.assertEqual(r["summary"], {"m1": 6, "m2": 2, "m3": 2, "m4": 1})
        self.assertEqual(r["items"][0]["status"], "alert")
    def test_rejects_invalid(self):
        with self.assertRaises(ValueError):
            analyze([])
        bad = [dict(DEMO[0], progress=140)]
        with self.assertRaises(ValueError):
            analyze(bad)
    def test_chart_deterministic(self):
        items = analyze(DEMO)["items"]
        self.assertEqual(svg(items), svg(items))
        self.assertIn("ARA 1278", svg(items))

class ApiTest(unittest.TestCase):
    def test_health_demo_post(self):
        code, _, body = handle("GET", "/api/health")
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1278", "porta": 12780})
        code, _, body = handle("GET", "/api/demo")
        self.assertEqual(json.loads(body)["summary"]["m1"], 6)
        code, _, _ = handle("POST", "/api/automate", json.dumps({"learners": DEMO}).encode())
        self.assertEqual(code, 200)
        code, _, _ = handle("POST", "/api/automate", b"{}")
        self.assertEqual(code, 400)

class I18nTest(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        seg = PAGE.split('id="i18n-data"', 1)[1]
        data = json.loads(seg.split(">", 1)[1].split("</script>", 1)[0])
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        self.assertEqual(sorted(data["pt"]), sorted(data["en"]))
        self.assertEqual(sorted(data["es"]), sorted(data["en"]))
        for lang, d in data.items():
            for k, v in d.items():
                self.assertTrue(v.strip(), f"{lang}.{k} empty")
    def test_selector_default_localstorage(self):
        for lg in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lg}"', PAGE)
        self.assertIn('localStorage.getItem("ara1278-lang") || "en"', PAGE)
        self.assertIn('localStorage.setItem("ara1278-lang"', PAGE)
        self.assertIn('<html lang="en">', PAGE)
        self.assertNotIn("https://", PAGE)
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                if other != f:
                    self.assertIn(other, text[:1200], f"{f} links {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:12780", text)

if __name__ == "__main__":
    unittest.main()
