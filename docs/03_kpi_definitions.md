# Définitions des KPI

## Règles générales

Les KPI doivent être calculés dans des cellules dédiées du classeur, puis réutilisés par les cartes et les tableaux croisés dynamiques. Les formules ci-dessous sont écrites avec une logique Excel francophone.

## KPI principaux

| KPI | Définition métier | Formule type |
| --- | --- | --- |
| OTD | Pourcentage de commandes livrées à l'heure | `=SIERREUR(NB.SI.ENS(tbl_Orders[Statut];"Clos";tbl_Orders[Retard_jours];0)/NB.SI(tbl_Orders[OF];"<>");0)` |
| Commandes ouvertes | Nombre de commandes non clôturées | `=NB.SI.ENS(tbl_Orders[Statut];"Ouvert")+NB.SI.ENS(tbl_Orders[Statut];"En retard")` |
| Commandes en retard | Nombre de commandes dont la date promise est dépassée | `=NB.SI.ENS(tbl_Orders[Statut];"En retard")` |
| Retard moyen | Moyenne des jours de retard | `=SIERREUR(MOYENNE.SI.ENS(tbl_Orders[Retard_jours];tbl_Orders[Retard_jours];">0");0)` |
| ESCAL P1 | Volume de commandes au niveau P1 | `=NB.SI.ENS(tbl_Orders[ESCAL];"P1")` |
| ESCAL P2 | Volume de commandes au niveau P2 | `=NB.SI.ENS(tbl_Orders[ESCAL];"P2")` |
| ESCAL P3 | Volume de commandes au niveau P3 | `=NB.SI.ENS(tbl_Orders[ESCAL];"P3")` |
| Taux de respect ESCAL | Part des événements ou commandes respectant P3 -> P2 -> P1 | `=SIERREUR(NB.SI.ENS(tbl_Orders[ESCAL];"P3")/NBVAL(tbl_Orders[OF]);0)` en version simplifiée, puis remplacement par la table événements pour la version finale |
| RMA ouvertes | Nombre de retours clients non clôturés | `=NB.SI.ENS(tbl_Orders[RMA];"Ouverte")` |
| COLLAB | Taux moyen de collaboration | `=MOYENNE(tbl_Orders[COLLAB_pct])/100` |
| IRM | Indice de retard moyen | `=SIERREUR(MOYENNE.SI.ENS(tbl_Orders[Retard_jours];tbl_Orders[Retard_jours];">0");0)` |
| Retards > 7 jours | Commandes les plus critiques | `=NB.SI.ENS(tbl_Orders[Retard_jours];">7")` |

## Lecture métier de chaque KPI

- OTD : mesure la tenue de la promesse client.
- ESCAL : mesure la pression client et la discipline de communication.
- RMA : mesure le volume de sujets qualité encore ouverts.
- COLLAB : mesure la qualité de négociation autour de la date promise.
- IRM : mesure l'ampleur moyenne des retards à traiter.

## KPI par chargé d'affaires

Les mêmes indicateurs doivent être déclinés par chargé d'affaires via des TCD ou via des formules filtrées sur la colonne `Chargé d'affaires`.

Exemples :

- OTD par chargé d'affaires.
- Retard moyen par chargé d'affaires.
- Nombre de P1 par chargé d'affaires.
- Nombre de RMA ouvertes par chargé d'affaires.

## KPI par client et par programme

Le cockpit doit permettre les coupes suivantes : client, programme, semaine, mois et statut. Ces découpages sont indispensables pour repérer rapidement les portefeuilles les plus à risque.

## Seuils de lecture recommandés

- OTD >= 95 % : zone verte.
- OTD entre 90 % et 95 % : zone jaune.
- OTD < 90 % : zone orange ou rouge selon le contexte.
- Retard moyen <= 2 jours : acceptable.
- Retard moyen entre 3 et 7 jours : à surveiller.
- Retard moyen > 7 jours : critique.

## Commentaire d'usage

Dans le dashboard, un KPI isolé ne doit jamais être lu seul. Il doit toujours être rapproché du nombre de P1, du volume de commandes ouvertes, des RMA et de la tendance temporelle.