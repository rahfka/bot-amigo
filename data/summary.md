# Amigo-Mesure — résumé

Tirages analysés : **11**
- Uniformité des 28 numéros : chi² = 9.7, p = 0.999 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.273 contre 4.714 attendue (p = 1.000) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 4.9 contre 5.143 attendu (p = 1.000) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 10 | 10.0% (théorie 32.8%) | -18 € | -90.0% (théorie -33.0%) | non |
| chauds_100 | 10 | 30.0% (théorie 32.8%) | -13 € | -65.0% (théorie -33.0%) | non |
| froids_100 | 10 | 30.0% (théorie 32.8%) | +34 € | +170.0% (théorie -33.0%) | non |
| suites | 10 | 30.0% (théorie 32.8%) | -14 € | -70.0% (théorie -33.0%) | non |
| repetes_bleus | 10 | 30.0% (théorie 32.8%) | -13 € | -65.0% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
