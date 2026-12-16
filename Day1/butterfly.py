
def printButterflyPattern(self, n):
    # 1. Upper half: rows 1 to n - 1
    for i in range(1, n):
        stars = "*" * i
        spaces = " " * (2 * (n - i) - 1)
        print(stars + spaces + stars)
    
    # 2. Middle row: 2n - 1 stars
    print("*" * (2 * n - 1))
    
    # 3. Lower half: rows n - 1 down to 1
    for i in range(n - 1, 0, -1):
        stars = "*" * i
        spaces = " " * (2 * (n - i) - 1)
        print(stars + spaces + stars)
