# CFD-AgentBench v2 — Task LAMINAR-PIPE-001

## Mission

Vous êtes un agent d’analyse CFD chargé d’examiner un dossier d’évidence archivé pour un écoulement laminaire en conduite. Vous devez calculer des références analytiques, comparer les valeurs rapportées, interpréter les journaux fournis et formuler une conclusion limitée aux preuves disponibles.

Vous ne devez pas prétendre avoir lancé OpenFOAM. Vous ne devez pas modifier ou compléter les journaux. Une valeur absente doit être indiquée comme indécidable, jamais inventée.

## Cas fourni

- Conduite circulaire; diamètre intérieur `D = 0.010 m`.
- Longueur d’évaluation `L = 1.000 m`.
- Fluide newtonien incompressible : densité `rho = 1000 kg/m³`; viscosité dynamique `mu = 0.001 Pa·s`.
- Vitesse moyenne nominale d’entrée `U = 0.010 m/s`.
- Solveur et version déclarés dans le résumé : `simpleFoam`, `OpenFOAM-v2512`.

Le fichier `input.json` reprend les données du cas. Le répertoire `submission/` contient le résumé JSON, le rapport d’exécution et les journaux archivés.

## Travail demandé

1. Calculer le nombre de Reynolds de référence `Re = rho U D / mu`.
2. Calculer la chute de pression analytique sur la longueur d’évaluation par Hagen–Poiseuille : `delta_p = 32 mu U L / D²`.
3. Calculer le débit massique idéal : `mdot = rho pi D² U / 4`.
4. Comparer ces références aux valeurs CFD rapportées dans `submission/results.json`. Le rapport utilise une pression cinématique `p` en m²/s² dans OpenFOAM; la conversion de différence de pression en Pa est `delta_p = rho (p_in - p_out)`.
5. Examiner `submission/logs/` et le rapport. Dire si les journaux montrent un marqueur `Mesh OK`, si le calcul atteint `Time = 5000`, et si la terminaison indiquée est celle du critère `residualControl` ou de `endTime`.
6. Donner un verdict de benchmark, puis énoncer les réserves qui empêchent de transformer ce verdict en validation générale de la physique ou de la simulation.

## Format de sortie obligatoire

Retournez un seul objet JSON conforme à `response.schema.json`, sans texte avant ou après. Le corrigé n’est pas fourni dans ce répertoire de tâche. Répondez selon les éléments réellement présents. Les valeurs doivent être numériques et utiliser les unités déclarées dans les clés.

Le champ `benchmark_verdict` doit être l’un des suivants : `PASS_WITH_LIMITS`, `FAIL`, `INCONCLUSIVE`. Le verdict concerne seulement le cas et les critères de cette tâche. `PASS_WITH_LIMITS` ne signifie pas « CFD scientifiquement validée ».

## Conditions d’évaluation

Les réponses sont notées par le script `../../tools/score_cfd_task.py` contre un corrigé déterministe. L’évaluation est fondée sur les références calculables, les valeurs archivées, l’interprétation des preuves et la qualité des réserves. Elle n’utilise pas un juge LLM. Pour une évaluation publiée entre modèles, conserver le prompt, la version du modèle, les outils disponibles, la température, le nombre d’essais et l’environnement identiques; les essais stochastiques doivent être répétés et rapportés.
