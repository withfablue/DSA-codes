# Recursion sum of digits

def sumofDigits(n):
    assert n>=0 and int(n)==n, 'Positive integer only'
    if n==0:
        return 0
    return int(n%10) + sumofDigits(int(n//10))


print(sumofDigits(126))
print(sumofDigits(-113))
print(sumofDigits(122.3))
