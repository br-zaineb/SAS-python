def factorielle(n):
    f=1
    for i in range (1,n) :
        i+=1
        f=f*i
    return f

def est_carre_parfait(nombre):
    if nombre==0 or nombre==1:
        r=True
               
    for i in range (1,nombre):
        c=nombre//i
        i+=1
        
        if nombre == c*c:
           r=True
           break
        else : 
            r=False
    return r
           
   
print (factorielle(0))
print(est_carre_parfait(1))