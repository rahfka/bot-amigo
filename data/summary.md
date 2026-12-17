# Amigo-Mesure — résumé

Tirages analysés : **1950**
- Uniformité des 28 numéros : chi² = 29.78, p = 0.324 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.528) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.171 contre 5.143 attendu (p = 0.632) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1949 | 32.0% (théorie 32.8%) | -885 € | -22.7% (théorie -33.0%) | non |
| chauds_100 | 1949 | 32.5% (théorie 32.8%) | -1254 € | -32.2% (théorie -33.0%) | non |
| froids_100 | 1949 | 32.3% (théorie 32.8%) | -1173 € | -30.1% (théorie -33.0%) | non |
| suites | 1949 | 32.7% (théorie 32.8%) | -1491 € | -38.2% (théorie -33.0%) | non |
| repetes_bleus | 1949 | 33.2% (théorie 32.8%) | -1416 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
