# Amigo-Mesure — résumé

Tirages analysés : **1731**
- Uniformité des 28 numéros : chi² = 26.93, p = 0.467 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.673 contre 4.714 attendue (p = 0.181) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.164 contre 5.143 attendu (p = 0.884) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1730 | 32.1% (théorie 32.8%) | -649 € | -18.8% (théorie -33.0%) | non |
| chauds_100 | 1730 | 32.9% (théorie 32.8%) | -1116 € | -32.2% (théorie -33.0%) | non |
| froids_100 | 1730 | 31.9% (théorie 32.8%) | -1006 € | -29.1% (théorie -33.0%) | non |
| suites | 1730 | 32.9% (théorie 32.8%) | -1255 € | -36.3% (théorie -33.0%) | non |
| repetes_bleus | 1730 | 33.2% (théorie 32.8%) | -1256 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
