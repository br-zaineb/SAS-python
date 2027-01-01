def est_premier(n):
    i=1
    r= False
    while i<=n:
        i+=1
       
        if n ==1:
           r=False
        
        elif n%i!=0 or (i==n and n%i==0):
            r= True

        else :
            r= False 
            break

    return r


def compter_premiers(limite):
  i=0
  for n in range(0, limite+1):
    if est_premier(n) == True:
       i+=1
  return i

print(compter_premiers(100))