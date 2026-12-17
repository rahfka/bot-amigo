# Amigo-Mesure — résumé

Tirages analysés : **1847**
- Uniformité des 28 numéros : chi² = 29.73, p = 0.326 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.449) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.165 contre 5.143 attendu (p = 0.896) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1846 | 32.3% (théorie 32.8%) | -771 € | -20.9% (théorie -33.0%) | non |
| chauds_100 | 1846 | 32.7% (théorie 32.8%) | -1191 € | -32.3% (théorie -33.0%) | non |
| froids_100 | 1846 | 32.1% (théorie 32.8%) | -1096 € | -29.7% (théorie -33.0%) | non |
| suites | 1846 | 32.6% (théorie 32.8%) | -1384 € | -37.5% (théorie -33.0%) | non |
| repetes_bleus | 1846 | 33.2% (théorie 32.8%) | -1306 € | -35.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
