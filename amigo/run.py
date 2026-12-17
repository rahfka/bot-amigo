"""Point d'entrée : collecte -> statistiques -> simulation papier -> résumé.

Usage :
  python -m amigo.run                 # collecte du jour
  python -m amigo.run --backfill 7    # 7 derniers jours (max 30)
  python -m amigo.run --sans-reseau   # résumé seul, à partir du journal
"""

import argparse
import json
from pathlib import Path

from . import collector, report, simulator, stats

RACINE = Path(__file__).resolve().parent.parent
JOURNAL = RACINE / "data" / "draws.jsonl"
CACHE = RACINE / "data" / "cache"
RESUME_MD = RACINE / "data" / "summary.md"
RESUME_JSON = RACINE / "data" / "summary.json"


def _fmt_p(p):
    return f"{p:.3f}" if p >= 0.001 else "< 0,001"


def construire_resume(tirages):
    s = stats.analyser(tirages)
    sim = simulator.simuler(tirages)
    dates = sorted({str(t.get("date") or "")[:10] for t in tirages if t.get("date")})
    dernier_jour = dates[-1] if dates else None
    collecte = {
        "nb_tirages": len(tirages),
        "premier_jour": dates[0] if dates else None,
        "dernier_jour": dernier_jour,
        "tirages_dernier_jour": (
            sum(1 for t in tirages if str(t.get("date") or "")[:10] == dernier_jour)
            if dernier_jour
            else 0
        ),
        "jours_couverts": len(dates),
    }
    choix = simulator.choix_papier(tirages)
    for nom, c in choix.items():
        bilan = sim.get(nom) or {}
        c["net_papier_eur"] = bilan.get("net_papier_eur")
        c["roi"] = bilan.get("roi")
        c["tirages_joues"] = bilan.get("tirages_joues")
    dernier = tirages[-1] if tirages else None
    return {
        "collecte": collecte,
        "stats": s,
        "simulation_papier": sim,
        "choix_papier": choix,
        "dernier_tirage": (
            {
                "date": dernier.get("date"),
                "numero": dernier.get("numero"),
                "bleus": dernier.get("bleus"),
                "jaunes": dernier.get("jaunes"),
            }
            if dernier
            else None
        ),
    }


def resume_markdown(resume):
    s = resume["stats"]
    lignes = ["# Amigo-Mesure — résumé", ""]
    lignes.append(f"Tirages analysés : **{s['nb_tirages']}**")
    if s["nb_tirages"] == 0:
        lignes.append("")
        lignes.append("Journal vide : lancez une première collecte (Actions > Run workflow).")
        return "\n".join(lignes) + "\n"
    u = s["chi2_uniformite"]
    lignes.append(
        f"- Uniformité des 28 numéros : chi² = {u['chi2']}, p = {_fmt_p(u['p'])} "
        f"→ {stats.verdict(u['p'])}"
    )
    v = s["voisines"]
    lignes.append(
        f"- Paires de numéros voisins : moyenne observée {v['moyenne_observee']} "
        f"contre {v['moyenne_theorique']} attendue (p = {_fmt_p(v['p'])}) "
        f"→ {stats.verdict(v['p'])}"
    )
    if "tirage_precedent" in s:
        tp = s["tirage_precedent"]
        lignes.append(
            f"- Le tirage précédent prédit-il le suivant ? Recouvrement moyen "
            f"{tp['recouvrement_moyen_observe']} contre {tp['recouvrement_moyen_theorique']} "
            f"attendu (p = {_fmt_p(tp['p'])}) → {stats.verdict(tp['p'])}"
        )
    lignes += ["", "## Simulation papier (mise fictive 2 €, aucun argent réel)", ""]
    lignes.append("| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |")
    lignes.append("|---|---|---|---|---|---|")
    for nom, r in resume["simulation_papier"].items():
        if r.get("tirages_joues"):
            lignes.append(
                f"| {nom} | {r['tirages_joues']} | {r['taux_gain']:.1%} "
                f"(théorie {r['taux_gain_theorique']:.1%}) | {r['net_papier_eur']:+.0f} € "
                f"| {r['roi']:+.1%} (théorie {r['roi_theorique']:+.1%}) "
                f"| {'oui' if r['bat_le_hasard_ic95'] else 'non'} |"
            )
    lignes += [
        "",
        "Règle fixée à l'avance : argent réel uniquement si une stratégie bat le",
        "hasard sur des tirages frais avec un intervalle de confiance à 95 %",
        "excluant 0. Sinon, Amigo reste un loisir à budget fixe.",
    ]
    return "\n".join(lignes) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="Amigo-Mesure (papier uniquement)")
    ap.add_argument("--backfill", type=int, default=1, help="jours à collecter (1 à 30)")
    ap.add_argument("--sans-reseau", action="store_true", help="résumé seul, sans collecte")
    args = ap.parse_args(argv)

    if not args.sans_reseau:
        dates = collector.dates_backfill(args.backfill)
        ajoutes = collector.collecter(dates, JOURNAL, CACHE)
        print(f"[collecte] {ajoutes} tirage(s) ajouté(s) au journal.")

    tirages = collector.charger_journal(JOURNAL)
    resume = construire_resume(tirages)
    RESUME_JSON.parent.mkdir(parents=True, exist_ok=True)
    RESUME_JSON.write_text(json.dumps(resume, ensure_ascii=False, indent=2), encoding="utf-8")
    RESUME_MD.write_text(resume_markdown(resume), encoding="utf-8")
    print(f"[résumé] {len(tirages)} tirage(s) ; écrit dans data/summary.md")
    report.envoyer_rapport(resume)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
