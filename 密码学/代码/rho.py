#a表示初始值
from math import gcd

def factor_rho(n,a):
    b=(a*a+1)%n
    d=gcd(a-b,n)
    while d==1:
        a=(a*a+1)%n
        b=(b*b+1)%n
        b=(b*b+1)%n
        d=gcd(a-b,n)
    if d==n:
        print('fail')
    else:
        print(d)
factor_rho(32987598374983274982374982343878373,2)