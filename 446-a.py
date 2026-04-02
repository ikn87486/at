name_arr = input()
n = len(name_arr)

print("Of",end="")
print(name_arr[0].lower(),end="")

for i in range(1,n):
    print(name_arr[i],end="")