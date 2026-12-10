n = list(map(int, input().split()))
a = []
for x in n:
  if x not in n:
    a.append(x)

print(a)
