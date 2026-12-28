S=int(input("Durée en secondes : "))
H= S// 3600
M=(S%3600)//60
s=(S%3600)%60
print(f"{H}h {M}min {s}s ")
