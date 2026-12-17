# Amigo-Mesure — résumé

Tirages analysés : **1932**
- Uniformité des 28 numéros : chi² = 30.74, p = 0.282 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.571) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.178 contre 5.143 attendu (p = 0.595) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1931 | 32.0% (théorie 32.8%) | -861 € | -22.3% (théorie -33.0%) | non |
| chauds_100 | 1931 | 32.5% (théorie 32.8%) | -1278 € | -33.1% (théorie -33.0%) | non |
| froids_100 | 1931 | 32.2% (théorie 32.8%) | -1164 € | -30.1% (théorie -33.0%) | non |
| suites | 1931 | 32.7% (théorie 32.8%) | -1468 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1931 | 33.4% (théorie 32.8%) | -1392 € | -36.0% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
