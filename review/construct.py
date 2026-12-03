# Independent test of the four constructions of Theorem 2, written from the text of THEOREMS.md.
import random, sys
from fractions import Fraction
def carries(a,b):
    c=0; carry=0
    while a or b or carry:
        s=(a&1)+(b&1)+carry
        carry=1 if s>=2 else 0
        c+=carry; a>>=1; b>>=1
    return c
def op(a,b): return a+b+carries(a,b)
def floorlog2(t):
    L=0
    while (1<<(L+1))<=t: L+=1
    return L
stats={}
def construct(n,j):
    """returns case, expected carries, (i,a,da), (k,b,db) with block sizes as Fractions"""
    t=2*n+j; L=floorlog2(t); e=t-(1<<L)
    assert L>=7 and 0<=e<(1<<L)
    assert (e-j)%2==0
    if j==-1:
        return 'A',0,(Fraction(1),1,None),(Fraction(n-1),2*n-2,0),L,e
    if e==0:
        assert j in (0,2,4)
        da,db={0:(-1,-1),2:(-1,1),4:(1,1)}[j]
        a=(1<<(L-1))+3; b=(1<<(L-1))-5
        return 'B',2,(Fraction(a-da,2),a,da),(Fraction(b-db,2),b,db),L,e
    if e<=22:
        a=1<<(L-1); b=(1<<(L-1))+e-1
        return 'C',1,(Fraction(1<<(L-2)),a,0),(Fraction((1<<(L-1))+e-j,2),b,j-1),L,e
    a=1<<L; b=e
    return 'D',0,(Fraction(1<<(L-1)),a,0),(Fraction(e-j,2),b,j),L,e
def test(n):
    out=[]
    for j in range(-1,6):
        case,cexp,(i,a,da),(k,b,db),L,e=construct(n,j)
        t=2*n+j
        assert carries(a,b)==cexp,(n,j,case)
        assert op(a,b)==t,(n,j,case)
        assert i.denominator==1 and k.denominator==1,(n,j,case)
        i=int(i);k=int(k)
        assert i+k==n,(n,j,case)
        for m,x,d in ((i,a,da),(k,b,db)):
            assert 1<=m<n,(n,j,case,m)
            if m==1: assert x==1 and case=='A'
            else:
                assert m>=9,(n,j,case,m)
                assert x-2*m==d and -1<=d<=5,(n,j,case,m,x)
        key=(case,)
        s=stats.setdefault(case,{'cnt':0,'minblock':None,'minL':None,'es':set()})
        s['cnt']+=1
        mb=min(m for m in (i,k) if m!=1)
        s['minblock']=mb if s['minblock'] is None else min(s['minblock'],mb)
        s['minL']=L if s['minL'] is None else min(s['minL'],L)
        if len(s['es'])<60 or e in (0,1,22,23) or e==(1<<L)-1: 
            if e<=30 or e==(1<<L)-1: s['es'].add(e if e<=30 else 'max')
        out.append((j,(i,a),(k,b)))
    return out
# (1) exhaustive range
N=int(sys.argv[1]) if len(sys.argv)>1 else 2_000_000
for n in range(65,N+1): test(n)
print("exhaustive 65..",N,"ok")
# (2) every n with 2n+j within distance 60 of a power of two, L up to 600
for L in range(7,601):
    for d in range(-70,71):
        for base in (1<<L, (1<<L)//2):
            n=base+d
            if n>64: test(n)
# top of range e = 2^L - 1 etc
for L in range(7,601):
    for t in ((1<<(L+1))-1,(1<<(L+1))-2,(1<<L)+22,(1<<L)+23,(1<<L)+1,(1<<L)):
        for j in range(-1,6):
            if (t-j)%2==0:
                n=(t-j)//2
                if n>64: test(n)
print("power-of-two neighbourhoods L<=600 ok")
random.seed(20261202)
NR=int(sys.argv[2]) if len(sys.argv)>2 else 300000
for _ in range(NR):
    bits=random.randint(8,3000)
    n=random.getrandbits(bits)|(1<<(bits-1))
    test(n)
print(NR,"random n up to 2^3000 ok")
for c,s in sorted(stats.items()):
    print(c,s['cnt'],"min non-1 block:",s['minblock'],"min L:",s['minL'],"e seen (<=30/max):",sorted(map(str,s['es'])))
