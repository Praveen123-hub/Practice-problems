n = int(input())
v = list(map(int,input().split()))
max_l = 1
max_s = 1
cur_l = 1
cur_s = 1
for i in range(1,n):
    if v[i] > v[i-1]:
        cur_l += 1
        if cur_l> max_l:
            max_l = cur_l
            max_s = cur_s
    else:
        cur_l =1
        cur_s = i+1
print(max_l,max_s)
