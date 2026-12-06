# Décision produit et plan de construction — SciProof

**Version de travail : 5 décembre 2026**  
**Nom provisoire : SciProof Harness.** À vérifier avant tout usage commercial ou dépôt de marque.

## Décision

Le kit précédent est le meilleur socle technique. Le texte collé est une bonne vision de direction, mais pas un plan de réalisation fiable tel quel : il empile trop tôt une plateforme web, plusieurs solveurs, un générateur de tâches, une base de données, un tableau de bord et plusieurs domaines physiques.

La direction à retenir est donc : **conserver le harnais SciProof et sa démonstration CFD étroite; reprendre du texte collé l’idée d’évaluer des agents scientifiques; reporter l’expansion produit jusqu’à preuve d’un besoin opérateur.** La première offre à tester est un outil local qui vérifie des sorties d’agents et les artefacts déclarés selon des règles versionnées. Ce n’est ni un solveur CFD, ni un système de certification, ni une plateforme industrielle prête au déploiement.

« Zéro hallucination » ne peut pas être garanti absolument. On peut réduire le risque : distinguer les faits des hypothèses, séparer les références du prompt, enregistrer les versions et paramètres, produire `PASS`, `FAIL` ou `INCONCLUSIVE`, et exiger une revue humaine des critères scientifiques.

## Comparaison des deux options

Le **kit précédent** est plus proche d’une preuve technique : il inclut un CLI Python exécutable, un manifeste de règles, un rapport JSON, des empreintes SHA-256 et des tests. Il dispose d’un cas OpenFOAM laminaire documenté, d’une relance effective dans une build OpenFOAM v2512 et d’un essai d’évaluation de deux modèles. Les neuf tests du prototype passent. Les contrôles portent sur les éléments déclarés et les fichiers fournis; ils ne vérifient pas à eux seuls que la simulation ou les journaux sont authentiques ou physiquement justes.

Le texte collé formule correctement une opportunité possible — évaluer des agents IA sur des tâches physiques — et précise qu’il ne faut pas prétendre certifier un système physique. En revanche, ses cinq modules, sa pile web complète, l’intégration à plusieurs solveurs et ses offres commerciales sont des propositions, pas des capacités présentes ni une demande client démontrée. Lightwheel décrit notamment un environnement de simulation robotique et invite à tester l’évaluation d’une politique existante; cela n’établit pas qu’elle achèterait SciProof [3]. Les exemples d’entreprises doivent rester des interlocuteurs possibles, jamais des clients, partenaires ou prospects confirmés.

Des travaux existent déjà dans l’évaluation de tâches d’ingénierie et de science. Mercor présente OWE-Bench comme un benchmark de 26 tâches sur quatre domaines, avec tests tenus à l’écart, notation continue et huit essais par modèle dans son classement décrit [1]. MLCommons Science maintient une collection structurée de benchmarks scientifiques et d’outils associés [4]. Cela interdit de revendiquer que SciProof serait « le premier » ou un standard. Ces exemples ne prouvent pas non plus qu’il existe une demande payante pour SciProof.

## État vérifié du prototype

Le prototype SciProof v0.1 lit un manifeste JSON, un résultat JSON et des fichiers de preuve présents dans un dossier de soumission. Il applique des règles simples déclarées : égalité de champs, tolérances numériques, bornes, écart entre valeurs et présence de marqueurs dans des journaux. Il produit un rapport JSON, des empreintes SHA-256 et un statut global `PASS`, `FAIL` ou `INCONCLUSIVE`. Il n’exécute pas le code reçu, ne relance pas un solveur et n’authentifie pas l’origine des preuves.

La démonstration réutilise le cas de conduite laminaire de Quantum-Hybrid-PINN. Le dossier source rapporte une perte de pression CFD de 3,2050991603 Pa, contre 3,2 Pa analytiques, et un nombre de Reynolds de 99,8731243866, contre 100. OpenFOAM a été relancé une fois avec la release v2512; la build relancée diffère de celle de l’exécution archivée, même si les valeurs du cas concordent à l’arrondi près. Il s’agit d’une reproduction d’un cas précis, pas d’une étude de convergence au maillage ni d’une validation expérimentale ou générale de la CFD. Voir le [rapport de relance](RESULTATS_CFD_2026-12-05_FR.md) et le [reçu OpenFOAM avec ses traces](../benchmark/cfd_laminar_v2/reproductions/2026-12-05-openfoam-v2512/README_FR.md).

Deux modèles réels ont chacun été interrogés une fois et ont reçu 100/100 du scoreur déterministe. Ce résultat est un pilote d’extraction structurée, pas un classement robuste : le prompt n’était pas aveugle, car le rapport fourni contenait déjà plusieurs résultats attendus; les appels n’ont pas été répétés; la température n’était pas fixée explicitement. Il ne démontre pas que les modèles ont lancé OpenFOAM ni qu’ils maîtrisent généralement la CFD. Les réponses, paramètres et scores sont dans l’[archive du pilote de modèles](../benchmark/cfd_laminar_v2/evaluations/2026-12-05-model-pilot-bundle.tar.gz).

Le dépôt Quantum-Hybrid-PINN reste sans licence globale déclarée selon l’audit local. L’attribution de commits ne suffit pas à établir les droits sur chaque code, donnée, journal, image ou dépendance. Avant de redistribuer ou d’inclure ces éléments dans une offre, il faut vérifier les droits pièce par pièce et choisir explicitement la licence du nouveau code. Le [README source](https://github.com/basamba1990/Quantum-Hybrid-PINN) marque en outre le pilote LH2 diphasique `INCONCLUSIVE`; ce cas ne doit pas devenir une démonstration produit présentée comme validée.

## Produit à tester — définition limitée

**Utilisateur initial visé :** un ingénieur d’évaluation, de calcul scientifique ou de simulation qui doit revoir les sorties structurées d’un agent IA et conserver une trace des contrôles appliqués.

**Problème à vérifier en entretien :** l’équipe ne dispose peut-être pas d’une manière simple et portable de comparer une sortie d’agent à des règles, références, unités et artefacts qu’elle a déjà approuvés. C’est une hypothèse à tester, pas un problème industriel déjà confirmé.

**Promesse mesurée :** « SciProof indique quels contrôles déclarés passent, échouent ou restent indécidables pour les fichiers examinés, et rend le rapport répétable en local ou en CI. » Il ne dit pas que le résultat scientifique est vrai.

**Premier segment technique :** évaluation de sorties d’agents sur des tâches de CFD laminaire simples et reproductibles. La conduite laminaire sert de cas de démonstration, pas de preuve d’un coût industriel. Ne pas commencer par l’hydrogène, les systèmes robotisés, le multiphasique ou les décisions d’exploitation.

## Ce qu’il faut construire maintenant

Le prochain incrément doit rester un outil de ligne de commande, lisible, sans service hébergé ni exécution de code non fiable. Le périmètre recommandé est :

1. Un manifeste versionné qui décrit l’énoncé, les unités, les références, les tolérances, les fichiers requis et la version du scoreur.
2. Un format de sortie documenté avec validation de schéma et rejet des champs inconnus lorsque le schéma l’exige.
3. Un scoreur déterministe couvrant les cas corrects, erreurs de calcul, unités incohérentes, valeurs manquantes, NaN/Inf, journaux manquants, suraffirmations et chemins d’artefacts hors du dossier autorisé.
4. Un rapport lisible par machine et par un ingénieur, conservant l’identifiant de tâche, la version du manifeste et du scoreur, les empreintes des fichiers, les résultats par règle et les limites connues.
5. Un runner de modèles optionnel séparé du scoreur. Il conserve le nom exact du modèle, la date, les paramètres, le prompt exact, les outils/scaffold, les limites de tokens, les réponses brutes et l’usage fourni par l’API. Le scoreur ne doit pas dépendre d’un modèle juge pour les critères numériques déterministes.
6. Une exécution locale reproductible sur les mêmes fichiers et le même manifeste, avec des tests automatisés et des instructions de reproduction.

Le CLI existant couvre déjà une partie de ces points, mais son scoreur ne valide pas aujourd’hui l’origine des journaux ou les propriétés physiques à partir des champs bruts. Toute fonctionnalité ajoutée doit être décrite comme implémentée seulement après tests et preuves correspondantes.

À **ne pas construire maintenant** : générateur automatique de tâches, tableau de bord web, comptes multi-utilisateurs, base PostgreSQL, API hébergée, marketplace de benchmarks, classement public, intégration simultanée à OpenFOAM et SU2, ou lancement de code produit par un agent. Les technologies proposées dans le texte collé (Next.js, FastAPI, PostgreSQL/Supabase, PyTorch, Plotly, Three.js, MLflow, Docker) ne sont pas des exigences établies par le prototype. Ajouter une dépendance seulement si un pilote autorisé révèle un besoin que le CLI actuel ne peut pas traiter.

## Protocole pour rendre le benchmark crédible

Le pilote actuel ne doit pas être présenté comme une mesure générale de compétence. Pour une nouvelle version de benchmark :

- Publier les consignes, le schéma de réponse et les données d’entrée nécessaires, mais retirer du prompt les rapports et narratifs qui révèlent les réponses.
- Garder les références de notation séparées du prompt et prévoir des variantes tenues à l’écart. Contrôler les droits de diffusion pour chaque cas.
- Décrire avant chaque comparaison le modèle exact, le scaffold, les outils, la version du prompt, l’effort de raisonnement, le budget, les limites de temps et les paramètres de génération. Si un paramètre n’est pas contrôlable, le signaler.
- Répéter les essais et publier les résultats par tâche, ainsi que la dispersion et les échecs. Le nombre d’essais et la méthode d’incertitude doivent être décidés avant le test; un seul essai ne permet pas d’estimer la variabilité.
- Vérifier le scoreur par des cas positifs et négatifs écrits indépendamment. Faire relire les tâches et tolérances par un spécialiste CFD qui n’a pas conçu le scoreur.
- Séparer « le modèle a correctement répondu » de « le modèle a exécuté une simulation ». Pour évaluer l’exécution, il faut une preuve d’exécution indépendante et un environnement maîtrisé; le prototype actuel ne la fournit pas.
- Nommer explicitement le domaine et la tâche mesurés. Une performance sur une conduite laminaire ne s’étend pas automatiquement à la turbulence, au multiphasique, aux installations industrielles ou à la sûreté.

La comparaison utile au début n’est pas avec les grands benchmarks sur leur terrain. Elle consiste à démontrer qu’un cas autorisé, des critères préenregistrés et un scoreur fiable permettent à une équipe de réexaminer une sortie et de reproduire l’évaluation avec moins d’ambiguïtés.

## Architecture de réalisation

**Aujourd’hui :** tâche documentée → réponse JSON et fichiers fournis → CLI SciProof + manifeste → rapport par contrôle et SHA-256 → revue humaine.

**Après accord d’un partenaire :** adaptateur vers son format de sortie ou sa CI. Si l’équipe exige de lancer du code généré par un agent, ce sera un chantier distinct : exécution hors réseau, isolation éphémère, limites CPU/mémoire/temps, système de fichiers contrôlé, images épinglées par digest, journaux conservés selon accord, revue de menace et tests de sécurité avant toute donnée client. Ces protections ne sont pas présentes dans le prototype actuel.

**Seulement si plusieurs pilotes le justifient :** empaquetage soutenu, API ou interface web. Les exigences de stockage, contrôle d’accès, suppression des données, journaux d’audit, sauvegarde, support, SBOM et gestion des vulnérabilités devront alors être conçues et testées. Ne pas déclarer une conformité ou une certification inexistante.

## Offre de pilote à tester, pas à vendre comme produit établi

Proposer un **atelier de conception sur un seul cas public, synthétique ou autorisé**. Le partenaire fournit ou approuve l’énoncé, les références, les unités, les critères et les artefacts permis. SciProof fournit un manifeste, jusqu’à dix contrôles déclarés, un rapport local et une séance de restitution. Le pilote ne reçoit ni identifiants de production, ni données personnelles, ni journaux confidentiels; il n’exécute pas de code partenaire et ne certifie pas la simulation.

Avant le début, convenir par écrit du propriétaire des données et des cas, du droit d’usage des sorties, des conditions de conservation, du rôle de chaque partie et des critères d’acceptation. Arrêter si les droits sont flous, si des données sensibles sont transmises sans accord, ou si le partenaire attend une certification scientifique.

L’entretien doit documenter un cas de travail réel : fréquence, temps humain, coût de revue ou de reprise, outils actuels, critères d’approbation, erreurs récentes, propriétaire des données, responsable métier, intégration requise et coût de l’erreur. Les opinions positives sans exemple, baseline et engagement d’essai ne valident pas la demande.

Utiliser la [grille de filtrage industriel](INDUSTRIAL_PROBLEM_FILTER_FR.md) comme règle interne de présélection, pas comme standard externe. Pour le candidat fouling déjà proposé, le score strict est actuellement 0/100 faute de données et de preuves d’un opérateur; cela signifie qu’aucun POC n’est justifié à ce jour, pas que le problème est techniquement impossible [voir le scorecard](SECOND_CANDIDATE_FOULING_SCORE_FR.md).

## Portes de décision

**Porte 1 — preuve technique.** Déjà partiellement franchie : CLI fonctionnel, tests locaux passés, cas OpenFOAM relancé et deux réponses de modèles notées. Limite : petit nombre de cas, une réponse par modèle, tâche non aveugle et pas d’évaluation expérimentale.

**Porte 2 — benchmark crédible.** À franchir avant toute affirmation comparative : cas sans réponse révélée, références séparées, plusieurs essais, métadonnées complètes, scoreur éprouvé sur erreurs, revue scientifique indépendante et artefacts dont les droits sont clarifiés.

**Porte 3 — valeur de workflow.** À franchir avec un partenaire : une personne extérieure exécute l’outil sans assistance importante; l’équipe sait interpréter les résultats; un contrôle utile ou une lacune est démontré; l’usage dans un processus existant est explicitement confirmé. Mesurer le temps d’intégration, les faux positifs et les résultats indécidables.

**Porte 4 — usage industriel.** Avant l’acceptation de données ou l’exécution de code client : examen de sécurité, confinement adapté, contrôle des accès, politique de données et de rétention, inventaire des dépendances et responsabilités contractuelles. Aucun de ces éléments ne doit être annoncé comme accompli avant vérification.

Les seuils de réussite quantitatifs doivent être convenus avec le partenaire avant l’essai. Ne pas inventer un ROI, un tarif, un nombre de clients, une réduction d’erreur ou une conformité réglementaire.

## Message de prise de contact exact

> Bonjour [Prénom], je développe SciProof, un petit outil local qui vérifie des sorties JSON d’agents scientifiques selon des références, tolérances et fichiers explicitement déclarés. Ma démo actuelle porte sur un cas OpenFOAM laminaire archivé : elle vérifie des contrôles et des marqueurs de journaux, mais ne relance pas le solveur, n’authentifie pas les artefacts et ne valide pas la CFD en général. Je cherche à comprendre comment votre équipe vérifie aujourd’hui les sorties d’agents en calcul scientifique ou ingénierie. Seriez-vous disponible pour un échange de 20 minutes autour d’un cas concret et non confidentiel ? Je peux vous envoyer le protocole et les limites avant l’échange.

Ne pas écrire que l’entreprise est un partenaire, qu’elle a manifesté de l’intérêt ou qu’elle pourrait acheter SciProof avant qu’elle ne l’ait dit explicitement. Ne pas joindre de journaux provenant du dépôt Quantum-Hybrid-PINN à un tiers avant d’avoir clarifié leurs droits de redistribution.

## Conclusion opérationnelle

**Choix : kit précédent comme fondation; texte collé comme vision à réduire.** Le produit à tester est SciProof Harness, un vérificateur local et un générateur de rapports d’évaluation scientifique à règles déclarées. Le premier cas reste le benchmark laminaire archivé, mais il doit être rendu aveugle et répété avant toute comparaison de modèles. L’objectif immédiat n’est pas de lancer une plateforme complète : c’est d’obtenir un entretien opérateur, un cas autorisé et une validation indépendante des critères.

À ce jour, SciProof est un prototype technique prometteur pour une démonstration, mais **pas un produit industriel validé ni une activité commerciale prouvée**.

## Références externes vérifiées

[1]: https://www.mercor.com/blog/introducing-owe-bench/ "Mercor, Introducing OWE-Bench for Long-Horizon Engineering Projects"
[2]: https://openworldengineer.mercor.com/ "Mercor, OpenWorldEngineer benchmark"
[3]: https://lightwheel.ai/robofinals-rl-env/early-access "Lightwheel, RoboFinals RL-Env Early Access"
[4]: https://mlcommons-science.github.io/benchmark/ "MLCommons Science Working Group AI Benchmarks Collection"
