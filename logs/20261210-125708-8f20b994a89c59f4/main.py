a = list(map(int, input().split()))
max = 0
kq = None
for i in a:
  count = 0
  for j in a:
    if i == j:
      count += 1
  if count > max or (count == max and (kq is None or i < kq)):
    max = count
    kq = i
print(kq)  
  
  