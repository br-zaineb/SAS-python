a=int(input("a : "))
b=int(input("b  : "))
c=int(input("c  : "))

if a==0 or b==0 or c==0 :
    print("nul")
elif (a<0 and b>0 and c>0 ) or (b<0 and a>0 and c>0) or (c<0 and b>0 and a>0) or (c<0 and b<0 and a<0) :
    print("négatif")
else :
     print("positif")