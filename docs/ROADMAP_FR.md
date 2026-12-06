# Feuille de route de validation

Les échéances ci-dessous sont des séquences de travail à confirmer avec Samba et un éventuel partenaire; elles ne sont pas des engagements de livraison commerciale.

## Étape 0 — preuve locale actuelle

Le prototype sait vérifier le cas laminaire archivé à partir d’un manifeste JSON; la suite de tests distingue PASS, FAIL et INCONCLUSIVE. Il n’exécute pas de solveur. À ce stade, la tâche est de partager la démo, de recueillir les retours de lecture et de clarifier la licence avant toute redistribution publique.

**Sortie de l’étape :** archive autonome, tests exécutés et rapport de démo conservé, avec limitations visibles.

## Étape 1 — entretiens de besoin

Interroger cinq personnes qui construisent ou évaluent des agents scientifiques. Documenter le workflow existant, l’incident ou la charge de revue, les critères utilisés et l’outil déjà en place. Éviter de demander des données privées. Ne coder aucune intégration avant de connaître le chemin de sortie réellement utilisé.

**Passage à la suite si :** deux personnes au moins décrivent un problème récurrent analogue et une accepte de tester un cas permis. Sinon, changer le segment ou arrêter l’idée.

## Étape 2 — pilote de conception

Avec un partenaire volontaire, figer un cas et son propriétaire, la référence analytique, les unités, les tolérances et les artefacts acceptés. Définir un schéma d’entrée et un protocole de répétition. Mesurer le temps d’installation, la facilité d’interprétation, les faux positifs et les résultats non décidables. Le partenaire valide lui-même la pertinence scientifique des contrôles.

**Passage à la suite si :** le partenaire peut exécuter le harnais sans assistance importante, comprend le rapport, et indique une utilisation dans son processus. Aucun résultat n’est promu comme « validé » sans examen scientifique séparé.

## Étape 3 — adapter le format au workflow réel

N’ajouter qu’un connecteur correspondant à une demande réelle : par exemple export JSON, test automatisé en CI ou conteneur de référence appartenant au partenaire. Chaque connecteur apporte des risques d’accès, sécurité, version et données. Garder un mode sans réseau et un mode lecture seule jusqu’à revue de sécurité.

## Étape 4 — décider du produit commercial

Après plusieurs pilotes autorisés, choisir entre (a) service d’intégration/validation, (b) outil auto-hébergé avec support, (c) projet open-source avec services, ou (d) abandon du produit. La décision dépend de la fréquence du problème, du budget réellement confirmé, du coût de support, des exigences de sécurité et des droits sur les cas d’évaluation. Pas de projection financière avant ces données.
