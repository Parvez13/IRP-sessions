def butterfly(n):
    for i in range(1,n+1):
        print("* "*i + "    "*(n-i) +("* "*i))
    for j in range(n,0,-1):
        print("* " * j + "    " * (n - j) + ("* " * j))

butterfly(5)