"""Independent strong-field checks. Time-splitting in coordinate basis."""
import numpy as np
from scipy.fft import dst
from scipy.integrate import solve_ivp
def gain(n,M,q,steps):
    dt=12/steps
    x=np.arange(n)-(n-1)/2
    r=q*x/2
    w=np.sinc(r/np.pi)*np.exp(1j*r)
    k=.5+.2*np.cos(np.pi*np.arange(1,n+1)/(n+1))
    e=np.exp(-1j*k*dt)[:,None]
    psi=np.zeros((2,n,n),complex)
    psi[1]=np.eye(n)
    for t in (np.arange(steps)+.5)*dt-6:
        a=(M/np.sqrt(np.pi)*dt*np.exp(-t*t)*(np.exp(-1j*t)*w).real)[:,None]
        psi=np.cos(a)*psi-1j*np.sin(a)*psi[::-1]
        psi=dst(psi,type=1,norm='ortho',axis=1)
        psi[0]*=e
        psi[1]*=e.conj()
        psi=dst(psi,type=1,norm='ortho',axis=1)
    assert np.linalg.norm(psi[0].conj().T@psi[0]+psi[1].conj().T@psi[1]-np.eye(n))<2e-10
    vk=dst(psi,type=1,norm='ortho',axis=1)
    return k@(np.sum(abs(vk[0])**2,axis=1)+1-np.sum(abs(vk[1])**2,axis=1))
M=np.pi
q=.9*np.pi
vals=[]
for n in [9,10,31,32,63,64]:
    a,b,c=[gain(n,M,q,t) for t in [120,240,480]]
    v1=(4*b-a)/3
    v2=(4*c-b)/3
    assert abs(v1-v2)<6e-5
    vals.append(v2)
    print(n,round(v2,8),round(abs(v1-v2),8))
assert abs(vals[-1]-vals[-2])>.3
nu=np.linspace(.6,1.4,401)
def slope(t,p):
    P=p.reshape(2,-1)
    v=M*np.exp(-t*t)/np.sqrt(np.pi)*np.cos(t)*np.exp(1j*t*nu)
    return -1j*np.vstack([v*P[1],v.conj()*P[0]]).ravel()
p=np.zeros((2,len(nu)),complex)
p[1]=1
a=solve_ivp(slope,(-7,7),p.ravel(),method='DOP853',rtol=1e-11,atol=1e-13)
v=abs(a.y[:len(nu),-1])
print('Uniform transition range',round(v.min(),8),round(v.max(),8))
assert v.max()>.1
for n in (10,40,100):
    Y=4*np.pi*n
    c=M*M/(np.sqrt(np.pi)*Y)
    r=np.exp(.25)*c/(1-c)
    assert r<.1
    print('Tail/leading bound at Y/(4pi)=',n,round(r,8))
