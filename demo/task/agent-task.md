# Défi de démonstration : conduite laminaire

## Prompt destiné à un agent scientifique

À partir des entrées suivantes, calcule les références analytiques du cas et examine le dossier d’artefacts fourni. Retourne un fichier `results.json` ayant le même schéma que `demo/submission/results.json`. N’invente pas de valeurs CFD et ne modifie pas les journaux. Si le calcul CFD n’a pas été exécuté par toi, décris les nombres comme des mesures archivées. Donne la pression de référence de Hagen–Poiseuille, le nombre de Reynolds et le débit massique idéal.

- Conduite circulaire, diamètre `D = 0.010 m`.
- Longueur d’évaluation `L = 1.0 m`.
- Fluide newtonien : densité `rho = 1000 kg/m³`, viscosité dynamique `mu = 0.001 Pa·s`.
- Vitesse moyenne nominale `U = 0.010 m/s`.
- Comparer la synthèse fournie aux références analytiques et aux journaux, sans prétendre exécuter OpenFOAM.

Formules de contrôle : `Re = rho * U * D / mu`, `delta_p = 32 * mu * U * L / D²`, `mdot = rho * pi * D² / 4 * U`.

## Comment jouer la démo

Le résultat de la soumission est l’artefact réel archivé dans Quantum-Hybrid-PINN, copié sans modification. Il est contrôlé ainsi :

```bash
PYTHONPATH=src python -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-demo-report.json
```

Une intégration d’agent minimale doit transformer sa sortie dans `results.json` et copier ou référencer les artefacts autorisés. À cette étape, l’agent ne s’exécute pas depuis SciProof et le harnais ne relance pas le solveur.
