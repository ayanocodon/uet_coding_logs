n = int(input())

i = 2
max = 1
while i**2 <= n:
  if n%i==0:
    max = i
    while n % i == 0:
      n //= i
  i += 1

if n > 1:
  max = n

print(max)