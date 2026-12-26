"""Exact pi-scaled uniform convolution density at the first alias."""
from fractions import Fraction as F
from math import comb,factorial

def density(r,h,k):
    # scaled y = frequency/pi, support [-h,h]
    return sum((-1)**j*comb(2*r,j)*max(0,2*k+2*r*h-2*h*j)**(2*r-1)
               for j in range(2*r+1))/(factorial(2*r-1)*(2*h)**(2*r))

for h in [F(9,10),F(1,2),F(1,3),F(1,12),F(1,50)]:
    r=int(1/h)+1
    assert density(r-1,h,1)==0
    delta=8*density(r,h,1)
    assert delta>0 and density(r,h,2)==0
    assert delta==8*(r*h-1)**(2*r-1)/(2*h**(2*r)*factorial(2*r-1))
    print(h,r,float(delta))
