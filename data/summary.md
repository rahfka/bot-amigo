# Amigo-Mesure — résumé

Tirages analysés : **1511**
- Uniformité des 28 numéros : chi² = 21.93, p = 0.741 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.332) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.13 contre 5.143 attendu (p = 0.670) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1510 | 32.6% (théorie 32.8%) | -479 € | -15.9% (théorie -33.0%) | non |
| chauds_100 | 1510 | 32.3% (théorie 32.8%) | -990 € | -32.8% (théorie -33.0%) | non |
| froids_100 | 1510 | 31.9% (théorie 32.8%) | -835 € | -27.7% (théorie -33.0%) | non |
| suites | 1510 | 33.0% (théorie 32.8%) | -1005 € | -33.3% (théorie -33.0%) | non |
| repetes_bleus | 1510 | 32.8% (théorie 32.8%) | -1098 € | -36.4% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
