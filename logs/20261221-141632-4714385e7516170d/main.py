
A = int(input())
if A == 0:
  print('Nhap so nguyen duong')
else: 
  a, b = 1, 1
  check = 1
  while b <= A:
    a, b = b, a+b
    check += 1
  
  print(a, check)



