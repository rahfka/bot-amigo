# Amigo-Mesure — résumé

Tirages analysés : **1935**
- Uniformité des 28 numéros : chi² = 30.36, p = 0.298 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.575) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.175 contre 5.143 attendu (p = 0.586) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1934 | 32.1% (théorie 32.8%) | -861 € | -22.3% (théorie -33.0%) | non |
| chauds_100 | 1934 | 32.5% (théorie 32.8%) | -1284 € | -33.2% (théorie -33.0%) | non |
| froids_100 | 1934 | 32.2% (théorie 32.8%) | -1166 € | -30.1% (théorie -33.0%) | non |
| suites | 1934 | 32.8% (théorie 32.8%) | -1468 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1934 | 33.3% (théorie 32.8%) | -1398 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
