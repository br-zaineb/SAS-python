
R=int(input("Monnaie à rendre : "))
B=R//50
b=(R-B*50)//20
D=(R-B*50-b*20)//10
c=(R-B*50-b*20-D*10)//5
d=(R-B*50-b*20-D*10-c*5)//2
u=(R-B*50-b*20-D*10-c*5-d*2)

print(f"Billets de 50 : {B}")
print(f"Billets de 20 : {b}")
print(f"Pièces de 5 : {c}")
print(f"Pièces de 2 : {d}")
print(f"Pièces de 1 : {u}")
