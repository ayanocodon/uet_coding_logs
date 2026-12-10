n = tuple(map(int, input().split()))

k = int(input())

if len(n) > 0:
  k %= len(n)
  kq = n[k:] + n[:k]

else:
  kq = n

print(kq)