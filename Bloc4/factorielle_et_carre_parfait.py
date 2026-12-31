def factorielle(n):
    f=1
    for i in range (1,n) :
        i+=1
        f=f*i
    return f

def est_carre_parfait(nombre):
    
    for i in range (0,nombre):
        i+=1
        c=nombre//i
        if nombre == c*c:
           r=True
           break
        else : 
            r=False
    return r
           
   
print (factorielle(5))
print(est_carre_parfait(49))