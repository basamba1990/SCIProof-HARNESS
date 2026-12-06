# Présenter SciProof en une page

**Nom provisoire : SciProof Harness.** Petit vérificateur local et indépendant du fournisseur pour les sorties structurées d’agents IA en calcul scientifique.

## Le problème visé

Quand un agent produit un nombre ou un rapport de simulation, une réponse plausible ne suffit pas à un chercheur ou un évaluateur. Il faut savoir si les références, unités, seuils, journaux et fichiers exigés sont présents et cohérents, et identifier les contrôles qui n’ont pas pu être exécutés.

## La démo

La version actuelle contrôle une synthèse JSON et quatre journaux archivés d’un cas de conduite laminaire OpenFOAM conservé dans le dépôt Quantum-Hybrid-PINN. À l’exécution, elle rend `PASS`, `FAIL` ou `INCONCLUSIVE` pour 23 règles déclarées et inscrit les hashes SHA-256 des artefacts examinés. Le résultat de démonstration passe les 23 règles.

## Ce qui est différent d’une preuve scientifique

Le prototype vérifie les fichiers fournis; il ne relance pas OpenFOAM, n’authentifie pas les journaux et ne certifie ni le modèle ni le résultat scientifique. Le rapport du dépôt décrit un cas laminaire sur un maillage de 9 600 cellules; il ne fait pas état d’une étude d’indépendance au maillage. Le pilote LH2 diphasique reste `INCONCLUSIVE`. Aucun avantage quantique n’est revendiqué.

## Ce qui est demandé aux partenaires

Un entretien de 20 minutes pour comprendre le workflow de validation actuel, puis éventuellement un pilote sur un seul cas permis et non sensible. Nous voulons savoir si un manifeste versionné, un lancement local et un rapport d’artefacts facilitent réellement la revue. Le produit n’a pas encore de connecteur fournisseur, de service hébergé ou d’utilisateur externe.

## Exécution

Depuis la racine du kit :

```bash
PYTHONPATH=src python -m sciproof.cli verify --manifest config/manifest.json --submission demo/submission --output /tmp/sciproof-report.json
PYTHONPATH=src python -m unittest discover -s tests -v
```

Avant toute redistribution commerciale, clarifier les droits sur les journaux et résultats copiés depuis le dépôt source et choisir une licence pour le nouveau code. Le dossier produit détaille les hypothèses, la validation client et la feuille de route.
