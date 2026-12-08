# SciProof Evidence Harness — kit de pilote v2

**Version :** 2.0 de cadrage, 6 décembre 2026  
**Statut réel :** prototype local; pas un produit industriel validé.  
**Périmètre proposé :** pilote d’évaluation hors production sur un cas public, synthétique ou autorisé.

## 1. Décision produit

**SciProof Evidence Harness** est un outil local d’évaluation de sorties structurées d’agents en calcul scientifique. Il compare un résultat et des artefacts fournis à un manifeste explicite de références, unités, tolérances et règles. Le rapport classe chaque vérification `PASS`, `FAIL` ou `INCONCLUSIVE`.

Le pilote vise à vérifier si ce rapport et ces règles réutilisables s’intègrent utilement au workflow d’une équipe d’évaluation IA, de calcul scientifique ou de CFD. Ce besoin reste une hypothèse commerciale à confirmer avec un opérateur.

**Promesse autorisée :** « SciProof rend visibles les contrôles déclarés qui passent, échouent ou ne peuvent pas être conclus pour les fichiers examinés. »

**Promesses interdites :** certification scientifique; validation générale de la CFD; preuve d’authenticité des journaux par hash seul; garantie “zéro hallucination”; économies, clients, partenaires, conformité ou performance non mesurés.

La tendance qui motive l’idée est l’évaluation d’agents sur des tâches scientifiques et d’ingénierie avec résultats observables et cas tenus à l’écart. Mercor décrit OWE-Bench comme un benchmark de 26 tâches réparties sur quatre domaines, avec vérification sur cas non vus et plusieurs essais par modèle. MLCommons Science maintient une collection structurée de benchmarks scientifiques. Ces initiatives prouvent que le domaine existe; elles ne prouvent pas une demande d’achat pour SciProof [1] [2].

## 2. Ce qui existe aujourd’hui

Le prototype Python local comprend un CLI, un manifeste JSON, des vérifications numériques simples, une vérification de marqueurs dans les fichiers, des empreintes SHA-256 et les statuts `PASS`, `FAIL`, `INCONCLUSIVE`. Il ne lance ni OpenFOAM, ni code fourni par un agent. Il n’a pas de comptes utilisateurs, d’API hébergée, de base de données ou de tableau de bord.

La suite du dépôt compte 31 tests `unittest` réussis sous Python 3.12.3. Le paquet externe réduit fournit 27 tests ciblés, sans les fixtures CFD. Ces résultats ne constituent ni un audit de sécurité, ni une couverture exhaustive.

La démo CFD reprend une conduite laminaire OpenFOAM v2512 archivée. Une relance du cas a reproduit la perte de pression et les autres mesures à l’arrondi près. La build v2512 relancée diffère de celle de l’exécution archivée. Il n’y a qu’un seul maillage et aucune comparaison expérimentale. Cette preuve concerne ce cas seulement; elle n’est pas une validation générale de la CFD.

Deux modèles réels ont répondu une fois chacun à une tâche structurée et obtenu 100/100 au scoreur déterministe. La tâche n’était pas aveugle : le rapport fourni révélait déjà plusieurs résultats attendus. Ce résultat ne mesure donc ni la performance générale des modèles en CFD, ni leur capacité à exécuter un solveur. Les traces sont décrites dans le [rapport d’évaluation CFD](RESULTATS_CFD_2026-12-05_FR.md) et conservées dans l’[archive du pilote modèle](../benchmark/cfd_laminar_v2/evaluations/2026-12-05-model-pilot-bundle.tar.gz).

Le dépôt Quantum-Hybrid-PINN ne déclare pas de licence globale dans l’audit local. Les droits sur chaque artefact repris doivent être clarifiés avant redistribution ou usage commercial. Le pilote LH2 diphasique de ce dépôt est explicitement `INCONCLUSIVE`; il ne fait pas partie du périmètre de démonstration.

## 3. Architecture du premier pilote

```text
Agent exécuté par l’équipe partenaire
        │ réponse JSON + artefacts autorisés
        ▼
Dossier local de soumission
        │ manifeste versionné + fichiers
        ▼
CLI SciProof — règles déterministes
        │ PASS / FAIL / INCONCLUSIVE + hashes
        ▼
Rapport JSON + revue humaine
```

Le partenaire garde son modèle, ses clés et ses données dans son environnement. SciProof reçoit seulement l’export autorisé nécessaire à l’évaluation. Le vérificateur ne fait pas d’appel réseau et ne lance pas de code fourni.

Une intégration à une API de modèle ou un environnement d’exécution isolé serait un projet ultérieur distinct. Ne pas ajouter de tableau de bord, SaaS multi-tenant, base de données ou exécuteur de code au pilote minimal sans exigence réelle d’un partenaire et revue de sécurité.

## 4. Démonstration reproductible actuelle

Depuis la racine `/home/ubuntu/SciProof-Harness`, les commandes documentées sont :

```bash
PYTHONPATH=src python3 -m sciproof.cli verify \
  --manifest config/manifest.json \
  --submission demo/submission \
  --output /tmp/sciproof-report.json

PYTHONPATH=src python3 -m unittest discover -s tests -p 'test*.py' -v
```

La première commande vérifie la soumission archivée selon les règles du manifeste. La seconde exécute les 31 tests actuels du dépôt. Pour les résultats de modèles et les traces OpenFOAM, consulter les liens du rapport CFD. Les commandes ci-dessus vérifient le prototype; elles ne transforment pas la démo en produit certifié.

## 5. Travaux bloquants avant un pilote partenaire

Les tâches suivantes ne sont **pas** déclarées terminées.

1. **Droits et provenance.** Faire l’inventaire des codes, rapports, journaux, données et dépendances. Obtenir l’autorisation de chaque propriétaire ou remplacer l’artefact. Définir séparément la licence du nouveau code SciProof.
2. **Cas scientifique.** Faire approuver par un spécialiste indépendant l’énoncé, les unités, les références, les tolérances, la longueur de mesure et les limites. Maintenir la distinction entre résultat analytique, sortie CFD et comparaison expérimentale.
3. **Benchmark aveugle.** Retirer du prompt toute réponse ou interprétation qui la révèle. Conserver les références hors des fichiers transmis au modèle. Ajouter des variantes non visibles lors de la résolution et fixer avant l’essai les modèles, outils, budgets, paramètres disponibles et répétitions.
4. **Contrat de données.** Versionner les schémas du manifeste, de la réponse et du rapport. Valider les types, identifiants, unités, tolérances et champs obligatoires. Rejeter les nombres non finis et les JSON ambigus; limiter la taille des entrées.
5. **Intégrité du rapport.** Hasher exactement les octets utilisés pour les contrôles. Un hash n’atteste pas à lui seul l’auteur, la chaîne de garde ni l’authenticité des fichiers.
6. **Sécurité des chemins.** Tester au-delà du chemin `../` déjà couvert : liens symboliques, fichiers non réguliers, courses entre validation et ouverture, fichiers volumineux et permissions. Ne jamais exécuter le contenu des artefacts.
7. **Packaging et CI.** Fournir une installation propre et versionnée, une commande stable, des tests automatisés sur l’environnement réellement convenu et une archive avec somme de contrôle. Les plateformes non testées ne doivent pas être annoncées comme compatibles.
8. **Répétition utilisateur.** Faire installer et lancer l’outil par une personne du partenaire qui n’a pas écrit le code. Tester un cas correct, un cas fautif, un cas incomplet et un cas ambigu.
9. **Protocole de données.** Pour la première version, exclure données confidentielles, données personnelles, identifiants de production et secrets. Si un appel à un fournisseur de modèle est ajouté, convenir du contenu envoyé et de ses conditions de traitement avant l’essai.
10. **Revue humaine.** Un expert du domaine approuve les critères scientifiques et examine les résultats indécidables. Aucun statut automatique ne remplace son approbation.

Le plan détaillé de travaux, dépendances et portes de sortie figure dans la [feuille de route technique vers un pilote](TECHNICAL_ROADMAP_PILOT_FR.md). Les pratiques de développement sécurisé peuvent s’appuyer sur le NIST SSDF; l’exécution future en conteneurs exige une analyse distincte des risques plutôt que l’hypothèse qu’un conteneur est, à lui seul, une frontière suffisante [3] [4].

## 6. Définition du pilote autorisé

**Un seul cas**, public, synthétique ou autorisé par écrit. Le partenaire approuve l’énoncé, les données, les références, les unités, les seuils et les artefacts acceptés. SciProof fournit un manifeste, jusqu’à dix contrôles déclarés, un rapport local, les résultats par règle et une restitution technique.

Le premier pilote n’exécute pas de code partenaire et ne commande aucun équipement. Il ne reçoit ni secret ni donnée sensible. Il ne produit ni certification, ni recommandation opérationnelle.

Avant le début, consigner le responsable technique, l’expert métier, le propriétaire des données, les droits d’usage, la conservation et suppression des fichiers, les critères de réussite, les limites et la procédure d’arrêt. Ces conditions sont des prérequis; elles ne sont pas présumées acceptées.

### Critères d’acceptation à convenir avant l’essai

- La personne du partenaire installe et exécute le CLI en suivant le guide, sans assistance importante.
- Le même cas et la même version produisent les mêmes résultats de contrôle.
- Un résultat incorrect ne passe pas silencieusement; une preuve manquante devient `INCONCLUSIVE`.
- Le partenaire comprend ce que signifie chaque statut et ce que le rapport ne prouve pas.
- Les erreurs détectées, erreurs non détectées, résultats indécidables et temps d’intégration sont consignés.
- Le partenaire confirme ou rejette explicitement l’usage du rapport dans son workflow.

Les seuils numériques de réussite doivent être définis par le partenaire avant le test, selon son cas. Ne pas annoncer un ROI, une précision ou un tarif sans mesure et accord.

## 7. Conditions de refus ou d’arrêt

Ne pas lancer ou arrêter le pilote si les droits sur le cas ou les journaux sont inconnus; si les données sensibles arrivent sans accord; si le partenaire demande une certification ou une validation physique générale; si le résultat serait utilisé pour une décision d’exploitation ou de sécurité; si une exécution de code non fiable est attendue; ou si aucun responsable métier n’accepte les critères.

Le NIST AI RMF peut servir de référence volontaire pour réfléchir aux usages prévus, aux risques et aux contrôles. Il ne certifie pas SciProof ni le système évalué [5].

## 8. Message de contact

> Bonjour [Prénom], je développe SciProof, un outil local qui vérifie des sorties JSON d’agents scientifiques selon des règles, références et preuves déclarées. Ma démonstration actuelle porte sur un cas OpenFOAM laminaire archivé; elle vérifie les fichiers et les contrôles définis, mais ne relance pas le solveur et ne valide pas la CFD en général. Je cherche à comprendre votre workflow actuel d’évaluation et à tester, si le cas et les droits le permettent, un seul exemple non sensible. Seriez-vous disponible pour un échange de 20 minutes ? Je peux envoyer le protocole et les limites avant l’échange.

Ne pas présenter une organisation contactée comme cliente, partenaire ou intéressée sans confirmation explicite.

## 9. Décision à la fin du pilote

**Poursuivre** si un problème récurrent est documenté, si le partenaire accepte les critères, si l’installation et le rapport s’intègrent réellement et si les droits sont établis. **Réduire ou adapter** si l’outil fonctionne mais que l’intégration ou le format n’est pas utile. **Arrêter ou repositionner** si aucune douleur, aucun responsable, aucun cas autorisé ou aucune volonté de réutilisation n’est confirmé.

La sortie de ce kit est un plan et un périmètre de pilote. Le statut logiciel reste **prototype** tant que les travaux bloquants, répétition partenaire et critères d’acceptation ne sont pas satisfaits.

## Références

[1]: https://www.mercor.com/blog/introducing-owe-bench/ "Mercor, Introducing OWE-Bench for Long-Horizon Engineering Projects"
[2]: https://mlcommons-science.github.io/benchmark/ "MLCommons Science Working Group AI Benchmarks Collection"
[3]: https://csrc.nist.gov/pubs/sp/800/218/final "NIST SP 800-218, Secure Software Development Framework Version 1.1"
[4]: https://csrc.nist.gov/pubs/sp/800/190/final "NIST SP 800-190, Application Container Security Guide"
[5]: https://www.nist.gov/itl/ai-risk-management-framework "NIST AI Risk Management Framework"
