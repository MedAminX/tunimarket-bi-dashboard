import csv
import random
from datetime import date, timedelta

# Fixer la graine aléatoire pour que le dataset soit 100% reproductible
random.seed(42)

OUTPUT_FILE = "tunimarket_data.csv"
NB_COMMANDES = 1250  # Génère environ 2500 lignes de commande sur 2 ans (2025-2026)

# 1. Référentiel Produits (30 produits répartis sur 5 catégories et 10 sous-catégories)
PRODUITS = [
    ("PRD-001", "Smartphone Galaxy A55", "Samsung", "Smartphones", "Électronique", 1250.0, 920.0),
    ("PRD-002", "iPhone 15 128Go", "Apple", "Smartphones", "Électronique", 3400.0, 2750.0),
    ("PRD-003", "Écouteurs Sans Fil Buds2", "Samsung", "Audio", "Électronique", 280.0, 175.0),
    ("PRD-004", "Casque Bluetooth ANC", "Sony", "Audio", "Électronique", 650.0, 430.0),
    ("PRD-005", "PC Portable IdeaPad 5", "Lenovo", "Ordinateurs", "Électronique", 2150.0, 1680.0),
    ("PRD-006", "Montre Connectée Watch 6", "TechNova", "Objets Connectés", "Électronique", 420.0, 260.0),
    ("PRD-007", "Veste Jean Oversize", "UrbanWear", "Vêtements Femme", "Mode & Textile", 145.0, 68.0),
    ("PRD-008", "Robe Été Lin", "ZaraStyle", "Vêtements Femme", "Mode & Textile", 130.0, 58.0),
    ("PRD-009", "Chemise Coton Slim", "CelioTunisie", "Vêtements Homme", "Mode & Textile", 95.0, 42.0),
    ("PRD-010", "Pantalon Chino Beige", "UrbanWear", "Vêtements Homme", "Mode & Textile", 110.0, 50.0),
    ("PRD-011", "Baskets Running Air", "Nike", "Chaussures", "Mode & Textile", 360.0, 210.0),
    ("PRD-012", "Mocassins Cuir Classique", "Bata", "Chaussures", "Mode & Textile", 190.0, 95.0),
    ("PRD-013", "Machine à Café Expresso", "DeLonghi", "Petit Électroménager", "Maison & Déco", 580.0, 390.0),
    ("PRD-014", "Aspirateur Robot Smart", "Xiaomi", "Petit Électroménager", "Maison & Déco", 890.0, 610.0),
    ("PRD-015", "Lampe de Chevet Nordique", "DecoHome", "Luminaire & Déco", "Maison & Déco", 85.0, 35.0),
    ("PRD-016", "Tapis Berbère Moderne", "ArtisanatTN", "Luminaire & Déco", "Maison & Déco", 320.0, 160.0),
    ("PRD-017", "Service Vaisselle 18 Pièces", "Luminarc", "Cuisine", "Maison & Déco", 175.0, 88.0),
    ("PRD-018", "Batterie Cuisine Inox", "Tefal", "Cuisine", "Maison & Déco", 410.0, 255.0),
    ("PRD-019", "Sérum Vitamine C 30ml", "LaRoche", "Soins Visage", "Beauté & Santé", 98.0, 41.0),
    ("PRD-020", "Crème Hydratante SPF50", "Bioderma", "Soins Visage", "Beauté & Santé", 72.0, 31.0),
    ("PRD-021", "Parfum Élixir Intense 100ml", "LuxeScent", "Parfumerie", "Beauté & Santé", 290.0, 130.0),
    ("PRD-022", "Eau de Toilette Fraîche", "LuxeScent", "Parfumerie", "Beauté & Santé", 185.0, 82.0),
    ("PRD-023", "Sèche-Cheveux Ionique", "Rowenta", "Appareils Beauté", "Beauté & Santé", 140.0, 74.0),
    ("PRD-024", "Brosse à Dents Électrique", "OralB", "Appareils Beauté", "Beauté & Santé", 165.0, 90.0),
    ("PRD-025", "Tapis de Yoga Antidérapant", "Domyos", "Fitness", "Sport & Loisirs", 65.0, 26.0),
    ("PRD-026", "Haltères Réglables 20kg", "Kettler", "Fitness", "Sport & Loisirs", 240.0, 135.0),
    ("PRD-027", "Vélo VTT Aluminium 29\"", "Rockrider", "Cyclisme", "Sport & Loisirs", 1150.0, 790.0),
    ("PRD-028", "Casque Vélo Urbain", "Rockrider", "Cyclisme", "Sport & Loisirs", 95.0, 45.0),
    ("PRD-029", "Sac à Dos Randonnée 40L", "Quechua", "Outdoor", "Sport & Loisirs", 155.0, 78.0),
    ("PRD-030", "Tente Camping 3 Places", "Quechua", "Outdoor", "Sport & Loisirs", 340.0, 195.0),
]

# 2. Référentiel Géographique Tunisien (Gouvernorat -> Villes)
GEO_TUNISIE = {
    "Tunis": ["Tunis Centre", "La Marsa", "Le Bardo", "El Menzah"],
    "Ariana": ["Ariana Ville", "Ennasr", "La Soukra", "Raoued"],
    "Ben Arous": ["Hammam-Lif", "Radès", "Mégrine", "El Mourouj"],
    "Manouba": ["Manouba Ville", "Oued Ellil", "Douar Hicher"],
    "Sfax": ["Sfax Ville", "Sakiet Ezzit", "Sakiet Eddaier"],
    "Sousse": ["Sousse Ville", "Hammam Sousse", "Kantaoui"],
    "Nabeul": ["Nabeul Ville", "Hammamet", "Kélibia"],
    "Bizerte": ["Bizerte Ville", "Menzel Bourguiba"],
    "Monastir": ["Monastir Ville", "Moknine", "Ksar Hellal"],
    "Gabès": ["Gabès Ville", "Mareth"],
    "Médenine": ["Houmt Souk (Djerba)", "Zarzis"],
    "Kairouan": ["Kairouan Ville", "Haffouz"],
}
GOV_WEIGHTS = [24, 15, 11, 5, 13, 10, 7, 4, 4, 3, 2, 2]  # Poids démographique/e-commerce réaliste

PRENOMS_F = ["Amira", "Sarra", "Ines", "Meriem", "Yasmine", "Nour", "Salma", "Fatma", "Ons", "Mouna", "Rania", "Rim"]
PRENOMS_M = ["Mohamed", "Ahmed", "Youssef", "Mehdi", "Karim", "Sami", "Bilel", "Walid", "Oussama", "Amine", "Skander", "Zied"]
NOMS = ["Ben Ali", "Trabelsi", "Gharbi", "Mansouri", "Jaziri", "Hammami", "Ayari", "Mejri", "Chebbi", "Khelifi", "Bouazizi", "Dridi"]

# 3. Génération de 450 clients cohérents
CLIENTS = []
for i in range(1, 451):
    id_client = f"CLT-{i:04d}"
    sexe = random.choice(["F", "M"])
    prenom = random.choice(PRENOMS_F if sexe == "F" else PRENOMS_M)
    nom_complet = f"{prenom} {random.choice(NOMS)}"
    tranche_age = random.choices(["18-25", "26-35", "36-50", "50+"], weights=[22, 38, 27, 13])[0]
    segment = random.choices(["Nouveau", "Régulier", "VIP"], weights=[35, 45, 20])[0]
    gouv = random.choices(list(GEO_TUNISIE.keys()), weights=GOV_WEIGHTS)[0]
    ville = random.choice(GEO_TUNISIE[gouv])
    CLIENTS.append({
        "ID_Client": id_client,
        "Nom_Client": nom_complet,
        "Sexe": sexe,
        "Tranche_Age": tranche_age,
        "Segment_Fidelite": segment,
        "Ville": ville,
        "Gouvernorat": gouv
    })

# 4. Génération des commandes et lignes de commande (2025-01-01 au 2026-12-31)
start_date = date(2025, 1, 1)
end_date = date(2026, 12, 31)
total_days = (end_date - start_date).days

headers = [
    "ID_Ligne", "ID_Commande", "Date_Cmd", "Date_Liv",
    "ID_Client", "Nom_Client", "Sexe", "Tranche_Age", "Segment_Fidelite", "Ville", "Gouvernorat",
    "ID_Produit", "Libelle_Produit", "Marque", "Sous_Categorie", "Categorie",
    "Canal", "Transporteur", "Statut", "Motif_Retour",
    "Qte", "Prix_Unit", "Cout_Unit", "Remise", "Delai", "Note"
]

rows = []
ligne_counter = 10001

for cmd_idx in range(1, NB_COMMANDES + 1):
    id_commande = f"CMD-{5000 + cmd_idx}"
    client = random.choice(CLIENTS)
    
    # Saisonnalité légère (pics en novembre/décembre et été)
    rand_day = random.randint(0, total_days)
    date_cmd = start_date + timedelta(days=rand_day)
    
    # Canal de vente selon segment et âge
    if client["Tranche_Age"] in ["18-25", "26-35"]:
        canal = random.choices(["App Mobile", "Site Web", "Magasin Physique"], weights=[50, 35, 15])[0]
    else:
        canal = random.choices(["App Mobile", "Site Web", "Magasin Physique"], weights=[25, 40, 35])[0]
    
    # Transporteur & Délai selon canal
    if canal == "Magasin Physique":
        transporteur = "Retrait en magasin"
        statut = random.choices(["Livrée", "Retournée", "Annulée"], weights=[91, 6, 3])[0]
        delai_base = 0
    else:
        transporteur = random.choices(["RapidPost", "Aramex", "DHL Express"], weights=[45, 35, 20])[0]
        # Commandes très récentes (fin déc 2026) peuvent être "En cours"
        if date_cmd >= date(2026, 12, 24):
            statut = random.choices(["Livrée", "En cours", "Annulée"], weights=[35, 55, 10])[0]
        else:
            statut = random.choices(["Livrée", "En cours", "Annulée", "Retournée"], weights=[78, 3, 8, 11])[0]
        
        if transporteur == "DHL Express":
            delai_base = random.choices([1, 2, 3, 4], weights=[40, 40, 15, 5])[0]
        elif transporteur == "Aramex":
            delai_base = random.choices([2, 3, 4, 5, 6], weights=[25, 40, 20, 10, 5])[0]
        else:  # RapidPost (un peu plus lent vers les régions éloignées)
            delai_base = random.choices([3, 4, 5, 6, 7, 8], weights=[15, 25, 25, 15, 12, 8])[0]

    # Dates et délais selon statut
    if statut in ["Livrée", "Retournée"]:
        delai = delai_base
        date_liv = (date_cmd + timedelta(days=delai)).isoformat()
    else:
        delai = ""
        date_liv = ""

    # Produits distincts dans la commande (1 à 4 lignes)
    nb_lignes = random.choices([1, 2, 3, 4], weights=[48, 32, 14, 6])[0]
    selected_products = random.sample(PRODUITS, nb_lignes)

    for prod in selected_products:
        id_ligne = f"L-{ligne_counter}"
        ligne_counter += 1
        
        id_prod, libelle, marque, sous_cat, cat, prix_u, cout_u = prod
        
        # Quantité et remise (les VIP ont souvent de meilleures remises)
        qte = random.choices([1, 2, 3, 4], weights=[65, 22, 9, 4])[0]
        if client["Segment_Fidelite"] == "VIP":
            remise = random.choices([0.00, 0.05, 0.10, 0.15, 0.20, 0.25], weights=[15, 20, 30, 20, 10, 5])[0]
        else:
            remise = random.choices([0.00, 0.05, 0.10, 0.15, 0.20], weights=[45, 25, 18, 8, 4])[0]

        # Motif de retour et Note de satisfaction corrélés au délai et au statut
        if statut == "Retournée":
            if delai >= 6:
                motif = random.choices(["Retard de livraison", "Produit défectueux", "Erreur de taille/modèle", "Changement d'avis"], weights=[55, 20, 15, 10])[0]
            elif cat == "Mode & Textile":
                motif = random.choices(["Erreur de taille/modèle", "Changement d'avis", "Produit défectueux", "Retard de livraison"], weights=[55, 25, 15, 5])[0]
            else:
                motif = random.choices(["Produit défectueux", "Changement d'avis", "Retard de livraison", "Erreur de taille/modèle"], weights=[45, 30, 15, 10])[0]
            note = random.choices([1, 2, 3, ""], weights=[45, 35, 10, 10])[0]
        elif statut == "Livrée":
            motif = "Aucun"
            # Corrélation négative réaliste entre délai et satisfaction
            if delai <= 2:
                note = random.choices([5, 4, 3, ""], weights=[60, 22, 3, 15])[0]
            elif delai <= 4:
                note = random.choices([5, 4, 3, 2, ""], weights=[35, 38, 10, 2, 15])[0]
            else:
                note = random.choices([4, 3, 2, 1, ""], weights=[15, 30, 28, 12, 15])[0]
        else:
            motif = "Aucun"
            note = ""

        rows.append([
            id_ligne, id_commande, date_cmd.isoformat(), date_liv,
            client["ID_Client"], client["Nom_Client"], client["Sexe"], client["Tranche_Age"],
            client["Segment_Fidelite"], client["Ville"], client["Gouvernorat"],
            id_prod, libelle, marque, sous_cat, cat,
            canal, transporteur, statut, motif,
            qte, f"{prix_u:.2f}", f"{cout_u:.2f}", f"{remise:.2f}", delai, note
        ])

# Écriture en UTF-8-SIG pour compatibilité parfaite avec Excel et Power BI (accents français)
with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(headers)
    writer.writerows(rows)

print(f"Succès ! Fichier '{OUTPUT_FILE}' généré avec {len(rows)} lignes de commande ({NB_COMMANDES} commandes).")