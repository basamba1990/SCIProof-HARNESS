# Relance du cas laminaire — OpenFOAM v2512

## Résultat

Une nouvelle exécution a été menée le 5 décembre 2026 avec le paquet officiel `openfoam2512 2512.0-2` pour Ubuntu 24.04 `arm64`. La build qui apparaît dans le journal est `_bd2b6720-20260127`, version OpenFOAM 2512, `label=32`, `scalar=64`. Le paquet a été installé depuis le dépôt OpenCFD; Docker n’a pas été utilisé. Le rapport de l’exécution archivée mentionne la build `_87ed40d2-20251219`. La release est identique (v2512), mais pas le binaire exact ni l’environnement d’exécution.

Le cas source a été copié dans ce répertoire de reproduction. Le dossier de sortie archivé `5000/` a été supprimé dans cette copie avant lancement. Le dépôt Git `Quantum-Hybrid-PINN` n’a pas été modifié. `blockMesh`, `checkMesh`, `simpleFoam` et `simpleFoam -postProcess -latestTime` se sont tous terminés avec le code de réussite. Le maillage compte 9 600 cellules et `checkMesh` écrit `Mesh OK`. `simpleFoam` a atteint `Time = 5000` puis `End`; le temps `ClockTime` final annoncé est 220 s.

Les sondes de pression aux positions x = 0,2 m et x = 1,2 m donnent `p = 0.003213111908` et `p = 0.000008012747705 m²/s²`. Avec `rho = 1000 kg/m³`, `Δp = rho × (p_in − p_out) = 3.205099160295 Pa`, soit la valeur archivée de 3.2050991603 Pa à l’arrondi près. Le flux de face archivé à la relance, `|sum(phi)| = 1.0894467842e-8 m³/s par radian`, donne `mdot = rho × 72 × |sum(phi)| = 7.84401684624e-4 kg/s`; cela correspond à `Re = 99.8731243866` selon le débit moyen calculé sur la section circulaire nominale. Ces valeurs recollent aux résultats archivés.

**Attention au choix des surfaces de pression :** le post-traitement rapporte également `areaAverage(p) = 0.0039135929159 m²/s²` à l’entrée physique du domaine et zéro à la sortie. Cette différence de patch correspond aux 1,2 m de domaine, y compris la zone d’entrée de 0,2 m. Elle ne doit pas remplacer la différence entre les deux sondes situées sur la longueur d’évaluation de 1,0 m.

Le champ `residualControl` est défini à `1e-6`, mais l’itération initiale finale de `Uz` est `5.581326317e-6`. L’arrêt s’est fait sur `endTime = 5000`, pas sur le critère interne `residualControl`; le résidu final de `Uz` est `4.418670899e-7`. Cela reproduit le comportement signalé dans le rapport archivé.

## Commandes exécutées

Le shell interactif OpenCFD a été utilisé pour initialiser l’environnement :

```bash
bash -ic 'source /usr/lib/openfoam/openfoam2512/etc/bashrc; foamVersion; blockMesh -case "$1"; checkMesh -case "$1"; (cd "$1" && simpleFoam); (cd "$1" && simpleFoam -postProcess -latestTime)' _ /chemin/vers/case
```

Les sorties complètes sont dans `logs/`. Les valeurs post-traitées sont dans `case/postProcessing/`; le cas d’exécution complet est dans `case/`.

## Portée

Cette relance reproduit un seul cas de conduite laminaire, sur un seul maillage, dans une build native du même numéro de version OpenFOAM 2512. Elle ne constitue pas une validation CFD générale, ne remplace pas une étude d’indépendance au maillage et n’inclut pas de comparaison à des mesures expérimentales. La NASA distingue la vérification par référence analytique de la validation par comparaison à des données expérimentales; le rapport NIST traite séparément les incertitudes de calcul, d’entrée et de mesure [1] [2].

## Références

[1]: https://www.grc.nasa.gov/www/wind/valid/tutorial/overview.html "NASA CFD Verification and Validation Overview"
[2]: https://www.nist.gov/publications/summary-industrial-verification-validation-and-uncertainty-quantification-procedures "NISTIR 8298 CFD Verification Validation and Uncertainty Procedures"
