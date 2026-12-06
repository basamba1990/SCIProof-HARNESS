# CFD-AgentBench v2 — démonstration

Ce benchmark de démonstration utilise une seule tâche : `LAMINAR-PIPE-001`. Il teste l’arithmétique analytique, la comparaison aux résultats OpenFOAM archivés, la lecture des journaux et le refus de revendications plus fortes que les preuves. Ce n’est pas un benchmark représentatif de toute la CFD : une tâche unique de conduite laminaire est simple et doit être complétée par des problèmes plus difficiles rédigés ou autorisés par des experts.

## Fichiers

- `task.md` : prompt de tâche.
- `input.json` et `response.schema.json` : paramètres et interface de réponse.
- `submission/` : sortie et preuves OpenFOAM archivées du dépôt Quantum-Hybrid-PINN.
- `reference-answer.json` : corrigé déterministe; dans un test sérieux, séparer cette référence du prompt fourni au modèle.
- `rubric.md` : barème détaillé.
- `examples/` : sorties parfaites et délibérément fautives pour valider le scoreur.

## Exécution

À la racine du dépôt SciProof :

```bash
python tools/score_cfd_task.py \
  --response benchmark/cfd_laminar_v2/examples/perfect-response.json \
  --output /tmp/cfd-perfect-score.json

python tools/score_cfd_task.py \
  --response benchmark/cfd_laminar_v2/examples/flawed-response.json \
  --output /tmp/cfd-flawed-score.json
```

Le scoreur utilise la bibliothèque standard. La fixture parfaite donne 100/100 et la fixture fautive 62/100 avec quatre alertes d’affirmations excessives. Ces deux fichiers sont des réponses de test écrites à la main; elles ne constituent pas une évaluation de modèle IA. Le score mesure uniquement l’accord à cette tâche et ce barème.

## Protocole de comparaison d’agents

Pour publier un score, fixe la version du prompt, le modèle, le scaffold, les outils permis, le budget de tokens/temps, l’environnement, le nombre d’essais et les règles de reprise humaine. Exécute toutes les configurations avec le même protocole. Pour des sorties stochastiques, rapporte moyenne, dispersion, taux de réponses non valides et erreurs critiques; ne publie pas seulement le meilleur essai. Le modèle et le scaffold influencent tous deux le résultat. Garde un jeu de tâches privées ou des variantes calculables pour réduire la mémorisation et les fuites du corrigé.

Cette tâche est une preuve de fonctionnement du scoreur, pas une comparaison indépendante de modèles. Aucune génération d’agent n’a été notée comme résultat de recherche dans ce kit, sauf les fixtures explicitement synthétiques.

## Provenance et limites

Les artefacts de `submission/` sont copiés du dossier `pilot_case/FRONTIER-LAMINAR-PIPE/submission/` du dépôt Quantum-Hybrid-PINN. Le rapport source documente une exécution d’OpenFOAM v2512 sur un maillage unique de 9 600 cellules. Le solveur atteint `Time = 5000` et termine sur `endTime`; le contrôle `residualControl` n’a pas déclenché. Il ne s’agit pas d’une étude d’indépendance au maillage ni d’une validation expérimentale. Le scoreur n’authentifie pas les journaux. Le pilote LH2 diphasique inconclusif et toute revendication d’avantage quantique sont hors périmètre.

Le dépôt source indique ne pas avoir de licence globale. Clarifier les droits sur les fichiers copiés avant diffusion publique ou commerciale. N’ajouter une licence qu’après avoir résolu ce point.
