# Filtrer un problème industriel coûteux qu’un agent IA peut réellement aider à résoudre

Un problème « coûteux » n’est pas simplement un sujet important. Il faut une perte observable dans un flux existant, une mesure de référence, une action où l’agent peut intervenir et un moyen sûr de vérifier le résultat. L’AI RMF de NIST recommande de gouverner, cartographier, mesurer et gérer les risques dans tout le cycle de vie; pour l’agent, l’évaluation doit donc inclure son modèle, ses outils, son environnement et l’intervention humaine, pas seulement le texte final [1–2].

## Questions d’entretien à poser d’abord

Demande à la personne qui réalise le travail :

1. « Montre-moi le dernier cas concret où cette tâche a été faite. » Cela évite les réponses hypothétiques.
2. « Combien de fois par semaine ou par mois ? Combien de minutes actives et combien de délai d’attente ? » Sépare temps humain, temps machine et temps d’attente.
3. « Quel est le coût complet d’un cas raté : rework, rebut, arrêt, pénalité, ou revue experte ? Peux-tu documenter une valeur ou au moins une fourchette interne ? » Ne transforme pas une estimation en fait.
4. « Quelle décision doit sortir du travail ? Quelle variable, unité, tolérance ou règle permet d’accepter la réponse ? »
5. « Quelles entrées et quels outils sont réellement accessibles à l’agent ? Quelles sont les exclusions de données ? »
6. « Qui est responsable de l’approbation et que fait-on si l’agent est incertain ou indisponible ? »
7. « Comment le travail est-il réalisé aujourd’hui et quelle métrique de base pouvons-nous comparer ? »

## Grille de présélection sur 100 points

Attribue une note entière par ligne après entretien et documente la preuve. Une note sans preuve reçue de l’opérateur vaut zéro jusqu’à vérification.

**A. Coût de référence démontré — 20 points.** 0 si personne ne chiffre le temps ou les pertes; 10 si l’effort et le volume sont mesurés mais sans coût; 20 si temps, fréquence et coûts de rework/erreur sont mesurés à partir d’un échantillon ou d’historiques. On peut calculer le coût mensuel de base ainsi : `N cas/mois × minutes humaines/cas ÷ 60 × coût horaire complet` + coûts documentés de retouche, défaut ou délai. N’ajoute les pertes rares que si elles sont mesurées et attribuables à cette tâche.

**B. Fréquence et volume — 15 points.** 0 pour une tâche exceptionnelle; 8 pour des cas mensuels; 15 pour un flux régulier chaque semaine ou chaque jour avec un volume qui justifie l’intégration et la maintenance. La fréquence acceptable dépend du coût unitaire et du prix de fonctionnement, pas d’un chiffre magique.

**C. Critère de réussite vérifiable — 15 points.** 0 si « la réponse paraît bonne »; 8 si un spécialiste peut noter le résultat après coup; 15 si un test, une référence, un seuil ou un état final vérifiable existe et qu’un expert accepte de le figer avant l’essai.

**D. Entrées et environnement accessibles — 10 points.** 0 si accès impossible ou données interdites; 5 si les données existent mais nécessitent des autorisations/intégrations inconnues; 10 si données d’essai licites et non sensibles sont disponibles, avec un environnement et des outils qu’on peut isoler.

**E. Répétabilité — 10 points.** 0 si chaque cas est essentiellement différent; 5 si quelques familles de cas se répètent; 10 si le processus, les formats et l’issue se répètent suffisamment pour créer une suite d’évaluation. Il faut préserver un jeu de tests non révélé aux agents testés si le benchmark doit mesurer la généralisation.

**F. Faisabilité agentique — 10 points.** 0 si la tâche dépend surtout d’un jugement tacite inaccessible; 5 si l’agent peut produire une ébauche ou collecter des preuves mais doit être assisté; 10 si les étapes et outils sont décrits et que l’agent peut agir avec des permissions limitées. Compare toujours le système complet aux outils actuels, pas un agent isolé en démo.

**G. Coût d’erreur et filet de sécurité — 10 points.** 0 si une mauvaise action non détectée peut causer un dommage grave ou irréversible; 5 si risque modéré avec revue humaine; 10 si sorties vérifiables, actions réversibles, seuil de refus et arrêt humain sont disponibles. Une gravité élevée ne se « compense » pas par la rentabilité : elle déclenche une exclusion tant que contrôles et autorisations ne sont pas démontrés.

**H. Faisabilité de l’intégration et des droits — 10 points.** 0 si aucune autorité n’accorde l’accès, droits ou intégration; 5 si interfaces et propriété restent à clarifier; 10 si sponsor métier/IT, propriétaire des données et voie d’intégration limitée sont identifiés. Estime l’effort d’intégration, de tests, de maintenance et de surveillance avant le prototype.

## Barrières éliminatoires

Même avec un total élevé, ne pas lancer de pilote si aucun responsable métier ne confirme le problème, si l’équipe refuse de définir une mesure de base, si les données ne peuvent être traitées légalement, si les permissions de l’agent sont excessives, si aucun humain ne peut reprendre la main sur une décision à risque, ou si le benchmark ne permet pas de vérifier les erreurs. Pour une tâche de sécurité/santé/opérations critiques, commencer par un environnement de simulation ou une aide non décisionnelle et impliquer les experts responsables.

## Calcul du cas économique avant/après

Valeur nette mensuelle estimée = coûts humains et de retouche effectivement supprimés − coût inférence/calcul − coût de revue humaine restante − coût d’intégration amorti − coût de maintenance, surveillance et incidents. Compare ensuite le taux d’erreur grave, le taux de cas escaladés, le temps de revue et la qualité du résultat contre le workflow de base. N’appelle pas « économies » le temps théorique libéré tant que l’équipe n’a pas une utilisation réelle pour ce temps.

Un POC démarre seulement si : (a) score d’au moins 70/100, (b) aucune barrière éliminatoire, (c) responsable métier nommé, (d) cas permis disponible, (e) baseline définie, (f) critère d’arrêt fixé. 50–69 signifie entretien ou petit test de données, pas développement; moins de 50, chercher un autre problème. Ces seuils sont une règle de tri proposée, pas un standard scientifique ou une preuve universelle de ROI.

## Application à la démo CFD de Samba

Le cas laminaire est bon pour prouver qu’un résultat analytique et des artefacts peuvent être testés, mais il ne prouve pas un « problème coûteux » dans une usine ou un laboratoire. Le dépôt n’inclut pas de mesure client sur fréquence, temps de travail, erreurs opérationnelles, budget ni système décisionnel. Donc le cas sert à tester le benchmark et pas encore à justifier un achat industriel. Il faut interroger des spécialistes CFD sur un flux répétitif réel, par exemple revue de cas, contrôle d’un rapport ou triage d’erreurs OpenFOAM, et ne prendre le coût économique qu’auprès de l’utilisateur concerné.

## Références

[1] [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — cadre volontaire pour gérer les risques des systèmes d’IA.

[2] [Princeton SAgE, Emerging Trends in AI Agent Evaluation](https://sage.cs.princeton.edu/trends/) — l’évaluation des agents tient compte du modèle, du scaffold, des outils, de l’environnement, du résultat et parfois de la trajectoire.

[3] [MLCommons Benchmarks](https://mlcommons.org/benchmarks/) — objectifs de comparaison équitable, reproductibilité et mesure définie avec des communautés expertes.
