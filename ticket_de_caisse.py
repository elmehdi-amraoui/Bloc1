article = input("Article :")
prix_u = float(input("Prix :"))
quantite = int(input("Quantité :")) 
remise = float(input("Remise :"))
total = prix_u * quantite
montant_remise = total*remise/100
a_payer = total -  montant_remise
print("Article :",article)
print("Total :",total)
print("Remise :",montant_remise)
print("À payer :",a_payer)