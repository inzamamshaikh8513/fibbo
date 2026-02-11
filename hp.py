def fibbonacci(n):
  a=1
  b=2
  for _ in range(n):

    a,b = b, a + b

fibbonacci(10)    