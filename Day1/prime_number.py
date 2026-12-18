def check_prime(n):
    if n < 2:
        return "Not Prime"
    
    for i in range(2, int(n**0.5)+1):
        if n%i == 0:
            return 'Not Prime'
    return 'Prime'


print(check_prime(6))

    # inputs = []
    # for i in range(p):
    #     n = int(input(f"Enter number {i + 1}: "))
    #     inputs.append(n)
    #     return inputs