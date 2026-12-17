# Amigo-Mesure — résumé

Tirages analysés : **1905**
- Uniformité des 28 numéros : chi² = 30.03, p = 0.313 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.551) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.17 contre 5.143 attendu (p = 0.716) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1904 | 32.0% (théorie 32.8%) | -843 € | -22.1% (théorie -33.0%) | non |
| chauds_100 | 1904 | 32.7% (théorie 32.8%) | -1237 € | -32.5% (théorie -33.0%) | non |
| froids_100 | 1904 | 32.0% (théorie 32.8%) | -1153 € | -30.3% (théorie -33.0%) | non |
| suites | 1904 | 32.6% (théorie 32.8%) | -1447 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1904 | 33.1% (théorie 32.8%) | -1378 € | -36.2% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
