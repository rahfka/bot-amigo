import json
import math
import random
import tempfile
import unittest
from datetime import date
from pathlib import Path

from amigo import collector, payouts, simulator, stats

FIXTURE = Path(__file__).parent / "fixtures" / "page_fdj.html"


def tirage(n, bleus, jaunes, d="2026-12-16"):
    return {"date": d, "numero": n, "bleus": bleus, "jaunes": jaunes}


class TestCollecteur(unittest.TestCase):
    def test_slug_date(self):
        self.assertEqual(collector.slug_date(date(2026, 12, 14)), "lundi-14-decembre-2026")
        self.assertEqual(collector.slug_date(date(2026, 12, 1)), "mardi-01-decembre-2026")
        self.assertEqual(collector.slug_date(date(2026, 2, 12)), "jeudi-12-fevrier-2026")

    def test_parse_page_fixture(self):
        tirages = collector.parse_page(FIXTURE.read_text(encoding="utf-8"), date(2026, 12, 16))
        self.assertEqual([t["numero"] for t in tirages], [1, 2, 3])  # n°000 illisible ignoré
        t1 = tirages[0]
        self.assertEqual(t1["bleus"], [1, 15, 18, 19, 20, 25, 26])
        self.assertEqual(t1["jaunes"], [7, 16, 17, 24, 28])
        self.assertEqual(tirages[2]["bleus"], [2, 4, 8, 10, 14, 23, 27])
        for t in tirages:
            self.assertEqual(len(set(t["bleus"] + t["jaunes"])), 12)

    def test_dedup_journal(self):
        with tempfile.TemporaryDirectory() as tmp:
            journal = Path(tmp) / "draws.jsonl"
            lot = [tirage(1, [1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12])]
            self.assertEqual(collector.ajouter_au_journal(journal, lot), 1)
            self.assertEqual(collector.ajouter_au_journal(journal, lot), 0)
            self.assertEqual(len(collector.charger_journal(journal)), 1)

    def test_backfill_plafonne(self):
        dates = collector.dates_backfill(100, fin=date(2026, 12, 16))
        self.assertEqual(len(dates), 30)
        self.assertEqual(dates[-1], date(2026, 12, 16))


class TestVoisines(unittest.TestCase):
    def test_distribution_exacte(self):
        dist = stats.distribution_exacte_voisines()
        self.assertAlmostEqual(sum(dist.values()), 1.0, places=12)
        moyenne = sum(k * v for k, v in dist.items())
        self.assertAlmostEqual(moyenne, 27 * 12 * 11 / (28 * 27), places=12)  # 4,714…
        self.assertAlmostEqual(dist[0], 6188 / math.comb(28, 12), places=12)
        self.assertAlmostEqual(dist[4], 0.2637, delta=0.001)
        self.assertAlmostEqual(dist[5], 0.2953, delta=0.001)
        self.assertAlmostEqual(dist[6], 0.1879, delta=0.001)

    def test_paires_voisines(self):
        self.assertEqual(stats.paires_voisines([1, 2, 3, 10, 20, 21]), 3)
        self.assertEqual(stats.paires_voisines([2, 4, 6, 8]), 0)


class TestGains(unittest.TestCase):
    def test_tableau(self):
        bleus = [1, 2, 3, 4, 5, 6, 7]
        jaunes = [8, 9, 10, 11, 12]
        self.assertEqual(payouts.gain([1, 2, 3, 4, 5, 6, 7], bleus, jaunes), 25000)
        self.assertEqual(payouts.gain([1, 2, 3, 4, 8, 9, 10], bleus, jaunes), 100)  # 4B+3J
        self.assertEqual(payouts.gain([1, 2, 3, 4, 8, 9, 20], bleus, jaunes), 20)   # 4B+2J
        self.assertEqual(payouts.gain([1, 2, 3, 4, 20, 21, 22], bleus, jaunes), 5)  # 4B+0J
        self.assertEqual(payouts.gain([1, 2, 8, 9, 20, 21, 22], bleus, jaunes), 2)  # 2B+2J
        self.assertEqual(payouts.gain([1, 2, 3, 20, 21, 22, 23], bleus, jaunes), 0)  # 3 bons
        self.assertEqual(payouts.gain([1, 2, 3, 4, 5, 6, 7], bleus, jaunes, mise=8), 100000)

    def test_esperance_tableau_de_base(self):
        # Espérance du tableau de base : 67,03 % des mises reversées.
        # La FDJ annonce 67,55 % en incluant les animations « Rang 1 x 2 »
        # (1er rang doublé certains tirages), non modélisées ici.
        total = 0.0
        for b in range(8):
            for y in range(6):
                if b + y < 4 or b + y > 7:
                    continue
                p = (math.comb(7, b) * math.comb(5, y) * math.comb(16, 7 - b - y)
                     / math.comb(28, 7))
                total += p * payouts.GAINS_2_EUR.get((b, y), 0)
        self.assertAlmostEqual(total / 2, 0.6703, delta=0.001)


class TestStats(unittest.TestCase):
    def _tirages_uniformes(self, n=3000, graine=7):
        rng = random.Random(graine)
        tirages = []
        for i in range(n):
            numeros = rng.sample(range(1, 29), 12)
            tirages.append(tirage(i + 1, sorted(numeros[:7]), sorted(numeros[7:])))
        return tirages

    def test_chi2_uniforme_ok(self):
        s = stats.analyser(self._tirages_uniformes())
        self.assertGreater(s["chi2_uniformite"]["p"], 0.01)
        self.assertGreater(s["voisines"]["p"], 0.01)
        self.assertGreater(s["tirage_precedent"]["p"], 0.01)
        self.assertAlmostEqual(s["voisines"]["moyenne_theorique"], 4.714, delta=0.01)

    def test_chi2_biaise_detecte(self):
        tirages = self._tirages_uniformes()
        for t in tirages:  # forcer le 1 dans tous les tirages
            if 1 not in t["bleus"] + t["jaunes"]:
                t["bleus"][0] = 1
        s = stats.analyser(tirages)
        self.assertLess(s["chi2_uniformite"]["p"], 0.001)

    def test_pvalue_chi2(self):
        self.assertAlmostEqual(stats.chi2_pvalue(0, 27), 1.0)
        self.assertLess(stats.chi2_pvalue(60, 27), 0.001)
        self.assertGreater(stats.chi2_pvalue(27, 27), 0.3)


class TestSimulateur(unittest.TestCase):
    def test_determinisme(self):
        tirages = TestStats()._tirages_uniformes(200)
        r1 = simulator.simuler(tirages)
        r2 = simulator.simuler(tirages)
        self.assertEqual(r1, r2)

    def test_roi_proche_theorie(self):
        tirages = TestStats()._tirages_uniformes(3000)
        r = simulator.simuler(tirages)
        for nom, res in r.items():
            self.assertEqual(res["tirages_joues"], 2999)
            self.assertAlmostEqual(res["roi"], -0.3245, delta=0.25, msg=nom)
            self.assertFalse(res["bat_le_hasard_ic95"], msg=nom)

    def test_repetes_bleus(self):
        historique = [tirage(1, [3, 5, 7, 9, 11, 13, 15], [1, 2, 4, 6, 8])]
        self.assertEqual(simulator.strategie_repetes_bleus(historique, random.Random(1)),
                         [3, 5, 7, 9, 11, 13, 15])


if __name__ == "__main__":
    unittest.main()
