# Amigo-Mesure — résumé

Tirages analysés : **1914**
- Uniformité des 28 numéros : chi² = 30.48, p = 0.293 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.517) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.743) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1913 | 32.0% (théorie 32.8%) | -854 € | -22.3% (théorie -33.0%) | non |
| chauds_100 | 1913 | 32.7% (théorie 32.8%) | -1248 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1913 | 32.1% (théorie 32.8%) | -1156 € | -30.2% (théorie -33.0%) | non |
| suites | 1913 | 32.6% (théorie 32.8%) | -1458 € | -38.1% (théorie -33.0%) | non |
| repetes_bleus | 1913 | 33.2% (théorie 32.8%) | -1388 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
