# Amigo-Mesure — résumé

Tirages analysés : **1920**
- Uniformité des 28 numéros : chi² = 30.86, p = 0.277 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.540) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.169 contre 5.143 attendu (p = 0.735) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1919 | 31.9% (théorie 32.8%) | -866 € | -22.6% (théorie -33.0%) | non |
| chauds_100 | 1919 | 32.6% (théorie 32.8%) | -1260 € | -32.8% (théorie -33.0%) | non |
| froids_100 | 1919 | 32.1% (théorie 32.8%) | -1155 € | -30.1% (théorie -33.0%) | non |
| suites | 1919 | 32.7% (théorie 32.8%) | -1461 € | -38.1% (théorie -33.0%) | non |
| repetes_bleus | 1919 | 33.1% (théorie 32.8%) | -1398 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
