# Notes de validation et provenance

## Résultats observés sur le prototype

Ces notes doivent être complétées après exécution des commandes de README. Ne pas transformer une validation de fichier en validation de simulation.

## Matériel source inclus

Les fichiers suivants viennent de `/home/ubuntu/Quantum-Hybrid-PINN/pilot_case/FRONTIER-LAMINAR-PIPE/submission/` et ont été copiés dans `demo/submission/` : `result.json`, `report.md` renommé en `original-run-report.md`, et les quatre journaux `blockMesh.log`, `checkMesh.log`, `simpleFoam.log`, `postProcess.log`. Le rapport source indique que les journaux ont été produits par OpenFOAM v2512 et archivés. Le harnais les traite comme entrées non authentifiées.

Le nouveau code vérifie une version de schéma, les entrées affichées, le nom/version déclaré du solveur, les résultats numériques contre une référence analytique et des tolérances, des résidus, un bilan de masse et certains marqueurs de logs. Ces règles ne garantissent pas que les logs correspondent au JSON ni que la référence analytique est appropriée à toutes les géométries ou modèles.

## Vérification envisagée

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m sciproof.cli verify --manifest config/manifest.json --submission demo/submission --output /tmp/sciproof-demo-report.json
```

La sortie attendue doit comporter `PASS` pour l’archive complète, `FAIL` pour la fixture altérée du test, et `INCONCLUSIVE` pour les logs absents. Aucun OpenFOAM n’est démarré.
