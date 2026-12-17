# Amigo-Mesure — résumé

Tirages analysés : **1872**
- Uniformité des 28 numéros : chi² = 30.98, p = 0.272 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.504) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.167 contre 5.143 attendu (p = 0.859) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1871 | 32.2% (théorie 32.8%) | -793 € | -21.2% (théorie -33.0%) | non |
| chauds_100 | 1871 | 32.8% (théorie 32.8%) | -1201 € | -32.1% (théorie -33.0%) | non |
| froids_100 | 1871 | 31.9% (théorie 32.8%) | -1117 € | -29.8% (théorie -33.0%) | non |
| suites | 1871 | 32.6% (théorie 32.8%) | -1419 € | -37.9% (théorie -33.0%) | non |
| repetes_bleus | 1871 | 33.1% (théorie 32.8%) | -1338 € | -35.8% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
