a = input().split()
t,s,p,c,iv,v=0,0,0,0,0,0
for i in a:
    if(i=="T"):
        t+=1
    elif(i=="S"):
        s+=1
    elif(i=="P"):
        p+=1
    elif(i=="C"):
        c+=1
    elif(i=="V"):
            v+=1
    else:
        iv+=1
print("Invalid choices : ",iv)
print("Total codes : ",(t*10)+(c*15)+(s*12)+(v*8)+(p*20))