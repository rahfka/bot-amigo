# Amigo-Mesure — résumé

Tirages analysés : **1944**
- Uniformité des 28 numéros : chi² = 30.02, p = 0.313 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.511) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.173 contre 5.143 attendu (p = 0.622) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1943 | 32.1% (théorie 32.8%) | -875 € | -22.5% (théorie -33.0%) | non |
| chauds_100 | 1943 | 32.6% (théorie 32.8%) | -1244 € | -32.0% (théorie -33.0%) | non |
| froids_100 | 1943 | 32.3% (théorie 32.8%) | -1166 € | -30.0% (théorie -33.0%) | non |
| suites | 1943 | 32.7% (théorie 32.8%) | -1483 € | -38.2% (théorie -33.0%) | non |
| repetes_bleus | 1943 | 33.3% (théorie 32.8%) | -1406 € | -36.2% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
