D=int(input("Départ :"))
i=0
while D!=1 :
    i+=1
    if D%2==0:
        D=D//2
    else :
        D=D*3+1
        max=D
        
print (i ,"étapes, max" ,max)   
    
    
