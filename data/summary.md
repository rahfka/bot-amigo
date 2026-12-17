# Amigo-Mesure — résumé

Tirages analysés : **1968**
- Uniformité des 28 numéros : chi² = 29.55, p = 0.335 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.679 contre 4.714 attendue (p = 0.489) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.574) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1967 | 31.9% (théorie 32.8%) | -915 € | -23.3% (théorie -33.0%) | non |
| chauds_100 | 1967 | 32.4% (théorie 32.8%) | -1282 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1967 | 32.5% (théorie 32.8%) | -1165 € | -29.6% (théorie -33.0%) | non |
| suites | 1967 | 32.6% (théorie 32.8%) | -1521 € | -38.7% (théorie -33.0%) | non |
| repetes_bleus | 1967 | 33.2% (théorie 32.8%) | -1440 € | -36.6% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
