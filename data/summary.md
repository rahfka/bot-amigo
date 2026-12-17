# Amigo-Mesure — résumé

Tirages analysés : **1788**
- Uniformité des 28 numéros : chi² = 27.42, p = 0.441 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.676 contre 4.714 attendue (p = 0.365) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.168 contre 5.143 attendu (p = 0.910) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1787 | 32.0% (théorie 32.8%) | -693 € | -19.4% (théorie -33.0%) | non |
| chauds_100 | 1787 | 33.1% (théorie 32.8%) | -1167 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1787 | 31.9% (théorie 32.8%) | -1076 € | -30.1% (théorie -33.0%) | non |
| suites | 1787 | 33.1% (théorie 32.8%) | -1258 € | -35.2% (théorie -33.0%) | non |
| repetes_bleus | 1787 | 33.2% (théorie 32.8%) | -1289 € | -36.1% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
