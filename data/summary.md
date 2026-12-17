# Amigo-Mesure — résumé

Tirages analysés : **2248**
- Uniformité des 28 numéros : chi² = 38.69, p = 0.068 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.69 contre 4.714 attendue (p = 0.769) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.177 contre 5.143 attendu (p = 0.088) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 2247 | 31.9% (théorie 32.8%) | -1187 € | -26.4% (théorie -33.0%) | non |
| chauds_100 | 2247 | 32.1% (théorie 32.8%) | -1466 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 2247 | 32.3% (théorie 32.8%) | -1438 € | -32.0% (théorie -33.0%) | non |
| suites | 2247 | 32.8% (théorie 32.8%) | -1645 € | -36.6% (théorie -33.0%) | non |
| repetes_bleus | 2247 | 33.6% (théorie 32.8%) | -1708 € | -38.0% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
