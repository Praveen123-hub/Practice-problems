a = input()
if "0" not in a:
    print("ALL LIT")
else:
    c=0
    max_c = 0
    st = 0
    for i in range(len(a)):
        if(int(a[i])==0):
            c+=1
            if(c>max_c):
                max_c = c
                st = (i+1)-c+1
        else:
            c=0
print(max_c,st)