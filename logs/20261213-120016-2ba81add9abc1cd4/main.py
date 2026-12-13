t = tuple(map(int, input().split()))
a = []
b = []
for i in t:
  if i%2 == 0:
    a.append(i)
  else:
    b.append(i)
c = tuple(a)
d = tuple(b)
print(c)
print(d)