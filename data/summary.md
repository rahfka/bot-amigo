# Amigo-Mesure — résumé

Tirages analysés : **1884**
- Uniformité des 28 numéros : chi² = 30.27, p = 0.302 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.530) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.165 contre 5.143 attendu (p = 0.820) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1883 | 32.1% (théorie 32.8%) | -815 € | -21.6% (théorie -33.0%) | non |
| chauds_100 | 1883 | 32.7% (théorie 32.8%) | -1217 € | -32.3% (théorie -33.0%) | non |
| froids_100 | 1883 | 31.9% (théorie 32.8%) | -1132 € | -30.1% (théorie -33.0%) | non |
| suites | 1883 | 32.6% (théorie 32.8%) | -1432 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1883 | 33.1% (théorie 32.8%) | -1354 € | -35.9% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
