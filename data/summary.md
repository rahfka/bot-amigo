# Amigo-Mesure — résumé

Tirages analysés : **1965**
- Uniformité des 28 numéros : chi² = 29.25, p = 0.349 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.68 contre 4.714 attendue (p = 0.490) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.587) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1964 | 31.9% (théorie 32.8%) | -909 € | -23.1% (théorie -33.0%) | non |
| chauds_100 | 1964 | 32.4% (théorie 32.8%) | -1280 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1964 | 32.5% (théorie 32.8%) | -1161 € | -29.6% (théorie -33.0%) | non |
| suites | 1964 | 32.6% (théorie 32.8%) | -1515 € | -38.6% (théorie -33.0%) | non |
| repetes_bleus | 1964 | 33.1% (théorie 32.8%) | -1438 € | -36.6% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
