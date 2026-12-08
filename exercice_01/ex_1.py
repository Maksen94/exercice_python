produit = "Clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2
prix_ttc = prix_ht * (taux_tva + 1)

total_ht = quantite * prix_ht
total_ttc = quantite * prix_ttc

print(total_ttc)
