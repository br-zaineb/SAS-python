A=input("Article : ")
p=float(input("Prix : "))
Q=int(input("Quantité :"))
R=float(input("Remise en % :"))


print(f"{Q} x {A}")
T=p*Q
print(f"Total  : {T: .2f}")
Remise =T*R/100
print(f"Remise  :{Remise: .2f}")
b=T-Remise
print(f"À payer : {b: .2f}")