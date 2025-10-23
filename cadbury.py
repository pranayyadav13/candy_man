n = 10  # Number of terms to generate
a, b = 0, 1  # Starting values of the series

for _ in range(n):
    print(a, end=' ')
    a, b = b, a + b
c