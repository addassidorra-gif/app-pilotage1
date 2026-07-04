# Modèle de données

## Vue d'ensemble

Le modèle cible une architecture en étoile simple : une table de faits commandes, une table de faits événements et plusieurs dimensions de lecture métier.

```mermaid
erDiagram
    FACT_ORDERS ||--o{ FACT_EVENTS : "OF"
    DIM_CLIENT ||--o{ FACT_ORDERS : "Client"
    DIM_PROGRAMME ||--o{ FACT_ORDERS : "Programme"
    DIM_CA ||--o{ FACT_ORDERS : "Charge_d_affaires"
    DIM_TRANSPORT ||--o{ FACT_ORDERS : "Transport"
```

## Table de faits principale : FACT_Orders

Clé métier recommandée : `OF`.

### Champs de base

- OF : identifiant de commande.
- Client : nom du client.
- Référence : référence interne ou client.
- Programme : programme industriel associé.
- Chargé d'affaires : responsable du portefeuille.
- Date demandée : date souhaitée par le client.
- Date promise : date confirmée au client.
- Date réelle : date de livraison réelle si la commande est clôturée.
- Statut : Ouvert, En retard ou Clos.
- ESCAL : P1, P2 ou P3.
- RMA : Aucune, Ouverte ou Fermée.
- COLLAB_pct : score de collaboration en pourcentage.
- Retard_jours : jours de retard à la date de référence.
- Cause du retard : production, planification, qualité, transport, client ou approvisionnement.
- Transport : Standard, Express ou Flash.
- Quantité : volume expédié ou attendu.
- Score_criticité : score de priorisation sur 100.
- Priorité : Basse, Haute ou Critique.
- Action recommandée : action métier proposée.

### Règles de qualité

- `Date promise` doit être supérieure ou égale à `Date demandée` dans un cas renégocié normal.
- `Statut = Clos` implique une `Date réelle` renseignée.
- `Retard_jours` doit être nul pour une commande livrée à l'heure.
- `ESCAL` ne doit pas sauter directement de P3 à P1 sans trace événementielle.

## Table de faits secondaire : FACT_Events

Clé d'événement recommandée : `Event_ID`.

Champs proposés :

- Event_ID : identifiant unique de l'événement.
- OF : rattachement à la commande.
- Date_event : date de l'événement.
- Type_evenement : création commande, changement date promise, changement ESCAL, ouverture RMA, fermeture RMA, confirmation livraison.
- Ancienne_valeur : valeur avant changement.
- Nouvelle_valeur : valeur après changement.
- Acteur : personne ou fonction à l'origine de l'événement.
- Commentaire : contexte court et exploitable.

## Dimensions recommandées

- DIM_Client : segment, pays, criticité commerciale.
- DIM_Programme : famille produit, programme, phase.
- DIM_CA : chargé d'affaires, manager, portefeuille.
- DIM_Date : jour, semaine, mois, trimestre, année.
- DIM_Transport : Standard, Express, Flash.

## Relations principales

- FACT_Orders[Client] -> DIM_Client[Client]
- FACT_Orders[Programme] -> DIM_Programme[Programme]
- FACT_Orders[Chargé d'affaires] -> DIM_CA[Chargé d'affaires]
- FACT_Orders[Date demandée] -> DIM_Date[Date]
- FACT_Orders[Date promise] -> DIM_Date[Date]
- FACT_Events[OF] -> FACT_Orders[OF]

## Colonnes calculées utiles

- Retard_cat : Aucun, 1 à 3 jours, 4 à 7 jours, plus de 7 jours.
- Alerte : Vert, Jaune, Orange, Rouge.
- Est_P1 : indicateur booléen.
- Est_RMA_ouverte : indicateur booléen.
- COLLAB_faible : indicateur booléen selon le seuil défini.

## Principe de consolidation

La table commandes doit rester le point d'entrée du dashboard. Les événements servent à l'audit métier et aux analyses d'évolution, notamment pour le respect du processus ESCAL et le suivi des renégociations de promesse.