h,w,n = map(int,input().split())
# print("hwn == ",h,w,n)

for i in range(n):
    d, r_c = map(int,input().split())
    if d == 1:
        result = r_c * w
        h -= r_c
    else:
        result = r_c * h
        w -= r_c
    
    print(result)

    d = 0
    r_c = 0