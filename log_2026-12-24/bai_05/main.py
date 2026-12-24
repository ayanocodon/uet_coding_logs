a = float(input())
b = float(input())

if a == 0 and b == 0:
  print('Vo so nghiem')

if a == 0 and b != 0:
  print('Vo nghiem')
else:
  print(f"{-b/a:.2f}")