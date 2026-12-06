# Dossier produit — SciProof Harness

## Le choix produit

**SciProof Harness** est un nom provisoire, à vérifier avant toute marque ou lancement. Le produit proposé est un petit outil local qui aide les équipes développant des agents IA scientifiques à vérifier une sortie contre des références, des critères physiques simples et des artefacts de preuve déclarés. Il génère un rapport de contrôles lisible et des empreintes des fichiers examinés.

Il ne vise pas toutes les entreprises IA. Le premier utilisateur cible est un ingénieur d’évaluation, chercheur en IA scientifique ou ingénieur simulation dans une équipe qui construit des agents capables d’écrire ou d’utiliser du code scientifique. Son problème à tester est précis : une sortie peut sembler plausible, sans être reliée de façon vérifiable à des entrées, tolérances, unités, journaux et critères définis avant l’exécution.

La promesse limitée : **« rendre les contrôles d’une évaluation scientifique portables et lisibles, en complément du solveur et du harnais d’agent du client »**. L’outil ne dit pas qu’un résultat est vrai; il indique quels contrôles déclarés sont passés, échoués ou restent indécidables, et quels fichiers ont été examinés.

## Pourquoi ce problème mérite un test — et ce qui n’est pas une preuve de vente

Des benchmarks établis montrent que l’évaluation est une infrastructure de travail, pas un besoin inventé pour ce projet. MLCommons décrit la comparaison équitable, la reproductibilité, l’accès recherche/industrie et le coût comme objectifs de ses benchmarks. Son groupe Science publie un catalogue structuré de benchmarks scientifiques. SWE-bench démontre un autre modèle voisin : tâches réelles, harnais d’évaluation containerisé et résultats reproductibles. Une étude de Princeton sur l’évaluation des agents explique que le résultat dépend aussi du modèle, du scaffold, des outils et de l’environnement; les agents doivent parfois être évalués sur le résultat et la trajectoire [1–4].

Cela indique un domaine concurrentiel mûr, pas une demande validée pour SciProof. MLCommons Science, SWE-bench et les frameworks généraux d’évaluation sont des alternatives et des références de conception. Le produit ne doit pas se présenter comme le premier benchmark scientifique, l’unique vérificateur ou un standard. L’avantage qui pourrait émerger, s’il est prouvé, serait une intégration suffisamment simple pour transformer les exigences scientifiques d’une équipe en critères versionnés, réutilisables et auditables sans l’enfermer dans un fournisseur d’agent.

L’utilisateur a fourni une liste d’entreprises couvrant les modèles, l’évaluation et les données (par exemple Snorkel AI, Scale AI, Prolific, SuperAnnotate, Hugging Face), la robotique, les systèmes physiques, les API et l’infrastructure. Cette liste sert à cadrer des catégories de contacts possibles; ce n’est ni une liste de clients intéressés, ni une preuve que ces sociétés recrutent aujourd’hui ou veulent ce produit. Le post sur l’évolution de l’emploi est un contexte personnel fourni par l’utilisateur, pas un constat de marché utilisé ici.

## Ce que le prototype contient aujourd’hui

Le code Python utilise uniquement la bibliothèque standard. Une configuration JSON déclare les règles; le vérificateur lit une soumission et produit un rapport JSON avec les contrôles et SHA-256. Les statuts sont `PASS`, `FAIL` et `INCONCLUSIVE`. Une soumission incomplète n’est pas transformée en succès. Un contrôle de chemin bloque l’accès aux fichiers hors du répertoire de soumission.

La démonstration reprend le benchmark de conduite laminaire déjà archivé dans Quantum-Hybrid-PINN : `D = 0.01 m`, `L = 1 m`, `rho = 1000 kg/m³`, `mu = 0.001 Pa·s`, `U = 0.01 m/s`. Le rapport de source rapporte un calcul OpenFOAM v2512 avec `delta_p = 3.2050991603 Pa` pour une référence analytique de `3.2 Pa`, et `Re = 99.8731243866` pour une référence de `100`. Il indique un maillage de 9 600 cellules et des journaux archivés [5]. Ces nombres sont copiés d’un rapport et d’un JSON existants; le développement de SciProof ne les a pas recalculés avec OpenFOAM.

Le prototype relit les valeurs, teste des seuils définis dans son manifeste et cherche des marqueurs dans les journaux copiés. Il ne vérifie pas l’identité des fichiers, les signatures, la chaîne de garde, l’image logicielle, les entrées du solveur ou les données brutes. Les hashes identifient le contenu examiné, sans prouver qui l’a produit. Les limites du dépôt sont maintenues : le pilote LH2 diphasique demeure `INCONCLUSIVE`; aucune validation de la phase change, aucune certification de sûreté ni aucun avantage quantique ne sont revendiqués [5–6].

## Périmètre MVP

Le MVP à proposer aux premiers partenaires devrait rester limité à : manifeste lisible par un humain, schéma de sortie versionné, références et tolérances, vérification d’artefacts sans exécuter leur code, statut trivalent, empreintes cryptographiques et rapport clair; exécution locale/CI en mode lecture seule; adaptateur simple JSON vers le harnais existant du partenaire.

À exclure pour l’instant : SaaS multi-tenant, stockage de données client, appels de LLM, classement public de modèles, red-team de sécurité, validation scientifique automatique générale, lancement de code client, rapport de conformité réglementaire et prétention de certifier l’IA. Ces choix évitent d’exposer des données et de créer une promesse technique beaucoup plus large que la preuve disponible.

### Architecture proposée

```text
Agent / modèle du partenaire
          │ export JSON + références autorisées
          ▼
Adaptateur d’entrée propre à l’équipe
          │ résultat + artefacts
          ▼
SciProof CLI ── manifeste de test versionné
          │ PASS / FAIL / INCONCLUSIVE + SHA-256
          ▼
Rapport JSON lisible en revue humaine ou CI
```

Le produit est volontairement externe à l’agent. Cette séparation permet d’évaluer différents fournisseurs avec les mêmes critères, mais seulement si un adaptateur peut traduire leurs sorties dans un format commun. Un protocole précis, les unités, l’algorithme de référence, les tolérances, les versions et les conditions d’exécution doivent être explicités par le client ou un expert du domaine.

## Modèle économique à tester

Ne commence pas par vendre une plateforme universelle. La voie la moins risquée est une co-conception de pilote : adapter le format et les contrôles au cas d’une équipe qui a autorisé les données, puis mesurer si l’intégration et le rapport répondent à un vrai besoin. Un financement potentiel peut ensuite venir d’un mandat d’intégration, d’une offre entreprise auto-hébergée ou d’un noyau ouvert accompagné de services. Aucun de ces modèles n’est validé; ne fixe pas encore une grille de prix ou une prévision de revenu.

Le différenciateur commercial durable ne sera vraisemblablement pas seulement ce script. Il pourrait être le corpus de cas autorisés, la qualité des protocoles, la facilité d’intégration et la preuve qu’un rapport a changé une décision produit. Les jeux de données et benchmarks doivent être obtenus avec des droits explicites.

## Validation de la demande : test sur deux semaines

**Semaine 1 : entretiens de problème, pas démonstration de vente.** Contacter des ingénieurs d’évaluation ou de recherche en équipes qui construisent des agents pour l’ingénierie, la CFD, la physique ou la robotique. Chercher 5 entretiens qualitatifs. Demander comment ils vérifient aujourd’hui les résultats d’un agent, quels échecs leur coûtent du temps, où sont les références et journaux, et qui approuve une sortie. Ne pas demander à des prospects des données confidentielles pour la première démo.

**Semaine 2 : pilote co-construit, seulement avec accord.** Proposer à une équipe volontaire un seul cas public ou synthétique qu’elle possède. Mesurer le temps nécessaire pour intégrer ses sorties, les fausses alertes, les contrôles indécidables et si elle réutiliserait la vérification dans son workflow. Noter les exigences d’installation, de confidentialité, de SBOM, de conteneurs et de signature avant d’accepter des données réelles.

**Continuer si** au moins deux des cinq interviewés identifient un problème récurrent précis et si un partenaire accepte d’essayer un cas d’évaluation réel mais non sensible. **Réviser le segment** si le problème est reconnu mais qu’un framework existant le résout déjà à coût d’intégration moindre. **Arrêter ou repositionner** si personne n’identifie de douleur fréquente ou si les équipes exigent d’abord une validation de calcul que l’outil ne peut pas fournir.

## Kit de prospection pour un partenaire de conception

### Message court en anglais

> Hi [Name] — I’m building a small, vendor-neutral harness for checking scientific-agent outputs against declared physical references, tolerances and evidence files. The first demo uses a reproducible laminar OpenFOAM case from my Quantum-Hybrid-PINN repository. It checks structured results and archived log markers; it does not rerun the solver or certify scientific correctness. I’m looking for one design partner to test whether a local, CI-friendly evidence report would fit your agent-evaluation workflow. Would you be open to a 20-minute conversation about how you currently validate scientific-agent results? I can share the demo and its limitations first.

### Version française

> Bonjour [Prénom], je construis un petit harnais indépendant des fournisseurs pour vérifier les sorties d’agents scientifiques par rapport à des références physiques, des tolérances et des artefacts déclarés. La première démo part d’un cas OpenFOAM laminaire archivé dans mon dépôt Quantum-Hybrid-PINN. Elle contrôle une synthèse structurée et des marqueurs de journaux; elle ne relance pas le solveur et ne certifie pas le résultat scientifique. Je cherche un partenaire de conception pour vérifier si un rapport local, intégrable à la CI, répond à un vrai besoin dans votre workflow d’évaluation d’agents. Seriez-vous disponible 20 minutes pour me dire comment vous validez aujourd’hui ces sorties ? Je peux vous transmettre la démo et ses limites avant l’échange.

### Cinq questions pour le premier entretien

1. Quelle sortie d’agent scientifique devez-vous approuver avant de l’utiliser ?
2. Quels tests de référence, fichiers et critères utilisez-vous actuellement ?
3. Quel échec récent a coûté du temps ou provoqué une fausse confiance ?
4. Qu’est-ce qui doit être enregistré pour qu’un collègue puisse refaire l’évaluation ?
5. Lequel de ces contrôles, s’il existait, serait réutilisé dans votre CI ? Qu’est-ce qui l’empêcherait ?

Ne demande pas « aimeriez-vous cet outil ? »; l’intérêt poli ne valide pas la demande. Le signal utile est un cas précis, un workflow décrit, le consentement à tester et un effort de configuration partagé.

## Risques et exigences avant une collaboration entreprise

Le code actuel n’est pas un environnement d’exécution sécurisé. Il lit des JSON et des journaux, n’exécute pas de code soumis et ne devrait pas être modifié pour lancer un solveur tiers sans isolation, limites ressources et revue de sécurité. Une offre entreprise pourra exiger exécution hors ligne, intégration CI, gestion des versions, signatures, droits d’accès et contrôle de rétention. Il faudra aussi un protocole contre la manipulation des contrôles et les sorties conçues uniquement pour passer un benchmark.

Le dépôt Quantum-Hybrid-PINN signale l’absence de licence globale. Le kit inclut des fichiers de résultat et des journaux du dépôt source pour que la démo soit autonome. Avant de publier ou de commercialiser un package, clarifier les droits de redistribution des artefacts copiés et choisir la licence du nouveau code. Le prototype n’ajoute volontairement aucune licence.

## Repères de candidature et d’emploi

Le prototype peut aussi devenir une preuve de compétence pour candidatures en évaluation scientifique, ingénierie d’agents ou données d’experts. Une annonce micro1 consultée pour le rôle STEM Expert mettait en avant Python, raisonnement scientifique et évaluation des sorties IA; c’est un signal de pertinence du portfolio, pas la garantie d’être accepté ou affecté à un travail. micro1 précise qu’une certification n’assure pas de mission. Pour tout entretien, suis les règles du candidat : les réponses doivent être ton travail original sauf permission explicite d’utiliser une assistance externe [7–8].

## Références

[1] MLCommons décrit les objectifs des benchmarks comme l’équité de comparaison, la reproductibilité et l’accessibilité recherche/industrie : [Benchmark Work](https://mlcommons.org/benchmarks/).

[2] MLCommons Science maintient un catalogue organisé de benchmarks scientifiques : [Science Benchmarks Collection](https://mlcommons-science.github.io/benchmark/).

[3] SWE-bench se base sur des issues GitHub réelles et fournit un harnais d’évaluation containerisé : [SWE-bench Overview](https://www.swebench.com/SWE-bench/).

[4] Princeton SAgE décrit l’évaluation d’agents comme dépendant du modèle, scaffold, outils, environnement et des méthodes d’évaluation : [Emerging Trends in AI Agent Evaluation](https://sage.cs.princeton.edu/trends/).

[5] Dépôt source et rapport des preuves du cas laminaire : [Quantum-Hybrid-PINN](https://github.com/basamba1990/Quantum-Hybrid-PINN) (fichiers inclus dans cette archive; statut des affirmations dérivé du README et du rapport de cas consultés le 5 décembre 2026).

[6] Le [README du pilote LH2](https://github.com/basamba1990/Quantum-Hybrid-PINN/blob/feature/micro1-reproducibility-evidence/pilot_case/PILOT-LH2-001/README.md) marque le cas diphasique comme inconclusif; ce pilote n’a pas été répliqué par SciProof.

[7] Page micro1 Frontier Discoveries : [Frontier Discoveries](https://www.micro1.ai/frontier-discoveries).

[8] Conditions micro1 pour les candidats : [Candidate Terms](https://www.micro1.ai/legal/terms-candidates).
