# Amigo-Mesure — résumé

Tirages analysés : **1896**
- Uniformité des 28 numéros : chi² = 30.12, p = 0.309 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.645) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.775) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1895 | 31.9% (théorie 32.8%) | -837 € | -22.1% (théorie -33.0%) | non |
| chauds_100 | 1895 | 32.6% (théorie 32.8%) | -1234 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1895 | 32.1% (théorie 32.8%) | -1137 € | -30.0% (théorie -33.0%) | non |
| suites | 1895 | 32.7% (théorie 32.8%) | -1439 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1895 | 33.1% (théorie 32.8%) | -1366 € | -36.0% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
