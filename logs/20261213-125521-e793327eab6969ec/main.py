a = list(map(int, input().split()))

for i in a:
  for j in a:
    if i > j:
      print('Tang')