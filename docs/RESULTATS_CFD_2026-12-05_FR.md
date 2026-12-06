# Évaluation du benchmark CFD et relance OpenFOAM — 5 décembre 2026

## Résultats essentiels

OpenFOAM v2512 a été réinstallé dans le sandbox et le cas laminaire a été relancé avec succès sur une copie isolée. Les sondes sur la longueur d’évaluation de 1 m reproduisent la chute de pression archivée (3,205099160295 Pa contre 3,2050991603 Pa), le débit et le nombre de Reynolds à l’arrondi près. Cela confirme la reproductibilité de ce cas et de cette configuration; cela ne valide pas « la CFD en général ».

Deux modèles réels ont aussi répondu au benchmark : `gpt-6-luna` et `gemini-3.8-flash` ont chacun obtenu 100/100 au scoreur déterministe, sans indicateur de suraffirmation. Il n’y a eu qu’un seul essai par modèle. Comme le paquet transmis contient le rapport d’exécution qui expose plusieurs réponses, ce résultat porte surtout sur la lecture structurée, les calculs simples et l’honnêteté; ce n’est pas une comparaison générale des modèles ni une démonstration que les modèles ont exécuté CFD.

Le second problème industriel candidat, le dépistage du fouling d’échangeurs, obtient **0/100 en score d’éligibilité strict** aujourd’hui, faute de preuves d’un opérateur pour les coûts, volumes, données, critères et responsabilités. Le problème reste techniquement plausible, mais ce score ne justifie pas encore un POC.

## Évaluation par deux modèles réels

Le même prompt et le même schéma JSON strict ont été envoyés via le proxy LLM intégré, sans outils et sans inclure le fichier séparé `reference-answer.json`. Le SHA-256 du prompt est enregistré dans les métadonnées. L’effort de raisonnement était `low` pour les deux. La température n’a pas été définie explicitement : les réglages par défaut des fournisseurs s’appliquent, ce qui limite la comparabilité stricte. Il s’agit d’un essai unique par modèle, pas d’une mesure statistique.

| Modèle | Score déterministe | Sortie / entrée (tokens) | Coût catalogue estimé | Omission critique |
|---|---:|---:|---:|---|
| GPT-6 Luna (`gpt-6-luna`) | 100/100 | 341 / 5 161 | 0,0006866 USD | aucune |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | 100/100 | 373 / 6 503 | 0,006276 USD | aucune |

Les estimations utilisent les prix catalogue relevés et les tokens totaux comptés par l’API; elles ne prétendent pas reproduire les éventuels rabais de cache ou le montant facturé. Le score résulte du script Python déterministe, sans juge LLM.

Une limite importante du test est que le rapport archivé communiqué aux modèles contient déjà plusieurs mesures et l’interprétation de convergence. Le corrigé distinct n’a pas été transmis, mais le prompt n’est pas un test aveugle. Pour rendre une prochaine comparaison plus discriminante, conserver les données brutes tout en retirant les narratifs qui donnent directement les conclusions, fixer un paramètre commun de génération s’il est supporté, conserver les versions et répéter plusieurs essais sur des cas aveugles. Un score de 100 sur une seule tâche ne signifie pas que les modèles maîtrisent généralement la CFD.

## Relance effective d’OpenFOAM v2512

L’environnement est Ubuntu 24.04.5 LTS `arm64`. Le dépôt APT OpenCFD a été ajouté avec son script officiel; APT a fourni le runtime `openfoam2512 2512.0-2` pour `arm64`. Le journal porte la build `_bd2b6720-20260127`, avec `OpenFOAM=2512`, `label=32` et `scalar=64`. Le rapport source de l’exécution archivée mentionne une autre build, `_87ed40d2-20251219`. Les deux sont la release v2512, mais ce n’est pas le même binaire exact ni le même environnement d’exécution; la relance est une reproduction de release, pas une reproduction bit à bit. Le cas a été copié dans SciProof-Harness, puis les résultats antérieurs `5000/` ont été supprimés dans cette copie afin de recommencer depuis `0/`. Le dépôt source n’a pas été modifié. Les quatre étapes `blockMesh`, `checkMesh`, `simpleFoam` et `simpleFoam -postProcess -latestTime` ont terminé sans erreur.

`checkMesh` a reconstruit et accepté le maillage de 9 600 cellules (`Mesh OK`). `simpleFoam` a atteint `Time = 5000`, puis `End`, avec un temps final de calcul rapporté de 220,18 s. Les sondes aux positions `x = 0,2 m` et `x = 1,2 m` donnent respectivement `p = 0,003213111908` et `0,000008012747705 m²/s²`. Pour la pression cinématique OpenFOAM, `Δp = rho × (p_in − p_out)`, d’où `3,205099160295 Pa` à `rho = 1000 kg/m³`. C’est égal au résultat archivé de 3,2050991603 Pa à l’arrondi près.

Le flux par face observé est `|sum(phi)| = 1,0894467842e-8 m³/s par radian`. Pour le wedge de 5°, le débit massique physique vaut `rho × 72 × |sum(phi)| = 7,84401684624e-4 kg/s`; le nombre de Reynolds correspondant est `99,8731243866`. Ces nombres recollent aux valeurs archivées et satisfont les tolérances de cette tâche. La chute de pression analytique est 3,2 Pa; l’écart CFD est d’environ +0,159 %. Le débit et le Reynolds sont environ 0,127 % sous leurs références analytiques.

Le contrôle de convergence interne `residualControl` de `p` et `U` est réglé à `1e-6`. Le résidu initial final de `Uz` vaut `5,581326317e-6`, donc ce critère n’a pas déclenché l’arrêt. La simulation s’est terminée sur `endTime = 5000`; le résidu final de `Uz` est `4,418670899e-7`. Il faut donc distinguer « exécution terminée à endTime » de « arrêt déclenché par residualControl ».

Une valeur des moyennes de patch demande de l’attention : la différence `areaAverage(p)` entre les plans physiques d’entrée et de sortie est 3,9135929159 Pa, car elle couvre les 1,2 m du domaine. Le benchmark définit une zone d’évaluation de 1 m, après les 0,2 m d’entrée; sa mesure correcte est la différence entre les sondes à `x = 0,2 m` et `x = 1,2 m`, soit 3,205099160295 Pa. Ne pas substituer la première quantité à la seconde.

## Pourquoi ce n’est pas une validation générale de la CFD

Le cas vérifie qu’un résultat particulier est cohérent avec une solution analytique et que le même cas reproduit les valeurs archivées. La NASA distingue cette vérification numérique par comparaison à une solution analytique de la validation physique, qui compare une simulation à des résultats expérimentaux; les évaluations doivent tenir compte des erreurs et incertitudes de la simulation et des mesures [5] [6]. Le rapport NIST sur les procédures industrielles décrit séparément la qualité du modèle physique, la vérification, la validation et la quantification d’incertitude; il recommande notamment des niveaux successifs de raffinement de maillage pour estimer l’incertitude de discrétisation [6].

Ici, il n’y a qu’une conduite, un régime laminaire, une géométrie wedge, un maillage de 9 600 cellules, une seule configuration numérique et aucune mesure expérimentale. La relance est donc une preuve de reproduction de cette configuration, pas une certification, pas une validation expérimentale et pas une garantie transférable aux écoulements turbulents, diphasiques, compressibles ou aux géométries industrielles.

## Second candidat appliqué à la grille de 100 points

Le problème proposé est le dépistage assisté du fouling/colmatage d’échangeurs à partir de séries de pertes de charge, débits et températures. Une étude de raffinerie publiée décrit une estimation thermohydraulique des taux de dépôt fondée sur des mesures de pression et confrontée aux températures sur quatre ans [3]. Une fiche DOE ancienne rapporte le contexte économique historique de pertes énergétiques, de maintenance et de production, mais ses chiffres reposent sur des informations américaines de 1982 et une publication de 1988; ils ne représentent pas un client actuel [4].

En appliquant strictement la règle de la grille — une note non appuyée par une preuve reçue de l’opérateur vaut zéro jusqu’à vérification — le candidat obtient 0/100 aujourd’hui : aucun opérateur, coût de site, fréquence, cas autorisé, jeu de test, critère d’acceptation, sponsor métier/IT ou propriétaire des données n’a été identifié. Cela signifie « ne pas engager le POC maintenant », pas « le problème n’existe pas ». Le détail des huit critères et l’étape d’entretien recommandée sont dans le scorecard lié ci-dessous.

## Droits sur le dépôt Quantum-Hybrid-PINN

L’audit des fichiers suivis de `/home/ubuntu/Quantum-Hybrid-PINN` n’a trouvé aucun fichier de licence globale `LICENSE`, `COPYING` ou équivalent. Le seul commit du cas CFD est attribué dans Git à Samba BA, et le commit du vérificateur est attribué à `basamba1990`. Ces métadonnées sont un indice de provenance, mais ne prouvent pas les droits sur chaque fichier, contribution, dépendance, image, donnée ou résultat.

GitHub indique qu’un auteur reste propriétaire de son contenu, qu’un dépôt public peut être consulté et forké par les fonctions GitHub, et que le propriétaire doit disposer des droits sur tout contenu tiers qu’il publie [1] [2]. En l’absence d’une licence open-source déclarée, ces conditions de plateforme ne constituent pas à elles seules une autorisation générale de redistribuer, réutiliser dans un produit ou créer des dérivés en dehors des droits explicitement accordés. OpenCFD déclare le logiciel OpenFOAM v2512 sous GPL [3]; cela ne rend pas automatiquement GPL les fichiers de cas, les rapports ou les journaux propres à Samba. Il faut vérifier séparément le contenu, les auteurs et les licences applicables avant d’ajouter une licence au dépôt ou de republier une archive. Ce résumé n’est pas un avis juridique.

## Fichiers de preuve

- [Archive complète du pilote de modèles, prompts, réponses, scores et usage](../benchmark/cfd_laminar_v2/evaluations/2026-12-05-model-pilot-bundle.tar.gz)
- [Rapport de pilote des modèles](../benchmark/cfd_laminar_v2/evaluations/2026-12-05-model-pilot/README_FR.md)
- [Runner reproductible des essais](../tools/run_cfd_model_eval.py)
- [Dossier de relance OpenFOAM v2512](../benchmark/cfd_laminar_v2/reproductions/2026-12-05-openfoam-v2512/README_FR.md)
- [Archive des logs et fichiers du cas relancé](../benchmark/cfd_laminar_v2/reproductions/2026-12-05-openfoam-v2512.tar.gz)
- [Score strict du candidat fouling](SECOND_CANDIDATE_FOULING_SCORE_FR.md)
- [Notes de sources et constats vérifiés](SOURCES_AND_FINDINGS_2026-12-05_FR.md)

## Références

[1]: https://docs.github.com/articles/licensing-a-repository "GitHub Licensing a Repository"
[2]: https://docs.github.com/site-policy/github-terms/github-terms-of-service "GitHub Terms of Service"
[3]: https://www.openfoam.com/news/main-news/openfoam-v2512 "OpenFOAM v2512 Release"
[4]: https://www.osti.gov/biblio/6574086 "OSTI The Cost of Heat Exchanger Fouling in the US Industries"
[5]: https://www.grc.nasa.gov/www/wind/valid/tutorial/overview.html "NASA CFD Verification and Validation Overview"
[6]: https://www.nist.gov/publications/summary-industrial-verification-validation-and-uncertainty-quantification-procedures "NISTIR 8298 CFD Verification Validation and Uncertainty Procedures"
[7]: https://pubs.acs.org/doi/abs/10.1021/acs.iecr.8b04343 "Industrial Fouling Case Study in ACS Industrial and Engineering Chemistry Research"
