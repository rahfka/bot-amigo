# Amigo-Mesure — résumé

Tirages analysés : **1893**
- Uniformité des 28 numéros : chi² = 30.66, p = 0.285 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.547) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.165 contre 5.143 attendu (p = 0.814) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1892 | 32.0% (théorie 32.8%) | -831 € | -22.0% (théorie -33.0%) | non |
| chauds_100 | 1892 | 32.7% (théorie 32.8%) | -1228 € | -32.5% (théorie -33.0%) | non |
| froids_100 | 1892 | 32.0% (théorie 32.8%) | -1140 € | -30.1% (théorie -33.0%) | non |
| suites | 1892 | 32.7% (théorie 32.8%) | -1435 € | -37.9% (théorie -33.0%) | non |
| repetes_bleus | 1892 | 33.1% (théorie 32.8%) | -1366 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
