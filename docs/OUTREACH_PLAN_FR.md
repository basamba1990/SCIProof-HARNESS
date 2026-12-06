# Plan de prise de contact — équipes d’évaluation d’agents scientifiques

## But des échanges

Le but des deux premières semaines n’est pas de vendre une plateforme ni de prétendre que SciProof constitue un standard. Il est de vérifier si une tâche comme LAMINAR-PIPE-001 ressemble à un besoin réel d’évaluation, quels critères une équipe ajouterait ou supprimerait, et si elle accepterait de contribuer un cas non sensible ou public. Princeton SAgE décrit l’évaluation comme une propriété du système complet (modèle, scaffolding, outils, environnement et parfois humain); MLCommons insiste sur des règles de benchmark équitables et reproductibles. Présente donc une tâche figée et son barème plutôt qu’une démo vague [1–2].

## Qui contacter en premier

Cible d’abord les personnes dont le rôle couvre explicitement l’évaluation, les benchmarks, les agents scientifiques ou le calcul scientifique assisté par IA : ingénieur·e d’évaluation/AI Evals, responsable benchmark, chercheur·se en agents/outils, ingénieur·e HPC/CFD qui teste des assistants de simulation, ou gestionnaire de dataset scientifique.

Trois groupes sont pertinents :

1. Les chercheurs et développeurs qui travaillent sur la science de l’évaluation d’agents. La page de Princeton SAgE expose le travail et les sujets de l’équipe; recherche des publications récentes, mainteneurs et profils professionnels pour personnaliser l’approche.
2. Les mainteneurs des catalogues et benchmarks scientifiques ouverts, notamment le groupe MLCommons Science. La collection publie des définitions structurées et invite les contributions selon ses règles; demande d’abord où un cas CFD de ce type s’insère ou ne s’insère pas, sans revendiquer de partenariat [2–3].
3. Les petites équipes/labs construisant des agents pour la physique, la CFD ou la robotique. Le meilleur contact est l’auteur d’un benchmark, d’un environnement d’exécution ou d’un papier agentique, plutôt qu’une adresse générale commerciale.

Cherche par fonctions et publications, pas par titres supposés. Sur LinkedIn, GitHub, arXiv ou les pages de lab, sélectionne des personnes ayant publié ou maintenu un travail relié à l’évaluation. Vérifie chaque affiliation et activité récente avant envoi. Ne transforme pas les listes d’entreprises copiées dans les notes de Samba en preuve de recrutement ou d’intérêt.

## Première vague : 12 contacts personnalisés maximum

Prépare quatre contacts par groupe et limite-toi à douze messages individuels. Tiens une fiche avec : personne et organisation vérifiées, lien du travail pertinent, raison concrète du contact, date du message, réponse, problème actuel entendu, statut d’autorisation des données, prochaine étape. Ne collecte pas d’informations sensibles et n’automatise pas un envoi massif.

Avant chaque envoi, lance la démo localement et ouvre le rapport JSON. Partage un lien vers le code seulement si la licence des artefacts inclus est clarifiée. À défaut, envoie une courte description de la tâche et un extrait synthétique non protégé, ou précise que l’archive est privée/de démonstration et demande un avis sans redistribution. Le dépôt source signale l’absence de licence globale; ne republie pas ses fichiers sans autorisation.

## Message court en anglais

> Subject: Feedback on a small CFD-agent evaluation task
>
> Hi [Name], I read your work on [specific paper, benchmark, or tool]. I’m building a small, reproducible evaluation task for scientific agents using an archived laminar-pipe OpenFOAM case from my Quantum-Hybrid-PINN project. The task asks an agent to calculate analytical references, inspect solver evidence, and avoid unsupported claims; it has a deterministic 100-point rubric. It does not rerun OpenFOAM or claim general CFD validation. Could I ask for 20 minutes of feedback on whether this tests a meaningful capability in your evaluation workflow? I’m especially interested in what is missing, too easy, or unfair. I can send the task and scoring rubric first. If the example is not relevant, I’d still appreciate a pointer to a better benchmark owner.
>
> Best,
> Samba Ba

## Message en français

> Objet : Avis sur une petite tâche d’évaluation d’agents CFD
>
> Bonjour [Prénom], j’ai lu votre travail sur [publication, benchmark ou outil précis]. Je construis une petite tâche reproductible d’évaluation d’agents scientifiques à partir d’un cas laminaire OpenFOAM archivé dans mon projet Quantum-Hybrid-PINN. L’agent doit calculer les références analytiques, lire les preuves d’exécution et éviter les affirmations non étayées; la tâche a un barème déterministe sur 100 points. Elle ne relance pas OpenFOAM et ne prétend pas valider la CFD en général. Accepteriez-vous 20 minutes de retour sur la pertinence de cette tâche pour votre workflow d’évaluation ? Je cherche surtout à savoir ce qui manque, ce qui est trop facile ou ce qui serait injuste. Je peux vous transmettre l’énoncé et le barème avant l’échange. Si le cas n’est pas pertinent, un contact vers le bon mainteneur de benchmark serait déjà très utile.
>
> Merci,
> Samba Ba

## Déroulé de l’entretien de 20 minutes

**Minutes 0–3 :** demande à la personne de décrire sa fonction et son cas d’usage. Ne commence pas par présenter le produit.

**Minutes 3–8 :** demande comment elle note actuellement l’agent : tâche, référence, outils, budget, répétitions, personne qui arbitre et façon d’éviter les fuites de réponse.

**Minutes 8–13 :** présente LAMINAR-PIPE-001, son barème et ses limites. Demande quels critères sont valides, redondants ou trop faciles. Montre que l’échec « affirme avoir rerun OpenFOAM » est un défaut critique.

**Minutes 13–17 :** demande quel cas réel, autorisé et non sensible pourrait éprouver cette méthode. Vérifie ses droits, les sorties attendues et les risques avant d’accepter quoi que ce soit.

**Minutes 17–20 :** propose une suite légère : retour écrit sur une version, revue de cas, ou pilote d’un seul problème. Ne parle ni de financement ni de partenariat public avant d’avoir un accord explicite.

Questions : « Que devez-vous décider à partir du score ? », « Comment savez-vous qu’une réponse est correcte ? », « Quelle variabilité d’agent exige plusieurs essais ? », « Quel cas révèle une fausse confiance ? », « Que devrait rester caché pour éviter que l’agent récite le corrigé ? », « Quelle forme de contribution ou de citation vous conviendrait ? »

## Calendrier sur 10 jours ouvrés

**Jours 1–2 :** vérifier les profils et publications, personnaliser quatre messages, vérifier le paquet et les droits sur les fichiers. **Jours 3–4 :** envoyer quatre contacts académiques/évaluation; tenir un suivi manuel. **Jours 5–6 :** envoyer quatre mainteneurs/communautés de benchmarks, après lecture de leurs règles de contribution. **Jours 7–8 :** envoyer quatre équipes appliquées en CFD/IA scientifique; proposer un entretien, pas une vente. **Jours 9–10 :** organiser les retours, changer seulement les critères justifiés par l’évaluation, puis renvoyer une version datée aux personnes consultées.

Relance unique après 5 à 7 jours ouvrés, en une phrase et avec une sortie facile (« aucun souci si ce n’est pas votre sujet »). Après une réponse négative ou une demande de ne plus être contacté, arrêter. Ne pas automatiser ni envoyer le même texte en masse.

## Indicateurs de validation

Consigne les messages envoyés et réponses, mais juge surtout les signaux : entretien confirmé, critique précise du barème, cas proposé avec droits, essai du scoreur par quelqu’un d’autre que Samba, ou invitation à contribuer au protocole. Les likes, réponses polies et ouvertures de messages ne valident pas une demande.

Après 12 contacts, continuer à améliorer le benchmark si au moins trois personnes pertinentes donnent un retour détaillé et si une propose un cas ou un essai indépendant. Si les experts disent que le cas est trop trivial, garder la tâche comme contrôle de base et demander un cas plus difficile au partenaire. Si les réponses disent qu’un test existant couvre exactement le besoin, étudier une contribution à ce test plutôt que lancer une concurrence.

## Références

[1] [Princeton SAgE](https://sage.cs.princeton.edu/trends/) décrit l’évaluation des agents au niveau du système et les risques de protocole.

[2] [MLCommons Benchmarks](https://mlcommons.org/benchmarks/) décrit les objectifs des benchmarks et la gouvernance par groupes d’experts.

[3] [MLCommons Science Benchmarks Collection](https://mlcommons-science.github.io/benchmark/) maintient une ontologie et un processus public de contributions pour les benchmarks scientifiques.
