cap = int(input())
peo = int(input())
q = list(map(int,input().split()))
total = 0
pin = 0
for i in q:
    if(total+i>cap):
        print(pin,total,"WAITING",peo-pin)
        break
    total+=i
    pin+=1
else:
    print("ALL IN",peo-pin)