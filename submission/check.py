"""Ball arithmetic for oscillator and hopping-chain inequalities."""
from flint import arb, acb, ctx
ctx.prec=150
pi=arb.pi()
q=pi/50
def need(x):
    if not x: raise ArithmeticError
def AB(t):
    w=(1+arb('.8')*(t/2).sin()**2).sqrt()
    a=(-(w-1)**2/4).exp()
    b=(-(w+1)**2/4).exp()
    return (a+b)**2,(a-b)**2
# B is entire in w squared. Integration proceeds in the strip where
# the principal square root is analytic.
def integrand(t,analytic):
    z=(1+arb('.8')*(t/2).sin()**2).sqrt(analytic=analytic)
    return (-(z-1)**2/2).exp()+(-(z+1)**2/2).exp()
bulk=sum(AB(q))/2
eda=AB(arb(0))[0]
total=(2*pi/q**2*acb.integral(integrand,0,q)).real
def center(x,y,digits):
    need(abs(x-arb(y))<arb(10)**(-digits)/2)
center(eda,'1.871094',6)
center(bulk,'1.135228',6)
center(total,'113.529967',6)
print("bulk controls",eda.str(9),bulk.str(9),total.str(10))
def finite(N):
    m=[arb(2*j+1-N)/2 for j in range(N)]
    s=[q*x for x in m]
    f=[[(x.cos(),x.sin()) for x in s],
       [((x.sin()/x,(1-x.cos())/x) if 2*j+1!=N else (arb(1),arb(0))) for j,x in enumerate(s)]]
    out=[arb(0),arb(0)]
    for l in range(N):
        t=pi*l/N
        u=[(t*arb(2*j+1)/2).cos() for j in range(N)]
        a,b=AB(t)
        for p in range(2):
            y=sum(v*x[0] for x,v in zip(f[p],u))
            z=sum(v*x[1] for x,v in zip(f[p],u))
            out[p]+=(1 if l==0 else 2)*(a*y*y+b*z*z)/N**2
    return out
rows=[(1,'1.871094','1.871094'),(10,'1.824231','1.854197'),(25,'1.604124','1.768478'),
      (50,'1.135237','1.512100'),(75,'0.978933','1.216301'),
      (100,'1.135226','0.973387'),(200,'1.135227','0.529822')]
for n,x,y in rows:
    a,b=finite(n)
    center(a,x,6);center(b,y,6)
    print(n,a.str(9),b.str(9))
M=arb('.2')
low=(M/2)*((-arb('.01')).exp()-(-arb('.81')).exp())-(M.sinh()-M)
need(low>arb('.053'))
print("hopping-chain lower amplitude constant",low.str(8))
for bad in [lambda: center(bulk,'1.871094',6),
            lambda: center(total,'56.764983',6),
            lambda: center(b,'1.135227',6),
            lambda: need(low>arb('.055'))]:
    try:bad()
    except ArithmeticError:continue
    raise ArithmeticError('bad record accepted')
print("four altered claims rejected")
