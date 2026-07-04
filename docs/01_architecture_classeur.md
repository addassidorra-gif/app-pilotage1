# Architecture du classeur Excel

## Intention fonctionnelle

Le classeur doit fonctionner comme une tour de contrôle des commandes clients. Il ne s'agit pas seulement d'afficher des indicateurs, mais de fournir un flux de travail complet : surveiller, analyser, prioriser puis agir.

## Structure recommandée des onglets

| Onglet | Rôle | Contenu principal |
| --- | --- | --- |
| 00_Readme | Cadrage | mode d'emploi rapide, date de rafraîchissement, périmètre |
| 01_Orders | Base commandes | import brut de `sample_orders.csv` ou export IFS |
| 02_Events | Base événements | historique des changements ESCAL, promesse et RMA |
| 03_Dimensions | Référentiels | clients, programmes, chargés d'affaires, transport |
| 04_Rules | Règles métier | priorisation, seuils, actions recommandées |
| 05_Model | Calculs | colonnes dérivées, score criticité, statut d'alerte |
| 06_KPI | Indicateurs | OTD, ESCAL, RMA, COLLAB, IRM, retards |
| 07_Pivots | Synthèses | tableaux croisés dynamiques et segments |
| 08_Dashboard | Cockpit | cartes KPI, courbes, histogrammes, tableau d'action |
| 09_Decision_Table | Action | top commandes critiques et recommandations |

## Flux de données

```mermaid
flowchart LR
    A[IFS ERP / AirSupplier / Excel / Emails] --> B[01_Orders]
    A --> C[02_Events]
    B --> D[05_Model]
    C --> D
    D --> E[06_KPI]
    D --> F[07_Pivots]
    E --> G[08_Dashboard]
    F --> G
    D --> H[09_Decision_Table]
```

## Logique de conception

1. La base commandes reste la source principale.
2. La base événements sert à mesurer les changements de promesse, d'ESCAL et de RMA.
3. Les colonnes calculées alimentent les KPI et la décision.
4. Le dashboard consomme uniquement des tables préparées, jamais des calculs ad hoc dispersés.

## Principes de robustesse

- Une ligne par OF dans la base commandes.
- Un identifiant d'événement unique dans la base événements.
- Des dimensions communes pour client, programme et chargé d'affaires.
- Des statuts homogènes pour éviter les ambiguïtés entre ouvert, en retard et clos.

## Rafraîchissement

Le classeur doit pouvoir accepter un nouvel export IFS sans modifier la structure. La bonne pratique consiste à remplacer les données brutes puis à rafraîchir les requêtes, les TCD et les cartes KPI.