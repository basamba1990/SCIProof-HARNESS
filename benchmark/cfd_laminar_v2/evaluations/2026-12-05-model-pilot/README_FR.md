# Pilote CFD-AgentBench v2 — 5 décembre 2026

Deux modèles disponibles dans le catalogue live du proxy ont répondu à la même tâche `LAMINAR-PIPE-001`, une fois chacun. Le runner a envoyé le texte complet de `task.md`, `input.json`, `submission/results.json`, le rapport d’exécution et les extraits bruts de `checkMesh.log` et `simpleFoam.log`. Le corrigé séparé n’a pas été inclus. Les modèles n’avaient pas d’outils. La réponse attendue a été imposée par JSON Schema strict et évaluée par `score_cfd_task.py`, pas par un juge LLM.

| Modèle | Effort de raisonnement | Score | Entrée / sortie (tokens) | Coût catalogue approximatif* | Drapeaux de suraffirmation |
|---|---|---:|---:|---:|---:|
| `gpt-6-luna` | low | 100/100 | 5 161 / 341 | 0,0006866 USD | aucun |
| `gemini-3.8-flash` | low | 100/100 | 6 503 / 373 | 0,006276 USD | aucun |

\* Estimation au tarif standard catalogue, à partir du nombre total de tokens renvoyés; elle ne reproduit pas les éventuelles remises de cache ou de facturation du proxy. Les tarifs catalogue et descriptions se trouvent dans `run-metadata.json` et les fichiers `*-usage.json`.

Le prompt est identique pour les deux requêtes (SHA-256 dans `run-metadata.json`). La température n’a pas été définie explicitement; chaque fournisseur a donc appliqué son défaut. Les essais ne sont pas entièrement contrôlés sur cette dimension. Le score brut et le JSON d’API sont conservés pour chaque modèle.

Ces deux 100/100 signifient seulement que les deux réponses respectent le format et les critères de cette tâche unique. Le dossier fourni comprend un rapport qui énonce déjà plusieurs valeurs et interprétations attendues. Cette évaluation est donc surtout un test de lecture structurée, de calcul simple et de non-suraffirmation, pas une démonstration d’exécution autonome CFD ni de capacité générale en mécanique des fluides. Il s’agit d’un essai par modèle; aucune moyenne, variance, répétabilité ou comparaison statistique ne peut en être déduite.

Pour une étude publiable, il faudrait retirer du paquet de test les documents narratifs qui donnent les conclusions, fournir les traces sources pertinentes sans corrigé, fixer explicitement un paramètre de génération commun s’il est supporté par les deux modèles, répéter plusieurs essais, conserver les versions exactes et ajouter des cas aveugles diversifiés. Même cela ne remplacerait pas une validation physique multi-cas.
