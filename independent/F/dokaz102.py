"""Exact separating inequalities for the reduction of F3.
python dokaz102.py make  # create and verify
python dokaz102.py       # verify with integer arithmetic
"""
import sys,time,json
import numpy as np
from dokaz import types,ET
from scipy.sparse import hstack,vstack,csr_matrix,coo_matrix
from scipy.optimize import linprog
def reduce(a,b,mode):
    c=102-a-b
    X,S=types(a)
    Y,T=types(b)
    Z=[(i,j,c-i-j) for i in range(21) for j in range(21) if 0<=c-i-j<=20]
    W=np.array([list(u)+list(v)+[j] for j,y in enumerate(Y) for u in (y,y[::-1]) for v in Z],dtype=np.int64)
    B=W[:,:3]
    C=W[:,3:6]
    idx=np.arange(3)
    B3=B[:,(idx[:,None]+idx[None,:])%3]
    C3=C[:,(idx[None,:]-idx[:,None])%3]
    eb,tb=ET(B)
    ec,tc=ET(C)
    tables=[]
    for i,x in enumerate(X):
        xx=np.array(x)
        H=B3+C3+xx
        good=(H<=a).all(axis=(1,2))
        if a>=41:
            # There is no crossing plane of size >=40 through a >=16 cell on
            # any plane of maximum size. We may also impose that on B when b=a.
            bad=(H>=40)&((xx>=16)|((b==a)&(B3>=16)))
            good &= ~bad.any(axis=(1,2))
            if mode=='last':
                good &= ((H.max(2)<a)|(H.min(2)==c)).all(axis=1)
        elif mode=='none':
            good &= ((H==40).sum(2)<2).all(axis=1)
        else:
            assert a==b==40
            bad=(H==40)&(xx>=16)&(B3>=16)&(xx+B3>=33)
            good &= ~bad.any(axis=(1,2))
        s=np.where(good)[0]
        if not len(s):continue
        R=H[s]
        er,tr=ET(R.reshape(-1,3))
        diff=((R[:,:,0]-R[:,:,1])%3!=0).sum(axis=1) if mode in ('zero','nonzero') else np.zeros(len(s),dtype=np.int64)
        # columns specifying two slice types followed by seven linear statistics
        tables.append(np.column_stack([np.full(len(s),i),W[s,6],eb[s],tb[s],ec[s],tc[s],
                                     er.reshape(-1,3).sum(1),tr.reshape(-1,3).sum(1),diff]))
    if not tables:
        print('empty',a,b,mode);return
    rows=np.unique(np.vstack(tables),axis=0)
    L=[(S,X)]+([(T,Y)] if mode in ('zero','nonzero') else [])
    Ea,Ta=ET(np.array([[a,b,c]]))
    target=[b*(243-b)//2,b*(b*b-243)//2,c*(243-c)//2,c*(c*c-243)//2,
            31977-int(Ea[0]),493425-int(Ta[0]),243 if mode=='nonzero' else 0]
    key=str(a)+'-'+str(b)+'-'+mode
    if create:
        # Find w with w.M <= 0 per panel, w.rhs >= 1, nonnegative
        # coefficient sum on each entire spectrum.
        m=len(rows)
        blocks=[csr_matrix(rows[:,2:].T)]
        for j,(spectra,xy) in enumerate(L):
            blocks.append(coo_matrix((np.ones(m),(rows[:,j],np.arange(m))),shape=(len(xy),m)))
        M=vstack(blocks,format='csr')
        r=7
        for spectra,xy in L:
            W=np.zeros((M.shape[0],len(spectra)))
            W[r:r+len(xy)]=np.array([[v[x] for v in spectra] for x in xy])
            M=hstack([M,csr_matrix(-W)],format='csr')
            r+=len(xy)
        rhs=np.array(target+[0]*(r-7))
        z=linprog(np.zeros(r),A_ub=vstack([M.T,csr_matrix([-rhs])]),
                  b_ub=np.r_[np.zeros(M.shape[1]),-1.0],bounds=(None,None),method='highs-ds')
        if not z.success:
            print('not separated',key,z.message,flush=True)
            raise RuntimeError(key)
        cert[key]=[int(round(10**10*v)) for v in z.x]
    w=cert[key]
    # The following check is exact, with Python integers.
    dot=lambda v,t:sum(a*b for a,b in zip(v,t))
    low=dot(w[:7],target)
    offsets=[]
    p=7
    for spectra,xy in L:
        part=w[p:p+len(xy)];p+=len(xy);offsets.append(part)
        low+=min(dot(part,[s[x] for x in xy]) for s in spectra)
    assert p==len(w)
    high=121*max(dot(w[:7],r[2:])+sum(v[r[j]] for j,v in enumerate(offsets)) for r in rows.tolist())
    print(key,'panels',len(rows),'lower',low,'upper',high,'gap',low-high,flush=True)
    assert low>high
if __name__=='__main__':
    start=time.perf_counter()
    path='rezultati/dual102.json';create='make' in sys.argv
    cert={} if create else json.load(open(path))
    for a in range(41,46):
        for b in range(a,(102-a+1)//2-1,-1):
            reduce(a,b,'last' if (a,b) in [(41,38),(42,39)] else 'general')
    reduce(40,39,'none')
    for mode in ('zero','nonzero'):
        reduce(40,40,mode)
    if create:json.dump(cert,open(path,'w'),indent=1)
    print('ALL VERIFIED',time.perf_counter()-start)
