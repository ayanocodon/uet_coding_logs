def hamming_distance(x, y):
  n = x ^ y
  count = 0
  while n > 0:
    if n % 2 == 1:
      count += 1
    n //= 2
  return count
x, y = map(int, input().split())
print(hamming_distance(x, y))