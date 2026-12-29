
R=int(input("Monnaie à rendre : "))

B=R//50
b=R%50//20
D=R%50%20//10
c=R%50%20%10//5
d=R%50%20%10%5//2
u=R%50%20%10%5%2

print(f"Billets de 50 : {B}")
print(f"Billets de 20 : {b}")
print(f"Pièces de 10: {D}")
print(f"Pièces de 5 : {c}")
print(f"Pièces de 2 : {d}")
print(f"Pièces de 1 : {u}")
