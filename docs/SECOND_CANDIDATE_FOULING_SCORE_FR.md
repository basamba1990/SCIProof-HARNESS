# Deuxième candidat industriel : dépistage du fouling d’échangeurs

## Problème candidat

Un assistant d’analyse pourrait signaler une dégradation compatible avec un dépôt ou colmatage dans un échangeur à partir de l’évolution des pertes de charge, du débit et des températures. Il devrait expliquer les éléments qui motivent l’alerte et proposer une revue par un spécialiste. Le prototype n’agirait pas sur les vannes, les pompes ni sur la conduite du procédé.

Ce candidat est lié à la mécanique des fluides parce que les dépôts modifient la résistance hydraulique, la perte de charge et les performances thermiques. Une étude publiée a estimé les taux de fouling sur un échangeur de raffinerie à partir des mesures de pression, puis comparé les résultats aux températures sur une période de quatre ans [1]. Cette étude établit une plausibilité technique, pas l’existence d’un client, d’un besoin payé ou de données accessibles à Samba. Une ancienne notice DOE décrit aussi des pertes d’énergie, de maintenance et de production, mais ses ordres de grandeur reposent sur les industries américaines en 1982 et une publication de 1988; ils ne sont pas une estimation actuelle ni un coût client utilisable [2].

## Application stricte de la grille

La grille de présélection exige une preuve issue de l’opérateur; toute note non appuyée par cette preuve vaut zéro jusqu’à vérification. Aucune entreprise, aucun responsable d’exploitation et aucun jeu de données client n’ont été fournis. Le score d’éligibilité est donc **0/100 à ce stade**, non parce que le problème est nécessairement sans valeur, mais parce que le cas industriel propre à l’utilisateur n’a pas encore été démontré.

| Critère | Score | État de preuve pour ce candidat |
|---|---:|---|
| A. Coût de référence démontré | 0/20 | Aucun historique de temps, coût de nettoyage, énergie perdue, incident ou rework communiqué par un opérateur. Les estimations historiques de la littérature ne remplacent pas un coût de site. |
| B. Fréquence et volume | 0/15 | Aucun taux d’alertes, nombre d’échangeurs ou fréquence d’analyse provenant d’une installation n’est documenté. |
| C. Critère de réussite vérifiable | 0/15 | Aucun expert métier n’a convenu d’un seuil, d’une référence, d’une tolérance ou d’une étiquette de diagnostic pour un pilote. Des mesures physiques peuvent être vérifiées en principe, mais le critère local n’est pas figé. |
| D. Entrées et environnement accessibles | 0/10 | La littérature décrit des mesures de pression et de température, mais Samba n’a ni autorisation, ni données d’essai du propriétaire, ni environnement de test identifié. |
| E. Répétabilité | 0/10 | Aucun corpus de cas, de formats ou d’issues confirmées par un opérateur n’est disponible pour séparer entraînement, développement et test aveugle. |
| F. Faisabilité agentique | 0/10 | La fonction d’assistance est plausible, mais aucun essai avec un agent, un modèle, des outils, des permissions limitées et une baseline humaine n’a été effectué pour cette tâche. |
| G. Coût d’erreur et filet de sécurité | 0/10 | La revue humaine est proposée comme conception, mais aucun responsable procédé n’a fixé la gravité des faux négatifs/faux positifs, les règles d’escalade ou le mécanisme d’arrêt. |
| H. Intégration et droits | 0/10 | Aucun sponsor métier/IT, propriétaire des données, système source, autorisation ou voie d’intégration n’est identifié. |
| **Total d’éligibilité actuel** | **0/100** | **Ne pas construire le POC sur la base de la seule plausibilité technique.** |

## Prochaine vérification qui peut changer le score

Interroger un opérateur d’échangeurs ou un ingénieur procédés et demander un cas réel, des données d’historique autorisées, la fréquence des alertes, le coût associé et les règles de diagnostic déjà utilisées. La première démo devrait travailler hors ligne sur des données désensibilisées, comparer son triage à l’analyse d’un spécialiste, et produire une recommandation réversible sans commande du procédé. L’acceptation devrait être définie avant le test, par exemple sur le rappel des événements confirmés, le taux de fausses alertes, le délai de triage et le pourcentage d’alertes que l’expert doit corriger.

## Références

[1] [Diaz-Bejarano et al., Organic and Inorganic Fouling in Heat Exchangers: Industrial Case Study Analysis of Fouling Rate](https://pubs.acs.org/doi/abs/10.1021/acs.iecr.8b04343), _Industrial & Engineering Chemistry Research_, 2019, 58(1), 228–246. L’étude décrit un cas industriel de raffinerie sur quatre ans; elle ne démontre pas un accès aux données de Samba.

[2] [OSTI/DOE, The cost of heat exchanger fouling in the US industries](https://www.osti.gov/biblio/6574086), conférence de 1988 utilisant des informations de 1982. À utiliser uniquement comme contexte historique.
