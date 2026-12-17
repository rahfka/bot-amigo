# Amigo-Mesure — résumé

Tirages analysés : **1953**
- Uniformité des 28 numéros : chi² = 28.78, p = 0.372 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.470) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.171 contre 5.143 attendu (p = 0.624) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1952 | 32.0% (théorie 32.8%) | -889 € | -22.8% (théorie -33.0%) | non |
| chauds_100 | 1952 | 32.5% (théorie 32.8%) | -1260 € | -32.3% (théorie -33.0%) | non |
| froids_100 | 1952 | 32.4% (théorie 32.8%) | -1151 € | -29.5% (théorie -33.0%) | non |
| suites | 1952 | 32.7% (théorie 32.8%) | -1497 € | -38.4% (théorie -33.0%) | non |
| repetes_bleus | 1952 | 33.2% (théorie 32.8%) | -1419 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
