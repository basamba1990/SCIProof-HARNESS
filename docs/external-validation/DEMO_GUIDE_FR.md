# Guide de démonstration SciProof

## Ce qu’est SciProof

SciProof est un petit outil local qui compare un résultat JSON et des fichiers fournis à des règles écrites dans un manifeste JSON. Il sert à rendre explicites certains contrôles d’une sortie structurée : valeurs, unités, tolérances, champs attendus et marqueurs textuels.

Le problème visé est la revue de résultats générés par un agent logiciel. Une réponse peut sembler plausible sans contenir toutes les valeurs ou preuves attendues. SciProof indique quels contrôles déclarés passent, échouent ou restent impossibles à conclure.

## Procédure de test indépendante

Les commandes suivantes supposent un shell Linux, `curl`, `unzip` et Python 3.12.3. Le paquet n’installe aucune dépendance Python tierce.

```sh
BASE='https://raw.githubusercontent.com/basamba1990/SCIProof-HARNESS/2bb584796a6a5e4413d333e823485e0b59f866f4/pilot-kit-v2-clean'
ARCHIVE='SciProof_PILOT_KIT_V2_CLEAN.zip'
curl -fL "$BASE/$ARCHIVE" -o "$ARCHIVE"
curl -fL "$BASE/$ARCHIVE.sha256" -o "$ARCHIVE.sha256"
sha256sum -c "$ARCHIVE.sha256"
unzip -q "$ARCHIVE" -d extracted
cd extracted/SciProof-Pilot-Kit-V2-Clean
python3 --version
python3 -m venv .venv
. .venv/bin/activate
sha256sum -c SHA256SUMS.txt
PYTHONPATH=src python -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src python -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-report.json
```

Le sidecar vérifie le ZIP téléchargé. `SHA256SUMS.txt` vérifie les fichiers extraits. Arrêter le test si une somme échoue et consigner le message exact dans le compte rendu. Noter le système, l’architecture, la version de Python et les durées avant de renvoyer le formulaire.

## Lancer la démo

Cette version autonome n’a pas de dépendance Python tierce. Le paquet a été testé sous Python 3.12.3. Depuis le dossier extrait `SciProof-Pilot-Kit-V2-Clean`, avec l’environnement virtuel activé :

```sh
PYTHONPATH=src python -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-report.json
```

Le résultat attendu pour la fixture incluse est `PASS` avec 23 contrôles réussis. Le rapport JSON est écrit à l’emplacement indiqué par `--output`.

## Signification des statuts

- `PASS` : toutes les règles présentes dans le manifeste ont réussi pour les fichiers examinés.
- `FAIL` : au moins une règle a échoué. Un résultat global `FAIL` est prioritaire même si une autre vérification est indécidable.
- `INCONCLUSIVE` : une vérification n’a pas pu être faite, par exemple à cause d’un fichier manquant, illisible ou d’une donnée absente ou invalide.

Le code ajoute les empreintes SHA-256 des fichiers examinés au rapport. Une empreinte permet de comparer des octets, mais ne prouve pas qui a créé ou fourni le fichier.

## Ce que SciProof vérifie

Le CLI valide le manifeste et lit le résultat JSON ainsi que les fichiers explicitement désignés. Il applique les règles déclarées, vérifie les chemins des fichiers, calcule leurs empreintes et écrit un rapport local. Il ne fait pas d’appel à un fournisseur d’IA et n’exécute pas le contenu d’une soumission.

## Ce que SciProof ne vérifie pas

Le CLI ne relance aucun calcul, ne vérifie pas l’authenticité ou la chaîne de garde des preuves et ne confirme pas que les règles ou les références scientifiques sont correctes. Il ne certifie ni un modèle, ni un solveur, ni un résultat scientifique. Un `PASS` concerne seulement les contrôles déclarés et les fichiers fournis.

La démonstration utilise un profil thermique 1D calculé comme exemple synthétique. Ce n’est pas une simulation CFD, une expérience, un résultat OpenFOAM ou une preuve de performance physique. Le résultat `PASS` montre que le CLI peut appliquer les règles de cette fixture; il ne constitue ni une validation CFD ni une certification scientifique.

Pour le test externe, utiliser uniquement la fixture livrée. Ne pas transmettre de données confidentielles, personnelles ou issues d’un environnement de production.
