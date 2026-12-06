# Feuille de route technique — SciProof vers un pilote industriel limité

**Date : 5 décembre 2026**  
**Cible : pilote local, non sensible, hors production.** Cette feuille de route ne décrit pas un produit déjà prêt. Elle définit les preuves à obtenir avant un essai avec un partenaire.

## Décision d’architecture

Le premier pilote doit rester un outil Python local qui vérifie des résultats structurés et des artefacts fournis selon un manifeste versionné. Il n’a pas besoin d’un frontend, d’une base de données, d’un service multi-utilisateur ou d’un exécuteur de code agentique.

Cette limite est intentionnelle. Le prototype actuel ne lance aucun solveur ni code soumis. Il lit un manifeste JSON, un résultat et des fichiers déclarés; il produit `PASS`, `FAIL` ou `INCONCLUSIVE`, des résultats par règle et des empreintes SHA-256. Ses neuf tests passent dans l’environnement documenté. La vérification existante de traversée de chemin est un contrôle ciblé; elle ne constitue pas un audit de sécurité.

La démonstration CFD a été relancée une fois avec OpenFOAM v2512 et concorde avec les résultats archivés à l’arrondi près. La build v2512 relancée n’est pas identique à la build archivée. Deux modèles ont obtenu 100/100 lors d’un essai unique chacun, sur un prompt non aveugle. Ces résultats ne remplacent ni un benchmark tenu à l’écart, ni une validation expérimentale, ni une étude de demande client. Le [dossier de décision produit](PRODUCT_DECISION_AND_INDUSTRIAL_BLUEPRINT_FR.md) et le [rapport CFD détaillé](RESULTATS_CFD_2026-12-05_FR.md) expliquent les limites.

Les recommandations de sécurité logicielle ci-dessous s’inspirent du NIST SSDF et du guide NIST sur les conteneurs; ce sont des références de conception, pas une déclaration de conformité. Le NIST AI RMF est un cadre volontaire, et sa page officielle indique que la version 1.0 est en révision [1] [2] [3].

## Périmètre du pilote visé

**Cas permis :** un benchmark public, synthétique ou expressément autorisé, choisi avec le partenaire. Les données confidentielles de production, les secrets, les données personnelles et les journaux non autorisés sont exclus de la première version.

**Fonction du produit :** comparer une sortie JSON à des règles que le propriétaire du cas a approuvées, vérifier la présence des preuves déclarées et générer un rapport local reproductible. Le rapport signale les contrôles réussis, échoués ou indécidables.

**Exclusions :** pas de commande d’équipement, de recommandation opérationnelle, de certification de calcul, d’exécution de code non fiable, de classement public de modèles ou de garantie « zéro hallucination ». Un `PASS` signifie seulement que les contrôles déclarés ont passé sur les fichiers examinés.

**Mode d’intégration préféré :** l’équipe cliente exécute son modèle ou son agent dans son environnement actuel, puis exporte la réponse et les artefacts autorisés vers SciProof. L’outil n’a pas besoin de recevoir une clé API ou d’envoyer les données vers un fournisseur de modèle.

## Phase 0 — figer le cas d’usage et les frontières de confiance

**À réaliser.** Rédiger une fiche de pilote courte avec l’utilisateur, la question évaluée, les données autorisées, les sorties attendues, le système actuel de comparaison, les rôles du partenaire et les exclusions. Choisir explicitement si l’essai mesure l’extraction d’une réponse, la qualité du raisonnement, l’exécution réelle d’un solveur ou l’intégration du vérificateur. Ces tâches ne sont pas interchangeables.

Pour la première itération, retenir seulement la vérification d’une sortie structurée et de preuves fournies. Ne pas annoncer que l’agent a exécuté OpenFOAM à moins que cette exécution soit observée et enregistrée indépendamment.

**Livrables.** Fiche de cas d’usage; diagramme de flux des données; liste des acteurs et propriétaires; registre initial des risques; critères d’acceptation approuvés par le partenaire.

**Porte de sortie.** Le partenaire nomme un responsable technique et un expert métier, confirme par écrit les droits sur le cas et approuve le niveau de risque. Si le cas est confidentiel ou si son propriétaire n’est pas identifié, le pilote ne démarre pas.

## Phase 1 — provenance, droits et référence scientifique

**À réaliser.** Inventorier chaque fichier de la démonstration : code, données, cas OpenFOAM, rapports, journaux, dépendances, licences locales et origine. Conserver une fiche de provenance par artefact. La licence globale absente de Quantum-Hybrid-PINN doit être réglée avant redistribution des éléments repris dans SciProof; l’absence d’une licence ne doit pas être compensée par une attribution Git supposée suffisante.

Pour le benchmark laminaire, verrouiller les unités, conditions aux limites, longueur de mesure, références analytiques, tolérances et interprétation des résidus. Faire relire ces choix par un spécialiste CFD indépendant du scoreur. Consigner séparément les différences entre la build OpenFOAM relancée et celle de l’archive. Ne pas appeler les résultats une validation physique : le cas disponible ne comprend pas de comparaison expérimentale ni d’étude de convergence au maillage.

**Livrables.** Inventaire de droits; manifeste de cas avec version; références et tolérances documentées; calcul analytique indépendant; fiche des divergences de version; approbation écrite du propriétaire du cas.

**Porte de sortie.** Tous les artefacts du pilote sont autorisés, remplaçables par des matériaux propres si nécessaire, et leur provenance est lisible. Les références et critères sont approuvés avant de tester le modèle.

## Phase 2 — rendre le benchmark évaluable, pas simplement démontrable

**À réaliser.** Créer une version de tâche où le prompt contient les entrées nécessaires, mais pas le rapport narratif qui donne déjà les valeurs ou conclusions attendues. Garder les références et corrigés hors du répertoire visible par le modèle. Ajouter au moins un cas de développement et des cas de contrôle non montrés au modèle; si les droits ne permettent pas de cacher les cas, ne pas revendiquer une mesure de généralisation.

Versionner l’énoncé, le prompt, le schéma, le scoreur, les références, les fichiers de données et les conditions d’exécution. Pour chaque exécution de modèle, enregistrer le nom exact, le fournisseur, la date, le scaffold, les outils, les paramètres contrôlables, les budgets, la sortie brute et l’usage API disponible. Si un paramètre est imposé par le fournisseur ou non contrôlable, le signaler.

Le scoreur numérique doit être déterministe et testé sur des réponses correctes et fautives conçues séparément. Une revue humaine indépendante doit vérifier la qualité du cas et des critères. Pour les dimensions scientifiques qui n’ont pas de référence calculable, le rapport doit les déclarer hors score ou les soumettre à un protocole humain défini; ne pas les inventer par un juge LLM.

**Livrables.** Paquet de tâche v0.2; références gardées séparément; tests de scoring; protocole pré-enregistré; modèle de rapport avec métadonnées; note de revue experte.

**Porte de sortie.** Une réponse correcte, une erreur numérique, une erreur d’unité, une valeur manquante, un résultat non fini, une affirmation non étayée et une preuve absente produisent les statuts attendus. Deux relecteurs peuvent expliquer le score à partir du protocole sans se fier à une impression de plausibilité. Un essai unique reste étiqueté « démonstration », jamais « classement ».

## Phase 3 — durcir le CLI et son contrat de données

Le prototype est volontairement petit, mais plusieurs comportements doivent être définis avant un usage de pilote.

**Contrat de version.** Écrire un schéma formel versionné pour le manifeste, la réponse et le rapport. Valider les types, champs obligatoires, unités, identifiants uniques de règles, limites numériques, types de tolérance et chemins autorisés. Refuser un manifeste invalide plutôt que de l’interpréter partiellement. Documenter la compatibilité entre versions.

**Entrées strictes.** Rejeter les JSON non conformes, y compris les constantes non standard `NaN` et `Infinity`, les valeurs du mauvais type et les doublons de clés. Définir des limites de taille pour le manifeste, le résultat et chaque fichier. Un fichier manquant, tronqué ou illisible mène à `INCONCLUSIVE`, pas à une réussite implicite.

**Calcul et unités.** Le moteur actuel compare des nombres et applique des tolérances; il ne fait pas une analyse dimensionnelle générale. Pour le cas pilote, déclarer les unités avec chaque grandeur et vérifier les conversions dans un module testé. Distinguer une valeur reportée par le modèle d’une valeur dérivée indépendamment. Interdire toute tolérance implicite; chaque tolérance doit avoir une justification documentée.

**Empreintes et cohérence.** Calculer le hash des mêmes octets qui ont été analysés, afin que le contenu noté corresponde au contenu dont l’empreinte est rapportée. Le hash identifie un contenu; seul, il ne prouve ni son auteur ni son origine. Une attestation signée peut être envisagée plus tard, avec une chaîne de confiance définie.

**Chemins et fichiers.** Conserver l’interdiction de sortir du dossier de soumission et ajouter des tests de liens symboliques, de course entre validation et ouverture, de fichiers non réguliers, de fichiers volumineux et de changements pendant lecture. Ouvrir les fichiers depuis une racine contrôlée de manière à réduire les risques de traversée et de substitution. Ne jamais exécuter le contenu d’un fichier de preuve.

**Rapport.** Inclure la version du CLI, les versions du manifeste et du scoreur, l’identifiant du cas, les contrôles individuels, les hashes, les erreurs et les limites. Ne pas inclure de secrets ni de contenu confidentiel inutile dans les messages d’erreur. Séparer les métadonnées variables, comme l’heure d’exécution, du résultat déterministe afin de pouvoir comparer deux rapports.

**Livrables.** CLI empaquetable; schémas publiés; erreurs et codes de sortie documentés; tests de contrat, de limites et de sécurité; format de rapport versionné.

**Porte de sortie.** Une installation propre depuis un environnement neuf exécute la démo et les tests. Même entrée, même version de code et même manifeste produisent les mêmes résultats de contrôle. Les cas malformés ne sont jamais transformés en `PASS`.

## Phase 4 — reproductibilité logicielle et chaîne de livraison

**À réaliser.** Créer un paquet Python installable avec versions explicites, instructions courtes et commande stable. Pour la première version, garder la bibliothèque standard si elle suffit; toute dépendance ajoutée doit être justifiée, épinglée et inventoriée. Établir un petit pipeline CI qui exécute les tests sur les plateformes réellement ciblées par le partenaire. Ne pas prétendre prendre en charge une plateforme qui n’a pas été testée.

Ajouter un contrôle de style et une compilation des modules; exécuter les tests unitaires, d’intégration et de bout en bout sur fixtures synthétiques. Conserver les artefacts de test et la version de l’environnement. Préparer les versions de sortie avec tag, notes de version, somme de contrôle des archives et inventaire des dépendances. Traiter les vulnérabilités trouvées avant la remise au partenaire. Ces pratiques s’inscrivent dans l’esprit du NIST SSDF, qui recommande d’intégrer la sécurité au cycle de développement; le cadre n’est pas une certification du produit [1].

**Tests à compléter avant le pilote.**

- Chaque type de règle possède des tests positifs, négatifs, limites numériques et entrées malformées.
- Des tests couvrent absence de fichiers, JSON invalide, clés dupliquées, unités incohérentes, nombres non finis, limites dépassées et permissions insuffisantes.
- Des tests sécurité couvrent traversal, symlink, course de fichier et sortie du rapport dans un emplacement inattendu.
- Des tests d’intégration évaluent le paquet réel installé, pas seulement les modules importés depuis le répertoire de développement.
- Un test de reproduction rejoue le même paquet, sur le même cas et la même configuration, et compare les résultats métier sans confondre métadonnées horaires et sorties numériques.

**Porte de sortie.** Pipeline vert sur les environnements convenus; archive et empreintes vérifiables; instructions suivies par une personne qui n’a pas développé l’outil; aucun défaut critique ou élevé connu non accepté par écrit.

## Phase 5 — sécurité, données et exploitation du pilote

La première version ne doit pas recevoir de données confidentielles, même si le programme tourne localement. Le périmètre de données doit être approuvé par le partenaire, et les fichiers doivent être conservés dans son environnement ou remis sous forme désensibilisée. Si un runner appelle un fournisseur externe, le contenu envoyé, le fournisseur, la rétention éventuelle et les paramètres doivent être convenus avant l’appel.

**Mesures minimales pour le pilote local.** Utiliser un compte non privilégié; lire uniquement le dossier de soumission prévu; écrire le rapport dans un répertoire séparé; ne faire aucun appel réseau depuis le vérificateur; ne stocker aucune clé API; documenter les fichiers consommés et produits; prévoir comment supprimer les données et les rapports; consigner la version et les incidents. L’outil actuel ne gère ni comptes ni authentification et n’en a pas besoin pour ce mode local.

**Ne pas lancer de code agentique dans le premier pilote.** Un conteneur Docker seul ne doit pas être présenté comme une garantie d’isolation. Le NIST SP 800-190 décrit plusieurs surfaces de risque des images, runtimes et écosystèmes de conteneurs [2]. Si l’exécution de code devient une exigence, la traiter comme un chantier séparé avec analyse de menace, environnement éphémère réellement isolé, réseau désactivé par défaut, ressources limitées, volumes en lecture seule, images et dépendances identifiées, journaux contrôlés, tests d’évasion et validation de sécurité indépendante.

**Aucune interface multi-utilisateur pendant le pilote local.** Si un service hébergé est ultérieurement justifié, concevoir alors l’authentification, l’autorisation, la récupération de compte, la séparation des locataires, la gestion des secrets, la rétention, les sauvegardes et les audits comme un projet distinct. Tester explicitement inscription, connexion, déconnexion, expiration/révocation de session, refus d’accès entre comptes et récupération avant de confier des données client. Il n’existe pas aujourd’hui de backend ou de mécanisme d’authentification SciProof à déclarer opérationnel.

La gouvernance du risque IA doit préciser les usages prévus, les usages exclus, les conséquences d’erreur et la responsabilité de revue. Le NIST AI RMF peut structurer cette réflexion, mais son usage est volontaire et ne vaut pas approbation réglementaire [3].

**Livrables.** Modèle de menace proportionné au périmètre; fiche de données; consignes d’installation et de suppression; runbook incident; paramètres de sécurité vérifiés; approbation du partenaire.

**Porte de sortie.** Aucun code non fiable n’est exécuté; aucun secret ou donnée sensible non autorisée n’est chargé; le partenaire peut installer, exécuter et supprimer le pilote dans son environnement de test.

## Phase 6 — répétition à blanc chez le partenaire

Avant le pilote, faire une répétition dans l’environnement convenu avec un cas public ou synthétique. Une personne du partenaire, qui n’a pas modifié le code, suit le guide depuis zéro et examine le rapport. Tester volontairement un résultat correct, un résultat erroné, une pièce absente et un résultat ambigu.

Mesurer ce qui peut être observé sans supposition : durée d’installation, temps jusqu’au premier rapport, nombre d’étapes manuelles, contrôles indécidables, erreurs du CLI, effort de correction du partenaire et reproductibilité sur une seconde exécution. Les seuils d’acceptation doivent être fixés avec le partenaire avant l’essai; cette feuille de route ne fabrique ni cible de précision universelle ni économie supposée.

**Porte de sortie.** Le partenaire peut interpréter `PASS`, `FAIL` et `INCONCLUSIVE`; les limites sont comprises; les résultats correspondent au protocole; aucun défaut bloquant ne reste ouvert. Sinon, corriger et refaire la répétition ou réduire le périmètre.

## Phase 7 — pilote limité et décision de suite

Le pilote commence sur un seul cas autorisé et non sensible, sans contrôle d’installation physique. Le partenaire approuve l’énoncé, les références, les unités, les tolérances et les seuils avant l’évaluation. Chaque rapport conserve le cas, les versions, les empreintes et les résultats par règle.

La revue finale compare le harnais au processus actuel du partenaire : ce qu’il a détecté, ce qu’il n’a pas pu juger, les faux positifs et faux négatifs observés, l’effort humain restant et l’acceptation de réutiliser l’outil sur un second cas. Le succès du pilote est une décision du partenaire fondée sur des critères convenus, pas le nombre de checks au statut `PASS`.

**Poursuivre** si le workflow est réel, les critères sont utiles, l’installation reste raisonnable pour le partenaire et un responsable accepte un deuxième essai. **Revoir le produit** si l’outil fonctionne mais que l’équipe préfère son cadre d’évaluation actuel ou exige une intégration ciblée. **Arrêter ou repositionner** si aucun problème récurrent, aucune voie de données licite ou aucun propriétaire métier n’est confirmé.

## Critère de préparation au pilote

SciProof ne peut être qualifié de **prêt pour un pilote local limité** que lorsque les conditions suivantes sont simultanément satisfaites :

- Le cas, le propriétaire des données et les droits de chaque artefact sont identifiés.
- Un expert du domaine approuve les références, unités, tolérances et limites du résultat.
- Le benchmark ne révèle pas la réponse dans le prompt et décrit clairement ce qu’il mesure.
- Le scoreur est testé sur cas corrects, erronés, incomplets, limites et malformés.
- Les octets analysés sont ceux dont l’empreinte est rapportée, et les chemins ne permettent pas de lire hors du périmètre.
- L’installation et la répétition sont réussies dans l’environnement partenaire convenu.
- La sécurité et la conservation des données sont documentées; aucune exécution de code non fiable n’est requise.
- L’utilisateur sait que `PASS` n’est ni validation expérimentale ni certification, et qu’une revue humaine demeure nécessaire.
- Les critères d’acceptation, les limites et la procédure d’arrêt sont écrits avant le début.

Si une condition manque, le statut honnête est **pas encore prêt** ou **pilote exploratoire sans données sensibles**, selon le risque; ne pas rebaptiser une démonstration en déploiement industriel.

## Références

[1]: https://csrc.nist.gov/pubs/sp/800/218/final "NIST SP 800-218, Secure Software Development Framework Version 1.1"
[2]: https://csrc.nist.gov/pubs/sp/800/190/final "NIST SP 800-190, Application Container Security Guide"
[3]: https://www.nist.gov/itl/ai-risk-management-framework "NIST AI Risk Management Framework"
