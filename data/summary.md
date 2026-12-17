# Amigo-Mesure — résumé

Tirages analysés : **1923**
- Uniformité des 28 numéros : chi² = 31.24, p = 0.261 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.549) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.172 contre 5.143 attendu (p = 0.645) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1922 | 31.9% (théorie 32.8%) | -870 € | -22.6% (théorie -33.0%) | non |
| chauds_100 | 1922 | 32.6% (théorie 32.8%) | -1264 € | -32.9% (théorie -33.0%) | non |
| froids_100 | 1922 | 32.1% (théorie 32.8%) | -1159 € | -30.1% (théorie -33.0%) | non |
| suites | 1922 | 32.6% (théorie 32.8%) | -1467 € | -38.2% (théorie -33.0%) | non |
| repetes_bleus | 1922 | 33.2% (théorie 32.8%) | -1397 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
