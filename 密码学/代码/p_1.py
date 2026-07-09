#B表示上界
from math import gcd

def factor_p_1(n,B):
    a=2
    for j in range(2,B+1):
        a=pow(a, j, n)  # Using Python's built-in pow function with modular exponentiation
        d=gcd(a-1,n)
        if d>1:
            print(d)
            return
factor_p_1(32987598374983274982374982343878373,100000000)
factor_p_1(3666740300357,100000)



          