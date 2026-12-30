i=0
while True:
    N=int(input("Ton nombre :"))
    i+=1
    if N<37:
        print("Trop petit")
    elif N>37:
        print("Trop grand")
    else:
        print(f"Bravo, trouvé en {i} essais")
        break
  

