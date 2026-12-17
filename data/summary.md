# Amigo-Mesure — résumé

Tirages analysés : **1904**
- Uniformité des 28 numéros : chi² = 30.15, p = 0.307 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.683 contre 4.714 attendue (p = 0.552) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.782) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1903 | 32.0% (théorie 32.8%) | -841 € | -22.1% (théorie -33.0%) | non |
| chauds_100 | 1903 | 32.6% (théorie 32.8%) | -1237 € | -32.5% (théorie -33.0%) | non |
| froids_100 | 1903 | 32.0% (théorie 32.8%) | -1151 € | -30.2% (théorie -33.0%) | non |
| suites | 1903 | 32.6% (théorie 32.8%) | -1445 € | -38.0% (théorie -33.0%) | non |
| repetes_bleus | 1903 | 33.1% (théorie 32.8%) | -1378 € | -36.2% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
