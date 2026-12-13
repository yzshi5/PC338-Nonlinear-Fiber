"""Derive the blocked-direction forecast from the old 64 launch pairs only."""
import hashlib
from scipy.special import roots_laguerre
from scipy.optimize import least_squares
from fractions import Fraction as Q
from common import *
from prediction import theoretical,verify
def mixture(p):
    # A mean-preserving quadrature. Fix the second moment at the Bessel reference.
    target=np.r_[1.,1.,2.,p]
    def residual(x):
        w=x[:4];m=x[4:]
        return (np.r_[[w@m**i for i in range(3)],np.exp(-S[:,None]/m)@w]-target)/target
    m,w=roots_laguerre(4)
    sol=least_squares(residual,np.r_[w,m],bounds=(np.r_[np.zeros(4),np.ones(4)/16],np.r_[np.ones(4),np.ones(4)*16]),
                      xtol=2e-15,gtol=2e-15,ftol=2e-15,max_nfev=3000,x_scale='jac')
    if np.max(np.abs(sol.fun))>1e-10: raise ArithmeticError((sol.x,sol.fun))
    D=10**14
    a=[round(float(w)*D) for w in sol.x[:4]]
    a[0]+=D-sum(a)
    v=[round(float(m)*w) for w,m in zip(a,sol.x[4:])]
    v[0]+=D-sum(v)
    return {'bessel_weight':'0','exponentials':[{'weight':str(Q(w,D)),'mean':str(Q(u,w))} for w,u in zip(a,v)]}
def derive(l,r,ctrl):
    # u is the leading eigenvector of the weighted launch-control covariance.
    ev,U=np.linalg.eigh(np.cov(((ctrl-T)*SQ).T))
    u=U[:,-1]/SQ
    if u[0]<0:u=-u
    g=(l-r).mean(0)
    center=((l+r)*.5-ctrl+T-B).mean(0)
    w=proj(center,[g,u])
    return B+w*.5,u,g,center,ev
if __name__=='__main__':
    l,r,ctrl=pilot()
    z,u,g,center,ev=derive(l,r,ctrl)
    print('shift in ppm',1e6*(z-B))
    law=mixture(z);print(law)
    info,base=theoretical()
    meta={'p_ppb':np.floor(z*1.e9+.5).astype(int).tolist(),'b_ppb':info['b_ppb'],'theta':.5,
          'model':z.tolist(),'center':center.tolist(),'launch_fraction':ev[-1]/sum(ev),'grid':g.tolist(),'launch':u.tolist()}
    dest=ROOT/'forecast'/'forecast.json'
    dest.parent.mkdir(exist_ok=True)
    blob=(json.dumps(law,indent=2)+'\n').encode('ascii')
    if dest.exists():
        blob=dest.read_bytes();law=json.loads(blob)
    assert len(blob)<=4096
    meta['encoded']=verify(law,meta,base)
    if not dest.exists():dest.write_bytes(blob)
    meta['forecast_sha256']=hashlib.sha256(blob).hexdigest()
    out=ROOT/'reports/design.json'
    if not out.exists():out.write_text(json.dumps(meta,indent=2)+'\n')
    else:assert json.loads(out.read_text())['p_ppb']==meta['p_ppb']
    print(meta)
