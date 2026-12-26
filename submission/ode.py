"""Direct integration in positions and in the filled tight-binding valence band."""
import numpy as np
from scipy.integrate import solve_ivp
from math import pi
if not __debug__: raise RuntimeError("assertions needed")
q=pi/50
def profiles(n):
    s=q*(np.arange(n)-(n-1)/2)
    return np.ones(n),np.exp(1j*s),np.sinc(s/(2*pi))*np.exp(1j*s/2)
def pulse(t,w):
    return np.exp(-t*t)*np.real(np.exp(-1j*t)*w)
def oscillator(n,w):
    def rhs(t,y):
        x,v=y[:n],y[n:]
        force=-x+pulse(t,w)
        force[:-1]+=.2*np.diff(x)
        force[1:]-=.2*np.diff(x)
        return np.r_[v,force]
    sol=solve_ivp(rhs,(-9,9),np.zeros(2*n),method='DOP853',atol=1.e-13,rtol=1.e-12)
    assert sol.success
    x,v=np.split(sol.y[:,-1],2)
    return 4*(x@x+v@v+.2*sum(np.diff(x)**2))/(n*pi)
def hopping(n,w):
    h=np.eye(n)*.5+np.eye(n,k=1)*.05+np.eye(n,k=-1)*.05
    def rhs(t,y):
        a,b=np.split(y.reshape(2*n,n),2)
        v=.2/np.sqrt(pi)*pulse(t,w)[:,None]
        return -1j*np.vstack([h@a+v*b,v*a-h@b]).ravel()
    y=np.vstack([np.zeros((n,n)),np.eye(n)]).astype(complex)
    sol=solve_ivp(rhs,(-9,9),y.ravel(),method='DOP853',rtol=1.e-11,atol=1.e-12)
    assert sol.success
    u=sol.y[:,-1].reshape(2*n,n)
    a,b=np.split(u,2)
    assert np.linalg.norm(u.conj().T@u-np.eye(n))<1e-9
    gain=np.trace(a.conj().T@h@a-b.conj().T@h@b+h).real
    scale=np.linalg.norm(w)**2
    assert .8*.053**2*scale<gain<1.2*np.sinh(.2)**2*scale
    return gain/n
for n,E,M in [(10,1.824230937,1.854197493),(75,.978932540,1.216300765),(200,1.135227320,.529821651)]:
    vals=[oscillator(n,w) for w in profiles(n)]
    assert max(abs(np.array(vals)-[1.871094166,E,M]))<1e-8
    print('position integration',n,*vals)
for n in [3,10,31,70,110]:
    w,_,v=profiles(n)
    print("two-band, EDA and electric-only",n,hopping(n,w),hopping(n,v))
# Integrate the transformed canonical momenta with the vector term retained.
# Choose charge and mass one. Gauge A vanishes at t -> -infinity.
from scipy.special import erf
def canonical(n):
    _,full,ray=profiles(n)
    def residual(t):
        primitive=np.sqrt(pi)/2*np.exp(-.25)*(1+erf(t+.5j))
        return -np.real((full-ray)*primitive)
    def rhs(t,y):
        x,p=y[:n],y[n:]
        force=-x+pulse(t,ray)
        force[:-1]+=.2*np.diff(x)
        force[1:]-=.2*np.diff(x)
        return np.r_[p-residual(t),force]
    y=np.r_[np.zeros(n),residual(-9)]
    sol=solve_ivp(rhs,(-9,9),y,method='DOP853',atol=1.e-13,rtol=1.e-12)
    assert sol.success
    x,p=np.split(sol.y[:,-1],2)
    v=p-residual(9)
    value=4*(x@x+v@v+.2*sum(np.diff(x)**2))/(n*pi)
    wrong=4*(x@x+p@p+.2*sum(np.diff(x)**2))/(n*pi)
    assert abs(value-oscillator(n,full))<1e-9
    assert abs(value-wrong)>.001
    print('canonical PZW, mechanical and wrong canonical-only energies',n,value,wrong)
for n in (25,75,100):canonical(n)
