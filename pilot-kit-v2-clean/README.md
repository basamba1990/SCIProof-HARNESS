# SciProof Pilot Kit V2 — paquet externe réduit

Ce paquet contient le CLI SciProof, sa suite de tests et un exemple thermique entièrement synthétique. Il sert à un essai technique local. Ce n’est ni un produit certifié ni une validation scientifique.

## Prérequis

Python 3.12.3 est la version utilisée pour le test du paquet. Aucune autre version ou plateforme n’a été testée ici. Le paquet utilise uniquement la bibliothèque standard de Python et ne requiert ni accès réseau, ni clé API, ni GPU, ni solveur CFD.

## Installation et vérification

Extraire le ZIP dans un répertoire de travail neuf, puis ouvrir un terminal dans `SciProof-Pilot-Kit-V2-Clean` :

```sh
python3 -m venv .venv
. .venv/bin/activate
python --version
sha256sum -c SHA256SUMS.txt
PYTHONPATH=src python -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src python -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-report.json
```

Aucune commande `pip install` n’est nécessaire. Les sommes du fichier `SHA256SUMS.txt` couvrent chaque fichier du paquet sauf ce fichier de sommes lui-même. Le fichier `.sha256` livré à côté du ZIP couvre l’archive complète.

Résultat attendu de la démo : `PASS` avec 23 contrôles réussis. Le JSON de compte rendu est écrit dans `/tmp/sciproof-report.json`. Si un résultat diffère, transmettre au mainteneur la version de Python, le système, la commande lancée et le message d’erreur, sans inclure de données confidentielles.

Les commandes d’activation ci-dessus sont pour un shell POSIX. Sur un autre système, utiliser l’interpréteur Python de l’environnement virtuel correspondant.

## Nature de l’exemple

La fixture décrit un profil thermique 1D stationnaire synthétique : `T(x) = 300 + (100/(2×2)) x(1−x)`. Elle a été créée pour tester des contrôles numériques et de fichier. Elle ne provient pas d’un solveur, d’une expérience ou d’un cas CFD.

## Limites connues

SciProof vérifie seulement les règles déclarées dans le manifeste contre les fichiers fournis. Le statut `PASS` ne prouve ni l’auteur, ni la provenance, ni l’authenticité des fichiers. Le CLI ne lance aucun solveur et ne certifie pas l’exactitude scientifique. Il n’exécute pas de code contenu dans les soumissions. La suite de tests couvre des comportements ciblés; elle ne constitue pas un audit de sécurité ni une validation exhaustive.
