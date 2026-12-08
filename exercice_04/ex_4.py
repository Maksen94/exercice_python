ca_par_produit = [
    {"produit": "cafe", "prix": 2.5, "quantite": 120},
    {"produit": "the", "prix": 2.0, "quantite": 80},
    {"produit": "jus", "prix": 3.5, "quantite": 45}
]

total = 0
meilleur_ca = 0
meilleur_produit = ""

for c in ca_par_produit :
    f = c["prix"] * c["quantite"]
    total = total + f
    print(c["produit"], f)
    
    if f > meilleur_ca:
        meilleur_ca = f
        meilleur_produit = c["produit"]

print("total :", total)
print("Le produit qui rapporte le plus est :", meilleur_produit, "avec", meilleur_ca, "de CA")