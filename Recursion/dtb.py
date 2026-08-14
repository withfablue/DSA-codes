#Decimal to binary with Recursion

def decimalToBinary(n):
    assert int(n)==n, 'integer only'
    if n==0:
        return 0
    return n%2 + 10 * decimalToBinary(int(n//2))

print(decimalToBinary(34))