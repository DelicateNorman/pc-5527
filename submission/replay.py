"""Direct open-chain cosine-mode solver and infinite-chain quadratures."""
from math import pi
import numpy as np
from scipy.integrate import quad
from scipy.fft import dct
def factors(theta,sigma=1):
    omega=np.sqrt(1+.8*np.sin(theta/2)**2)
    a=np.exp(-(sigma*(omega-1))**2/4)
    b=np.exp(-(sigma*(omega+1))**2/4)
    return (a+b)**2,(a-b)**2
q=pi/50
f0=factors(0)[0]
B=lambda t:sum(factors(t))/2
bulk=B(q)
res=2*pi/q**2*quad(B,0,q)[0]
print('EDA, complete bulk and electric-only total limit',f0,bulk,res)
def powers(N,qq=q):
    m=np.arange(N)-(N-1)/2
    # anchored local profile and the common-origin line integral
    s=m*qq
    w=np.exp(1j*s/2)*np.sinc(s/(2*pi))
    def value(v):
        f,g=factors(pi*np.arange(N)/N)
        z=dct(v,type=2,norm='ortho')
        return np.mean(f*z.real**2+g*z.imag**2)
    return value(np.exp(1j*s)),value(w)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('requires assertions')
    for N in (1,10,25,50,75,100,200,500,1000,5000,50000,50001):
        E,H=powers(N)
        print(N,E,H,N*H)
        if N>40000:
            assert abs(N*H/res-1)<.001 and abs(E-bulk)<2e-5
    for Q in (.5,pi,2*pi,4*pi,10*pi):
        x=np.linspace(-Q/2,Q/2,10001)
        vals=[]
        for mode in ['local','electric']:
            def integrand(t):
                w=np.exp(1j*t) if mode=='local' else np.exp(1j*t/2)*np.sinc(t/(2*pi))
                return f0*w.real**2+factors(0)[1]*w.imag**2
            vals.append(quad(integrand,-Q/2,Q/2)[0]/Q)
        for N in [2001,4000]:
            z=np.asarray(powers(N,Q/N))
            assert max(abs(z-vals))<5*(Q/N)**2
    print("10 paired finite-size scaling tests passed")
