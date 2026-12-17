import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from atelie_futuros.core import analyze, band_of, chart_svg, demo_projects, phase_of, score_of
from atelie_futuros.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestAtelie(unittest.TestCase):
    def test_demo_summary(self):
        s = analyze(demo_projects())
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["total_hours"], 218.0)
        self.assertEqual(s["average_score"], 64.6)
        self.assertEqual(s["ready_to_prototype"], 4)
        self.assertEqual(s["by_phase"], {"idea": 2, "prototype": 2, "test": 2})
        self.assertEqual(s["projects"][0]["name"], "Shade Sail for Bus Stops")
        self.assertEqual(s["projects"][-1]["name"], "Solar Kite Signal")

    def test_score_band_phase(self):
        p = {"name": "X", "effort_hours": 12, "impact": 9, "feasibility": 8}
        self.assertEqual(score_of(p), 83.0)
        self.assertEqual(band_of(83.0), "high")
        self.assertEqual(band_of(56.0), "medium")
        self.assertEqual(band_of(39.0), "low")
        self.assertEqual(phase_of(p), "test")
        self.assertEqual(phase_of({"effort_hours": 36, "feasibility": 6}), "prototype")
        self.assertEqual(phase_of({"effort_hours": 80, "feasibility": 4}), "idea")
        # effort penalty caps at 20, score clamps to 0..100
        self.assertEqual(score_of({"effort_hours": 1000, "impact": 10, "feasibility": 10}), 80.0)
        self.assertEqual(score_of({"effort_hours": 100, "impact": 0, "feasibility": 0}), 0.0)

    def test_sorted_and_materials(self):
        s = analyze(demo_projects())
        scores = [p["score"] for p in s["projects"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        mats = {m["material"]: m["count"] for m in s["materials"]}
        self.assertEqual(mats["bamboo"], 2)
        self.assertEqual(mats["rope"], 2)
        self.assertEqual(s["materials"][0]["count"], 2)

    def test_bench_plan_codes(self):
        s = analyze(demo_projects())
        by_name = {p["name"]: p for p in s["projects"]}
        self.assertIn("test", by_name["Shade Sail for Bus Stops"]["plan"])
        self.assertIn("build", by_name["Rainwater Reading Bench"]["plan"])
        self.assertNotIn("build", by_name["Micro Forest Kit"]["plan"])

    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        with self.assertRaises(ValueError): analyze([{"effort_hours": 1, "impact": 5, "feasibility": 5}])
        base = dict(demo_projects()[0])
        with self.assertRaises(ValueError): analyze([dict(base, impact=11)])
        with self.assertRaises(ValueError): analyze([dict(base, feasibility=-1)])
        with self.assertRaises(ValueError): analyze([dict(base, effort_hours=0)])
        with self.assertRaises(ValueError): analyze([dict(base, effort_hours=-3)])
        with self.assertRaises(ValueError): analyze([dict(base, materials="rope")])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_projects()), chart_svg(demo_projects()))
        self.assertIn("Shade Sail for Bus Stops", chart_svg(demo_projects()))
        self.assertIn("83.0", chart_svg(demo_projects()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1394-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        # same key set in the three dictionaries: each key appears exactly 3 times
        dicts = re.findall(r"(?:en|pt|es):\{(.*?)\}(?:,|\};)", PAGE, re.S)
        self.assertEqual(len(dicts), 3)
        key_sets = [set(re.findall(r"(?<![A-Za-z_])([a-z_]+):\"", d)) for d in dicts]
        self.assertEqual(key_sets[0], key_sets[1])
        self.assertEqual(key_sets[0], key_sets[2])
        self.assertGreaterEqual(len(key_sets[0]), 25)
        for key in ["title", "subtitle", "bench", "col_idea", "col_prototype",
                    "col_test", "plan", "materials", "analyze", "limits"]:
            self.assertEqual(len(re.findall(r"(?<![A-Za-z_])" + key + r":\"", PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "assets/logo.svg", "13940"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/projetos.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["projects"])["count"], 6)


if __name__ == "__main__":
    unittest.main()
