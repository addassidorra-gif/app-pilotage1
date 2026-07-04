# Customer Order Control Tower

Starter package en français pour un prototype Excel de pilotage des commandes clients dans un contexte supply-chain aéronautique.

## Contenu

- [templates/customer_order_control_tower.xlsx](templates/customer_order_control_tower.xlsx)
- [docs/01_architecture_classeur.md](docs/01_architecture_classeur.md)
- [docs/02_modele_donnees.md](docs/02_modele_donnees.md)
- [docs/03_kpi_definitions.md](docs/03_kpi_definitions.md)
- [docs/04_regles_priorisation.md](docs/04_regles_priorisation.md)
- [docs/05_guide_dashboard_excel.md](docs/05_guide_dashboard_excel.md)
- [templates/data_dictionary.csv](templates/data_dictionary.csv)
- [templates/decision_rules.csv](templates/decision_rules.csv)
- [templates/sample_orders.csv](templates/sample_orders.csv)
- [templates/sample_events.csv](templates/sample_events.csv)
- [scripts/build_excel_template.py](scripts/build_excel_template.py)
- [requirements.txt](requirements.txt)

## Objectif

L'objectif est de fournir une base directement exploitable dans Microsoft Excel pour un cockpit de pilotage des commandes clients, orienté décision et priorisation.

Le kit couvre :

- la centralisation des commandes et des événements de suivi,
- la définition des KPI métier tels que OTD, ESCAL, RMA, COLLAB et IRM,
- la priorisation des commandes critiques,
- l'aide à la décision pour le chargé d'affaires,
- la préparation d'un dashboard interactif avec segments et tableaux d'action.

## Jeux de données fournis

Les fichiers CSV de démonstration sont en UTF-8 et séparés par des virgules. Ils utilisent des libellés cohérents avec les opérations supply-chain : chargé d'affaires, date demandée, date promise, retard, RMA et OTD.

## Ordre recommandé d'utilisation

1. Importer `templates/sample_orders.csv` et `templates/sample_events.csv` dans Excel sous forme de tables.
2. Ouvrir `templates/customer_order_control_tower.xlsx` comme base de travail principale.
3. Charger `templates/data_dictionary.csv` pour documenter les champs.
4. Appliquer `templates/decision_rules.csv` à la logique de scoring et aux actions recommandées.
5. Suivre les guides dans `docs/` pour construire le modèle de données, les KPI et le dashboard.

## Convention de lecture

- `Date demandée` : date souhaitée par le client.
- `Date promise` : date confirmée au client par le chargé d'affaires.
- `Retard_jours` : écart positif entre la date promise et la date réelle ou la date de référence.
- `ESCAL` : niveau de criticité client avec progression normale P3 -> P2 -> P1.
- `RMA` : retour non traité ou en cours de traitement.
- `COLLAB_pct` : niveau de collaboration exprimé en pourcentage.

## Cible métier

Le package est pensé pour un bureau de chargés d'affaires travaillant sur plusieurs centaines de commandes avec besoin de lecture rapide, d'alertes visuelles et de décisions quotidiennes sur les retards, les escalades et les retours clients.

## Régénération du classeur

Le fichier [templates/customer_order_control_tower.xlsx](templates/customer_order_control_tower.xlsx) peut être régénéré à partir des CSV avec le script [scripts/build_excel_template.py](scripts/build_excel_template.py).

La dépendance minimale est listée dans [requirements.txt](requirements.txt).