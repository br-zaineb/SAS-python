Pc=float(input("Prix au compteur :"))
H=int(input("Heure (0 à 23) :"))

if (H<0 or H>23 or Pc<0):
    print("Erreur: rentrez les valeurs ")
else : 
   if H < 20 and H >= 6:
       p=Pc
   else :
       p=Pc+Pc*float(0.5)

   print(f"À payer : {p:.2f} DH")

    

