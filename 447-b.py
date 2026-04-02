string_s = input()
n = len(string_s)
count = 0
max_count = 0

for i in range(n):
    for j in range(n):
        if string_s[i] == string_s[j]:
            count += 1

        if max_count < count:
            max_count = count
    
    count = 0


new_string = ""
for i in range(n):
    count = 0
    for j in range(n):
        if  string_s[i] == string_s[j]:
            count += 1

    if count != max_count:
        new_string += string_s[i]

print(new_string)