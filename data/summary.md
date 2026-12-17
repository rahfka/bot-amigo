# Amigo-Mesure — résumé

Tirages analysés : **1956**
- Uniformité des 28 numéros : chi² = 29.17, p = 0.353 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.482) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.171 contre 5.143 attendu (p = 0.632) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1955 | 32.0% (théorie 32.8%) | -895 € | -22.9% (théorie -33.0%) | non |
| chauds_100 | 1955 | 32.4% (théorie 32.8%) | -1266 € | -32.4% (théorie -33.0%) | non |
| froids_100 | 1955 | 32.4% (théorie 32.8%) | -1155 € | -29.5% (théorie -33.0%) | non |
| suites | 1955 | 32.6% (théorie 32.8%) | -1503 € | -38.4% (théorie -33.0%) | non |
| repetes_bleus | 1955 | 33.2% (théorie 32.8%) | -1423 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
