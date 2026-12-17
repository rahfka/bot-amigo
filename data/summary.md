# Amigo-Mesure — résumé

Tirages analysés : **1890**
- Uniformité des 28 numéros : chi² = 30.51, p = 0.292 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.544) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.164 contre 5.143 attendu (p = 0.812) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1889 | 32.0% (théorie 32.8%) | -827 € | -21.9% (théorie -33.0%) | non |
| chauds_100 | 1889 | 32.7% (théorie 32.8%) | -1224 € | -32.4% (théorie -33.0%) | non |
| froids_100 | 1889 | 32.0% (théorie 32.8%) | -1138 € | -30.1% (théorie -33.0%) | non |
| suites | 1889 | 32.6% (théorie 32.8%) | -1440 € | -38.1% (théorie -33.0%) | non |
| repetes_bleus | 1889 | 33.0% (théorie 32.8%) | -1364 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
