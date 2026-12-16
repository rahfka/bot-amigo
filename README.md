# bot-amigo — Amigo-Mesure (papier uniquement)

**Ce bot ne joue jamais d'argent réel.** Il collecte les tirages Amigo de la
FDJ, vérifie statistiquement s'ils se comportent comme du hasard, et fait
jouer des stratégies fictives à 2 € pour mesurer ce qu'elles auraient donné.

Question de départ : « les numéros se suivent souvent, peut-on prédire les
tirages ? » Réponse courte : les suites sont normales (voir plus bas), et ce
bot sert à le prouver chiffres à l'appui, tirage après tirage.

## Comment ça marche

1. **Collecte** (`amigo/collector.py`) : toutes les 15 minutes, GitHub Actions
   télécharge la page officielle du jour
   (`fdj.fr/jeux-de-tirage/amigo/resultats/<date>`, 1 requête) et ajoute les
   nouveaux tirages au journal `data/draws.jsonl` (jamais de doublon).
2. **Statistiques** (`amigo/stats.py`) : fréquences des 28 numéros (test du
   chi²), paires de numéros voisins comparées à la théorie exacte,
   répartition bleus/jaunes, et test « le tirage précédent prédit-il le
   suivant ? ».
3. **Simulation papier** (`amigo/simulator.py`) : 5 stratégies (hasard,
   numéros chauds, numéros froids, suites, répéter les bleus précédents)
   jouent 2 € fictifs par tirage, réglés avec le vrai tableau des gains.
4. **Résumé** : `data/summary.md` est régénéré à chaque collecte, et un
   rapport part vers brainbot si les secrets sont configurés.

## Les chiffres qui comptent

- Amigo : 7 numéros joués parmi 28 ; tirage de 12 numéros (7 bleus + 5
  jaunes) toutes les 5 minutes ; gain dès 4 bons numéros.
- Chance de gagner un lot : **1 sur 3,05**. En moyenne, 3 de vos 7 numéros
  sortent ; il en faut 4.
- La FDJ reverse **67,55 %** des mises (animations « Rang 1 x 2 » incluses ;
  le tableau de base seul donne 67,03 %) : perte moyenne attendue d'environ
  **un tiers des mises**, soit environ **-0,65 € par ticket à 2 €**, quelle
  que soit la grille choisie.
- « Les numéros se suivent souvent » : avec 12 numéros tirés parmi 28, il y a
  en moyenne **4,71 paires de voisins** par tirage, et **99,98 %** des
  tirages contiennent au moins une suite. C'est la norme mathématique, pas
  un signal — le bot compare la distribution observée à cette théorie exacte.

## Règle de décision (fixée à l'avance)

Argent réel uniquement si une stratégie bat le hasard sur des tirages frais,
avec un intervalle de confiance à 95 % excluant 0. Sinon — l'issue attendue
si le générateur FDJ est correct — Amigo reste un loisir à budget fixe :
jamais de « rattrapage » de pertes, arrêt aux seuils fixés.

## Sources

- Tableau des gains : règlement FDJ Amigo applicable au 31 mars 2025,
  article 6 — https://cdn-media.fdj.fr/static/contrib/files/pdf/2025-03-amigo.pdf
  (animations « Rang 1 x 2 » non modélisées).
- Résultats : pages officielles FDJ par date, ex.
  https://www.fdj.fr/jeux-de-tirage/amigo/resultats

## Depuis le téléphone

- **Première collecte / rattrapage** : GitHub > ce dépôt > **Actions** >
  *collecte-amigo* > **Run workflow**, avec `backfill_days` = 7 (ou 30) pour
  récupérer l'historique. Ensuite, la collecte tourne seule toutes les
  15 minutes.
- **Rapport brainbot (optionnel)** : Settings > Secrets and variables >
  Actions > ajouter `BRAINBOT_URL` et `ORCHESTRATOR_SECRET` (même secret que
  brainbot). Sans eux, tout fonctionne, seul le rapport est ignoré.
- **Lire les résultats** : ouvrir `data/summary.md` dans le dépôt.

## Fichiers

| Fichier | Rôle |
|---|---|
| `amigo/collector.py` | Télécharge et lit les pages FDJ, journal sans doublons |
| `amigo/stats.py` | Tests de hasard (chi², voisinages, tirage précédent) |
| `amigo/payouts.py` | Tableau officiel des gains (règlement 31/03/2025) |
| `amigo/simulator.py` | Stratégies fictives à 2 €, réglées sur les vrais tirages |
| `amigo/report.py` | Rapport brainbot (secrets en en-têtes, jamais dans l'URL) |
| `amigo/run.py` | Enchaîne collecte → stats → simulation → résumé |
| `data/draws.jsonl` | Journal des tirages (une ligne JSON par tirage) |
| `data/summary.md` | Résumé lisible, régénéré à chaque collecte |
| `.github/workflows/collect.yml` | Collecte auto toutes les 15 min + lancement manuel |
| `.github/workflows/tests.yml` | Tests automatiques à chaque modification |
| `tests/` | Tests (parseur, gains, maths exactes, déterminisme) — sans réseau |

Python 3.12, bibliothèque standard uniquement : rien à installer.
