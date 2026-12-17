# Amigo-Mesure — résumé

Tirages analysés : **1947**
- Uniformité des 28 numéros : chi² = 29.86, p = 0.321 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.527) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.173 contre 5.143 attendu (p = 0.630) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1946 | 32.1% (théorie 32.8%) | -879 € | -22.6% (théorie -33.0%) | non |
| chauds_100 | 1946 | 32.5% (théorie 32.8%) | -1250 € | -32.1% (théorie -33.0%) | non |
| froids_100 | 1946 | 32.3% (théorie 32.8%) | -1170 € | -30.1% (théorie -33.0%) | non |
| suites | 1946 | 32.8% (théorie 32.8%) | -1485 € | -38.2% (théorie -33.0%) | non |
| repetes_bleus | 1946 | 33.2% (théorie 32.8%) | -1412 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
