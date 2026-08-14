#Greatest Common Divisor with Recursion

def gcd(a,b):
    assert int(a)==a and int(b)==b, 'Integers only'
    if a < 0:
        a = -1*a
    if b < 0:
        b = -1*b
    if b==0:
        return a
    return gcd(b, a%b)

print(gcd(48,-18))
print(gcd(48,6.6))