Pc=float(input("Prix au compteur :"))
H=int(input("Heure (0 à 23) :"))
def prix_course(Pc, H):
  if (H<0 or H>23 or Pc<0):
    assert H<0 or H>23 or Pc<0
    return "Erreur: rentrez les valeurs "
  else : 
   if H < 20 and H >= 6:
       assert H < 20 and H >= 6
       p=Pc
   else :
       p=Pc+Pc*float(0.5)
   return f"À payer : {p:.2f} DH"
  
print (prix_course(Pc, H))

    

