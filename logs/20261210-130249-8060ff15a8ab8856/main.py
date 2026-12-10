a = input().split()

d1 = {}

for i in range(0, len(a), 2):
    key = a[i]
    value = a[i + 1]
    d1[key] = value

d2 = {}

for key, value in d1.items():
    d2[value] = key

print(new_d)