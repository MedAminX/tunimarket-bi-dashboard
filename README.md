# TuniMarket — Business Intelligence & Data Warehouse

Projet individuel de Business Intelligence réalisé dans le cadre de la 3e année Licence Informatique de Gestion (spécialité BIS) à l'ISG Tunis : conception d'un entrepôt de données, génération de données synthétiques, mesures DAX et tableau de bord Power BI interactif pour une enseigne de distribution omnicanale tunisienne fictive, **TuniMarket**.

## Objectif

Analyser les performances commerciales, l'efficacité logistique et la satisfaction client d'une enseigne omnicanale (site web, application mobile, magasin physique) à partir des transactions de commandes, centralisées dans un entrepôt de données décisionnel.

Questions métier traitées :

- Chiffre d'affaires net, marge brute et taux de remise par mois et par catégorie de produits
- Taux de retours et motifs de retour par marque et par transporteur
- Panier moyen et fréquence d'achat selon le segment de fidélité et la tranche d'âge
- Évolution du délai moyen de livraison et de la satisfaction client par gouvernorat

## Modèle dimensionnel

Schéma en étoile, granularité : **une ligne de commande**.

![Schéma en étoile TuniMarket](assets/schema-etoile.png)

- **Fact_Ventes** : quantité, prix unitaire, coût unitaire, remise, délai, note de satisfaction
- **Dimensions** : Dim_Calendrier, Dim_Client, Dim_Produit, Dim_Canal, Dim_Transporteur, Dim_Statut
- `ID_Commande` est une dimension dégénérée ; `Date_Liv` est un attribut de la table de faits

## Données

Aucune donnée réelle n'est utilisée : le jeu de données est **100 % synthétique**, généré par un script Python reproductible (`data/generate_data.py`, graine fixe `seed=42`).

- **2 209 lignes de commande**, 1 250 commandes, 431 clients actifs, période 2025–2026
- 30 produits, 5 catégories, 12 gouvernorats tunisiens avec pondération démographique
- Cohérence métier : dates de livraison postérieures aux commandes, retours et annulations réalistes, notes nulles pour les commandes non évaluées

Régénérer les données :

```bash
cd data
python generate_data.py
```

## Mesures DAX

Mesures décisionnelles implémentées dans Power BI, dont :

| Mesure | Définition |
|---|---|
| Chiffre d'Affaires Net | Σ (Quantité × Prix Unitaire × (1 − Remise)) |
| Coût Total des Ventes | Σ (Quantité × Coût Unitaire) |
| Marge Brute & Taux de Marge | CA Net − Coût Total ; Marge / CA Net |
| Nombre de Commandes Distinctes | DISTINCTCOUNT des identifiants de commande |
| Panier Moyen | CA Net / commandes distinctes |
| Taux de Retour | Commandes « Retournée » / total des commandes |
| Délai Moyen de Livraison | Moyenne des jours entre commande et livraison |
| Note Moyenne de Satisfaction | Moyenne des notes (hors valeurs nulles) |

## Résultats clés (données synthétiques)

- Chiffre d'affaires net : **1 474 338 TND**, marge brute **27,9 %**
- Panier moyen : **1 179 TND**
- Taux de retour : **10,2 %** des commandes
- Note moyenne de satisfaction : **3,71 / 5**, délai moyen de livraison : **3,0 jours**
- Canaux : App Mobile et Site Web dominent, devant le magasin physique

## Tableau de bord Power BI

Le rapport (`powerbi/TuniMarket_BI.pbix`) compte 5 pages interactives (segments synchronisés, info-bulles personnalisées, navigation entre pages) :

1. **Synthèse Exécutive** — KPI globaux et tendances
2. **Produits & Rentabilité** — CA, marge et remises par catégorie/marque
3. **Clientèle & Segmentation** — segments de fidélité, tranches d'âge, panier moyen
4. **Performance Géographique** — classement par gouvernorat et canaux préférés
5. **Logistique & Retours** — transporteurs, délais, motifs de retour

Aperçus des 5 pages, reconstruits à partir des données du projet avec les couleurs du thème du rapport (les captures Power BI originales peuvent les remplacer) :

![Synthèse Exécutive](assets/dashboard-1-synthese.png)
![Produits & Rentabilité](assets/dashboard-2-produits.png)
![Clientèle & Segmentation](assets/dashboard-3-clientele.png)
![Performance Géographique](assets/dashboard-4-geographie.png)
![Logistique & Retours](assets/dashboard-5-logistique.png)

## Structure du dépôt

```text
├── assets/    Schéma en étoile (image)
├── data/      Script de génération Python + jeu de données CSV
├── docs/      Modèle dimensionnel source (draw.io)
└── powerbi/   Rapport Power BI (.pbix) + thème personnalisé
```

## Outils

Power BI Desktop (Power Query, DAX) · Python · draw.io
