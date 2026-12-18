from math import gcd, isqrt, prod
from glob import glob


def prime(n):
  d = n - 1
  s = (d & -d).bit_length() - 1
  d >>= s
  for a in range(2, min(n, 38)):
    x = pow(a, d, n)
    if x in (1, n - 1):
      continue
    for _ in range(s - 1):
      x = x * x % n
      if x == n - 1: break
    else: return False
  return True


def factor(n):
  if n % 2 == 0: return 2
  for c in range(1, n):
    x = y = 0
    d = 1
    while d < 2:
      x = (x * x + c) % n
      y = (y * y + c) % n
      y = (y * y + c) % n
      d = gcd(x - y, n)
    if d < n: return d


def factors(n):
  if prime(n): return [n]
  r = isqrt(n)
  if r * r == n: return factors(r) * 2
  d = factor(n)
  return factors(d) + factors(n // d)


def result(n):
  f = factors(n)
  return prod(sum(p ** i for i in range(f.count(p) + 1)) for p in set(f))
path, = glob('/input/*')
numbers = open(path).read().split()[1:]
open('/output/' + path[7:-3] + '.out', 'w').write(
  '\n'.join(str(result(int(n))) for n in numbers))
