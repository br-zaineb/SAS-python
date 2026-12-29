v=int(input("Volume en m³ :"))

if v<0:
    print("valeur invalide") 
elif v<=6:
    p=v*2
elif v<20:
    p=6*2+(v-6)*5
else :
    p=6*2+14*5+(v-20)*8

print(f"À payer : {p: .2f} DH")
