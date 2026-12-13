a = list(map(int, input().split()))

b = list(map(int, input().split()))

c = []
d = []

for i in a:
  for j in b:
    if i == j:
      c.append(i)
    if i in c:
      d.append(i)

print(c)