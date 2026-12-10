n = list(map(int, input().split()))
a = []
for x in n:
  if x not in a:
    a.append(x)

print(a)
