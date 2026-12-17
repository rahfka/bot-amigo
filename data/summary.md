# Amigo-Mesure — résumé

Tirages analysés : **1899**
- Uniformité des 28 numéros : chi² = 29.95, p = 0.317 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.685 contre 4.714 attendue (p = 0.658) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.795) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1898 | 32.0% (théorie 32.8%) | -836 € | -22.0% (théorie -33.0%) | non |
| chauds_100 | 1898 | 32.6% (théorie 32.8%) | -1240 € | -32.7% (théorie -33.0%) | non |
| froids_100 | 1898 | 32.1% (théorie 32.8%) | -1143 € | -30.1% (théorie -33.0%) | non |
| suites | 1898 | 32.7% (théorie 32.8%) | -1437 € | -37.9% (théorie -33.0%) | non |
| repetes_bleus | 1898 | 33.1% (théorie 32.8%) | -1372 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
