
def prix_course(compteur, heure) : 
    if heure <6 or heure >= 20:
        return compteur * 1.5
    else :
        return compteur
    
print(prix_course(10, 6))

    