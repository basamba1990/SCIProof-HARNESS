# SciProof Harness (nom de travail)

**Un harnais local, indépendant du fournisseur, qui vérifie des sorties structurées et les preuves déclarées d’agents IA en calcul scientifique.**

Ce dépôt est un prototype de validation produit, pas un produit certifié. Sa première démo réutilise les artefacts archivés du benchmark laminaire OpenFOAM de Samba Ba / Quantum-Hybrid-PINN. Le vérificateur ne relance pas OpenFOAM et ne prouve pas l’origine des fichiers.

## Démo en moins d’une minute

Python 3.10+ suffit; aucune dépendance tierce, clé API, GPU, accès réseau ou installation OpenFOAM n’est requise pour vérifier le paquet archivé.

```bash
PYTHONPATH=src python -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-report.json
```

La sortie attendue est `PASS` pour les contrôles déclarés. Le rapport JSON contient les décisions par contrôle, les empreintes SHA-256 des fichiers accessibles et une interprétation qui précise que les preuves ne sont pas authentifiées. `PASS` ne signifie pas que le calcul a été recalculé ni que la physique est certifiée.

L’exercice destiné à un agent est dans [`demo/task/agent-task.md`](demo/task/agent-task.md). Le résumé des résultats et limites de l’exécution OpenFOAM archivée est conservé dans [`demo/submission/original-run-report.md`](demo/submission/original-run-report.md). Les journaux inclus sont copiés du dépôt source; consulte ce rapport source avant toute interprétation.

## Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

Les tests couvrent la soumission archivée, une valeur numérique volontairement hors seuil, des journaux manquants et le rejet d’un chemin d’artefact sortant du dossier de soumission.

## Benchmark CFD-AgentBench v2

Le dossier [`benchmark/cfd_laminar_v2/`](benchmark/cfd_laminar_v2/BENCHMARK_README.md) contient une tâche de démonstration d’agent, ses données, un schéma JSON, un corrigé de référence, les artefacts archivés et un barème déterministe de 100 points. Pour noter une réponse :

```bash
python tools/score_cfd_task.py \
  --response benchmark/cfd_laminar_v2/examples/perfect-response.json \
  --output /tmp/cfd-score.json
```

La fixture parfaite obtient 100/100; la fixture fautive est pénalisée et déclenche des alertes de surrevendication. Celles-ci sont des fixtures de test, pas les sorties observées de modèles IA. Le benchmark est une tâche simple de conduite laminaire, pas un ensemble représentatif des capacités CFD.

Le barème note l’arithmétique, les mesures archivées, l’interprétation des journaux, les limites et les unités. Dans une comparaison réelle, fixe le même prompt, scaffold, outils, budget et environnement; répète les exécutions stochastiques. Garde le corrigé séparé du prompt et ajoute des variantes et tâches tenues à l’écart avant de publier des comparaisons.

Voir [`docs/INDUSTRIAL_PROBLEM_FILTER_FR.md`](docs/INDUSTRIAL_PROBLEM_FILTER_FR.md) pour les critères chiffrés de sélection d’un problème industriel, et [`docs/OUTREACH_PLAN_FR.md`](docs/OUTREACH_PLAN_FR.md) pour le plan de contact.

## Comment ça marche

`config/manifest.json` décrit un cas, le fichier de résultat attendu, des règles numériques et des marqueurs à retrouver dans les journaux. Les règles initiales prennent en charge l’égalité de chaînes et de booléens, une valeur numérique proche d’une référence, une borne numérique, l’écart relatif entre deux valeurs et la présence d’une chaîne dans un fichier. Le résultat global est `PASS`, `FAIL` ou `INCONCLUSIVE`. Une donnée manquante ou illisible devient `INCONCLUSIVE`, plutôt qu’un succès par défaut.

Une application IA tierce pourrait exporter sa réponse au schéma convenu et appeler ce vérificateur en local ou en CI. Le prototype n’inclut actuellement ni API de fournisseur, ni exécuteur d’agent, ni tableau de bord, ni compte utilisateur, ni exécution de code soumis.

## Interprétation rigoureuse de la démo

Le cas archivé rapporte `delta_p = 3.2050991603 Pa` contre une référence analytique de `3.2 Pa`, et `Re = 99.8731243866` contre `100`. Le rapport source décrit une exécution OpenFOAM v2512, un maillage unique de 9 600 cellules et les journaux correspondants. Le nouveau harnais teste les valeurs et les marqueurs documentés; il ne rejoue pas cette exécution. Il ne certifie ni l’authenticité des journaux ni l’exactitude de la simulation.

Le pilote LH2 diphasique du dépôt source est déclaré **INCONCLUSIVE** avec des problèmes de valeurs non finies. Le prototype ne doit pas présenter ce pilote comme validé. Aucun avantage quantique n’est revendiqué.

## Sécurité, données et droits


## Prochaines étapes produit

Le [kit de pilote v2](docs/PILOT_KIT_V2_FR.md) regroupe le périmètre, les critères d’acceptation et les travaux restant à faire. Il décrit un pilote local limité; il ne signifie pas que le prototype est déjà prêt pour un déploiement industriel.

1. Faire essayer la démo par cinq personnes qui construisent ou évaluent des agents scientifiques.
2. Demander à une équipe extérieure de fournir un résultat structuré et un jeu de critères qu’elle possède ou peut partager.
3. Mesurer le temps d’intégration, les erreurs détectées, les cas ambigus et les éléments dont l’utilisateur a réellement besoin pour approuver une sortie.
4. N’ajouter l’exécution conteneurisée ou des connecteurs qu’après des pilotes autorisés et un modèle de menace défini.

Voir [`docs/PRODUCT_BRIEF_FR.md`](docs/PRODUCT_BRIEF_FR.md) pour la stratégie complète et les supports de pilote.
