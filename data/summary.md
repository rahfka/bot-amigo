# Amigo-Mesure — résumé

Tirages analysés : **1926**
- Uniformité des 28 numéros : chi² = 31.04, p = 0.270 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.556) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.175 contre 5.143 attendu (p = 0.625) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1925 | 31.9% (théorie 32.8%) | -874 € | -22.7% (théorie -33.0%) | non |
| chauds_100 | 1925 | 32.5% (théorie 32.8%) | -1270 € | -33.0% (théorie -33.0%) | non |
| froids_100 | 1925 | 32.2% (théorie 32.8%) | -1163 € | -30.2% (théorie -33.0%) | non |
| suites | 1925 | 32.7% (théorie 32.8%) | -1461 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1925 | 33.3% (théorie 32.8%) | -1393 € | -36.2% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
