# Amigo-Mesure — résumé

Tirages analysés : **1615**
- Uniformité des 28 numéros : chi² = 25.53, p = 0.545 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.666 contre 4.714 attendue (p = 0.143) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.149 contre 5.143 attendu (p = 0.852) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1614 | 31.7% (théorie 32.8%) | -639 € | -19.8% (théorie -33.0%) | non |
| chauds_100 | 1614 | 32.7% (théorie 32.8%) | -1076 € | -33.3% (théorie -33.0%) | non |
| froids_100 | 1614 | 31.9% (théorie 32.8%) | -960 € | -29.7% (théorie -33.0%) | non |
| suites | 1614 | 33.0% (théorie 32.8%) | -1115 € | -34.5% (théorie -33.0%) | non |
| repetes_bleus | 1614 | 32.6% (théorie 32.8%) | -1213 € | -37.6% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
