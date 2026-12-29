# Agent de documentation uv

## Données
- Dépôt : astral-sh/uv (dossier `docs/`)
- Documents : 81
- Champs : `filename` et `content` (81), `title` et `description` (23)
- Longueur : médiane 4054 caractères, maximum 42807

## Découpage
- 1000/500 : 1084 morceaux
- 2000/1000 : 537 morceaux
- Choix : size=2000, step=1000

## Pourquoi
Un morceau de 2000 caractères garde plus de contexte autour d'une explication.
Il y a aussi deux fois moins de morceaux à indexer.
Ce choix sera vérifié pendant l'évaluation.

## Inspection manuelle (10 morceaux, 2000/1000)
7 clairs, 2 partiels, 1 pauvre (page d'index avec seulement des liens).
Problème observé : coupures au milieu de phrases ou d'exemples.
Piste d'amélioration : découper par titres Markdown.

## Recherche (minsearch)
- "How do I add a development dependency?" : dependencies.md absent du top 5
- "development dependencies" : top 5 entièrement dans dependencies.md
- Boost title/filename : aucun changement sur ces tests


## Jour 2 : Recherche (minsearch) et Agent Function Calling
- Outil : `text_search(query)` (`minsearch`, `num_results=2`, `content[:1500]`)
- Boucle agentique : `ask(question, max_searches=2)` avec appel texte final séparé (pour éviter les erreurs Groq `413` et `400`)
- Modèle utilisé : `openai/gpt-oss-20b` via l'API Responses d'OpenAI
- System prompt : adapté à `astral-sh/uv`, incite à reformuler les recherches, à ne pas inventer et à citer les fichiers sources.

## Évaluation (6 questions, juge openai/gpt-oss-20b)
| Version | Réglages de recherche | Score "good" |
|---|---|---|
| v1 | 1 recherche demandée | 2/6 (33,3 %) |
| v2 | 2 recherches max, extraits de 300 caractères | 1/6 (16,7 %) |

Hypothèse : les extraits de v2 sont trop courts (réduits à cause de la limite Groq).
Limites : peu de questions, consignes du juge différentes entre v1 et v2,
et le juge ne vérifie pas les réponses dans la documentation.
À tester : extraits de 1000 caractères.