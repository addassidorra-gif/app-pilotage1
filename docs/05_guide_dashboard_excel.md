# Guide de construction du dashboard Excel

## Objectif visuel

Le dashboard doit se lire en moins de 30 secondes. Le haut de page montre l'état global, le centre explique les causes, et le bas de page fournit la liste des commandes à traiter.

## Étapes de construction

1. Importer `sample_orders.csv` et `sample_events.csv` avec Power Query.
2. Convertir les jeux de données en tables Excel nommées `tbl_Orders` et `tbl_Events`.
3. Créer les relations entre la table commandes et la table événements.
4. Ajouter les colonnes calculées dans l'onglet `05_Model`.
5. Créer les TCD nécessaires dans `07_Pivots`.
6. Construire les cartes KPI dans `08_Dashboard`.
7. Ajouter les segments, la timeline et les zones de recherche.
8. Mettre en forme conditionnelle la table de décision.

## Blocs du dashboard

### 1. Bandeau KPI

- OTD.
- Commandes ouvertes.
- Commandes en retard.
- P1.
- P2.
- P3.
- RMA ouvertes.
- IRM.

### 2. Zone d'analyse

- Courbe OTD par mois.
- Histogramme des retards par client.
- Barres horizontales des top causes de retard.
- Heat map client x programme.
- Pareto des commandes critiques.

### 3. Zone d'action

- Top 20 commandes critiques.
- Priorité.
- Action recommandée.
- Propriétaire de l'action.
- Date promise et date demandée.

## Segments et filtres

Les segments recommandés sont :

- Client
- Chargé d'affaires
- Programme
- Année
- Mois
- Semaine
- ESCAL
- Statut
- Transport

## Mise en forme conditionnelle

- Rouge pour les P1 et les retards supérieurs à 7 jours.
- Orange pour les retards entre 4 et 7 jours.
- Jaune pour les commandes à surveiller.
- Vert pour les commandes livrées à l'heure.

## Table d'aide à la décision

Les colonnes utiles sont : Client, OF, Référence, Programme, ESCAL, Statut, Retard, COLLAB, IRM, RMA, Date promise, Date demandée, Priorité et Action recommandée.

La table doit être triée par score de criticité décroissant.

## Contrôles avant livraison

- Vérifier qu'un nouveau fichier IFS s'importe sans casser les formules.
- Vérifier que les KPI s'actualisent après rafraîchissement.
- Vérifier que les filtres ne vident pas les cartes KPI.
- Vérifier que le top critique correspond bien aux règles métier.

## Conseil de design

Utiliser une palette sobre inspirée d'un outil industriel : bleu nuit, gris clair, orange d'alerte et rouge critique. La lecture doit rester dense mais claire.