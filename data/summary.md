# Amigo-Mesure — résumé

Tirages analysés : **1881**
- Uniformité des 28 numéros : chi² = 30.77, p = 0.281 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.527) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.165 contre 5.143 attendu (p = 0.827) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1880 | 32.1% (théorie 32.8%) | -809 € | -21.5% (théorie -33.0%) | non |
| chauds_100 | 1880 | 32.7% (théorie 32.8%) | -1214 € | -32.3% (théorie -33.0%) | non |
| froids_100 | 1880 | 31.9% (théorie 32.8%) | -1128 € | -30.0% (théorie -33.0%) | non |
| suites | 1880 | 32.6% (théorie 32.8%) | -1428 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1880 | 33.1% (théorie 32.8%) | -1350 € | -35.9% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
