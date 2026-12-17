# Amigo-Mesure — résumé

Tirages analysés : **1980**
- Uniformité des 28 numéros : chi² = 29.95, p = 0.317 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.682 contre 4.714 attendue (p = 0.534) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.17 contre 5.143 attendu (p = 0.467) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1979 | 31.8% (théorie 32.8%) | -935 € | -23.6% (théorie -33.0%) | non |
| chauds_100 | 1979 | 32.3% (théorie 32.8%) | -1304 € | -33.0% (théorie -33.0%) | non |
| froids_100 | 1979 | 32.5% (théorie 32.8%) | -1175 € | -29.7% (théorie -33.0%) | non |
| suites | 1979 | 32.6% (théorie 32.8%) | -1534 € | -38.8% (théorie -33.0%) | non |
| repetes_bleus | 1979 | 33.2% (théorie 32.8%) | -1450 € | -36.6% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
