"""Shared definitions for the prospective independent comparison."""
from pathlib import Path
import numpy as np,json
from scipy.stats import t
ROOT=Path(__file__).resolve().parent
PRED=json.loads((ROOT/'prediction.json').read_text())
B=np.array(PRED['B']); T=np.array(PRED['theory']); BPP=np.array(PRED['b_ppb']); BQ=BPP*1e-9
S=np.arange(8,25,4); V=2**np.arange(5);SQ=np.sqrt(V)
GRIDS={24576:256,32768:384,40960:512}
def control(stream,i,grid=4096):
    r=np.random.Generator(np.random.PCG64(np.random.SeedSequence([71259583,stream,i])))
    j=np.arange(-256,257)
    w=np.exp(-2*(j/64.)**2)
    f=np.zeros(grid,dtype=complex)
    f[j]=np.sqrt(w/np.sum(w))*np.exp(2j*np.pi*r.random(513))
    x=np.abs(np.fft.ifft(f)*grid)**2
    return np.exp(-S[:,None]/x[None,:]).mean(axis=1)
def obs(stream,n,count):
    all_y=[];steps=[]
    for i in range(count):
        for fac in (1,2,4):
            h=GRIDS[n]*fac
            filename=ROOT/'results'/f'{stream}_{i:04d}_{n}_{h}_0.25.csv'
            y=np.loadtxt(filename,delimiter=',',skiprows=1)
            assert np.all(y[:,0]==np.arange(0,41,2))
            if (np.abs(y[10:,1:3]-y[0,1:3]).max(0)<=[.0003,.003]).all():break
        else:raise ValueError('drift')
        all_y.append(y);steps.append(h)
    y=np.stack(all_y)
    counts=y[:,10:,7:12].sum(axis=1).astype(np.int64)
    return counts/(11*n),counts,y,steps
def ci(x):
    n=len(x);m=x.mean(axis=0);e=t.ppf(.975,n-1)*x.std(axis=0,ddof=1)/np.sqrt(n)
    return np.stack([m,m-e,m+e],axis=-1)
def brier(q,d):
    return ((d*V)*(d+2*(BQ-q))).sum(-1)*1e12
def pilot():
    l=obs(20,24576,64)[0];r=obs(20,32768,64)[0]
    ctrl=np.stack([control(20,i) for i in range(64)])
    return l,r,ctrl
def proj(m,X):
    u,s,v=np.linalg.svd(np.stack(X,axis=1)*SQ[:,None],full_matrices=False)
    return (np.eye(len(V))-u@u.T)@(m*SQ)/SQ
