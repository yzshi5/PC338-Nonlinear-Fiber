"""Finite random-phase law and a rational forecast check. No simulation inputs."""
from pathlib import Path
import math
import hashlib
from fractions import Fraction as Q
import json
from flint import arb as A, ctx
import numpy as np


ctx.prec=384
ROOT=Path(__file__).resolve().parent
S=[8,12,16,20,24]
T=10**9
def binval(x):
    a=(x*T+A(1)/2).floor().unique_fmpz()
    if a is None: raise ArithmeticError('uncertain rounding')
    return int(a)
def weights():
    raw=[(-A(m*m)/2048).exp() for m in range(-256,257)]
    total=sum(raw)
    return [u/total for u in raw]
def truncation_bound(p,N):
    # Constants and proof in launch_appendix.md. Positive factors on [0,V].
    h,V=60,80
    assert max(p)*V<1 and sum(x.sqrt() for x in p)**2<161
    M=A(-h).exp()
    for x in p:
        t=h*x
        M/=1-t+t*t/4-t**3/36
    assert M<82000
    tail=A(4*V)/117
    for j in range(-60,61): tail/= (A.pi()**2*p[j+256]*V).sqrt().sqrt()
    assert tail<A('2e-22')
    assert N<=h
    dens=M*(A(math.factorial(N+1))/h**(N+1)+A(math.factorial(N))/h**N)+A(-h).exp()+tail
    err=161*dens+M*(-A(161)/2).exp()
    assert err<A('6e-18')
    return err,M,tail
def theoretical():
    p=weights(); N=54
    power=[sum(t**j for t in p) for j in range(N+1)]
    g=[A(0),A(1)]; a=[A(1),A(0)]
    for n in range(2,N+1):
        g.append(-sum(g[i]*g[n-i] for i in range(1,n))/n)
        a.append(sum(g[k]*power[k]*a[n-k] for k in range(2,n+1))/n)
    c=[(-1)**n*math.factorial(n)*u for n,u in enumerate(a)]
    err,M,tail=truncation_bound(p,N)
    target=[]; reference=[]; first=[]
    for s in S:
        v=2*A(s).sqrt()
        b=v*v.bessel_k(1)
        J=[b,b+2*s*v.bessel_k(0)]
        for n in range(2,N+1): J.append(n*J[-1]+s*J[-2])
        L=[sum((-1)**k*math.comb(n,k)*J[k]/math.factorial(k) for k in range(n+1)) for n in range(N+1)]
        total=sum(ci*li for ci,li in zip(c,L))
        forecast=total+A(0,err.upper())
        approx=b-power[2]*s*(b/2-2*v.bessel_k(0))/2
        assert (approx-(b+c[2]*L[2])).contains(0)
        assert forecast<b
        target.append(forecast);reference.append(b);first.append(approx)
    info={'S2':float(power[2]),'S3':float(power[3]),'R2':float(2-power[2]),'R3':float(6-9*power[2]+4*power[3]),
          'B':list(map(float,reference)),'theory':list(map(float,target)),'first_order':list(map(float,first)),
          'enclosures':[str(r) for r in target],'b_ppb':list(map(binval,reference)),'p_ppb':list(map(binval,target)),
          'tail_bound':str(tail),'M_bound':str(M),'uniform_error_bound':str(err)}
    return info,reference
def verify(law,info,baseline):
    def rational(s):
        q=Q(s)
        assert str(q)==s and q>=0 and max(q.numerator,q.denominator)<10**18
        return q
    assert set(law)=={'bessel_weight','exponentials'}
    b=rational(law['bessel_weight']); w=[];m=[]
    assert len(law['exponentials'])<=4
    for el in law['exponentials']:
        assert set(el)=={'weight','mean'}
        w.append(rational(el['weight'])); m.append(rational(el['mean']))
        assert w[-1]>0 and Q(1,16)<=m[-1]<=16
    assert b+sum(w)==1 and b+sum(x*y for x,y in zip(w,m))==1
    def Afrom(q):return A(q.numerator)/q.denominator
    calc=[Afrom(b)*bb+sum(Afrom(u)*(-A(s)/Afrom(v)).exp() for u,v in zip(w,m)) for s,bb in zip(S,baseline)]
    assert list(map(binval,calc))==info['p_ppb']
    return list(map(float,calc))
if __name__=='__main__':
    data,_=theoretical()
    current=json.loads((ROOT/'prediction.json').read_text())
    for key in ['b_ppb','p_ppb','theory','B','R2','S2']:
        assert current[key]==data[key],key
    print('Launch calculation verified')
