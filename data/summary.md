# Amigo-Mesure — résumé

Tirages analysés : **1917**
- Uniformité des 28 numéros : chi² = 30.71, p = 0.283 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.530) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.733) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1916 | 32.0% (théorie 32.8%) | -860 € | -22.4% (théorie -33.0%) | non |
| chauds_100 | 1916 | 32.6% (théorie 32.8%) | -1254 € | -32.7% (théorie -33.0%) | non |
| froids_100 | 1916 | 32.1% (théorie 32.8%) | -1160 € | -30.3% (théorie -33.0%) | non |
| suites | 1916 | 32.6% (théorie 32.8%) | -1462 € | -38.1% (théorie -33.0%) | non |
| repetes_bleus | 1916 | 33.1% (théorie 32.8%) | -1394 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
