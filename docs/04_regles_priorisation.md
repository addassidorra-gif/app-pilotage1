# Règles de priorisation

## Principe

La priorisation repose sur un score de criticité sur 100. Le score agrège les dimensions qui comptent le plus dans un cockpit de pilotage client : urgence, retard, RMA, collaboration et transport.

## Pondération recommandée

- ESCAL : 35 %
- Retard : 25 %
- RMA : 15 %
- COLLAB faible : 10 %
- Transport critique : 10 %
- Client stratégique : 5 %

## Classes de priorité

- 75 à 100 : Critique
- 50 à 74 : Haute
- 30 à 49 : Moyenne
- 0 à 29 : Basse

## Règles métier actionnables

| ID | Condition | Action recommandée | Propriétaire | Délai cible |
| --- | --- | --- | --- | --- |
| R01 | ESCAL = P1 et statut non clos | Priorité immédiate | Chargé d'affaires | 0 h |
| R02 | Retard_jours >= 10 | Contacter Production | Chargé d'affaires | 2 h |
| R03 | Retard_jours entre 5 et 9 | Relancer Planification | Chargé d'affaires | 4 h |
| R04 | RMA = Ouverte | Suivi Qualité | Qualité | 8 h |
| R05 | COLLAB_pct < 60 et date promise > date demandée | Négociation client | Chargé d'affaires | 24 h |
| R06 | Transport = Flash et statut = Ouvert | Vérifier expédition | Logistique | 2 h |
| R07 | ESCAL = P3 et retard_jours = 0 | Surveillance standard | Chargé d'affaires | 48 h |
| R08 | Passage direct P3 vers P1 dans FACT_Events | Régulariser le canal d'escalade | Chargé d'affaires | 0 h |
| R09 | Date promise dépassée et Date réelle vide | Ouvrir action de rattrapage | Production | 1 h |
| R10 | Quantité >= 500 et retard_jours > 0 | Sécuriser capacité | Planification | 4 h |
| R11 | Programme = Falcon 10X et RMA = Ouverte | Alignement client-Qualité | Qualité | 8 h |
| R12 | Client stratégique et ESCAL = P2 | Revue hebdomadaire | Chargé d'affaires | 24 h |
| R13 | Statut = Clos et retard_jours = 0 | Clôture administrative | ADV | 24 h |
| R14 | Statut = En retard et cause du retard = Transport | Transport flash | Logistique | 2 h |
| R15 | COLLAB_pct >= 85 et retard_jours > 0 | Confirmer nouvelle promesse | Chargé d'affaires | 12 h |
| R16 | Cause du retard = Approvisionnement | Relancer Approvisionnement | Approvisionnement | 4 h |
| R17 | Cause du retard = Qualité | Relancer Qualité | Qualité | 4 h |
| R18 | Client avec plus de 3 commandes P1 | Revue portefeuille client | Manager | 24 h |

## Interprétation opérationnelle

Les règles doivent alimenter le tableau d'aide à la décision. L'objectif n'est pas d'attribuer un score pour le principe, mais de produire une action claire, une responsabilité et un horizon de traitement.

## Bon usage

- Ne pas surclasser une commande seulement parce qu'elle est volumique.
- Donner la priorité aux combinaisons P1 + retard + RMA + transport critique.
- Traiter séparément la cause racine et la communication client.