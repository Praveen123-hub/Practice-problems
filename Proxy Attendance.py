n = int(input())
rolls = list(map(int,input().split()))
pr= []
proxy = 0
for r in rolls:
    if 1<=r<=n and r not in pr:
        pr.append(r)
    else:
        proxy = proxy+1
absent = []
for i in range(1,n+1):
    if i not in pr:
        absent.append(str(i))
if len(absent)>0:
    print("Absent:"," ".join(absent))
else:
    print("Absent:none")
print("Proxy:",proxy)