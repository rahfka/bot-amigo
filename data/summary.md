# Amigo-Mesure — résumé

Tirages analysés : **1911**
- Uniformité des 28 numéros : chi² = 30.03, p = 0.313 → compatible avec le hasard
- Paires de numéros voisins : moyenne observée 4.684 contre 4.714 attendue (p = 0.571) → compatible avec le hasard
- Le tirage précédent prédit-il le suivant ? Recouvrement moyen 5.169 contre 5.143 attendu (p = 0.736) → compatible avec le hasard

## Simulation papier (mise fictive 2 €, aucun argent réel)

| Stratégie | Tirages | Taux de gain | Net papier | ROI | Bat le hasard (IC 95 %) |
|---|---|---|---|---|---|
| hasard | 1910 | 32.0% (théorie 32.8%) | -850 € | -22.2% (théorie -33.0%) | non |
| chauds_100 | 1910 | 32.7% (théorie 32.8%) | -1245 € | -32.6% (théorie -33.0%) | non |
| froids_100 | 1910 | 32.1% (théorie 32.8%) | -1153 € | -30.2% (théorie -33.0%) | non |
| suites | 1910 | 32.6% (théorie 32.8%) | -1455 € | -38.1% (théorie -33.0%) | non |
| repetes_bleus | 1910 | 33.1% (théorie 32.8%) | -1386 € | -36.3% (théorie -33.0%) | non |

Règle fixée à l'avance : argent réel uniquement si une stratégie bat le
hasard sur des tirages frais avec un intervalle de confiance à 95 %
excluant 0. Sinon, Amigo reste un loisir à budget fixe.
