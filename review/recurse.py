# Cross-check: constructions vs brute-force sets (independent of author's code), n = 65..N
import sys
def carries(a,b):
    c=0; carry=0
    while a or b or carry:
        s=(a&1)+(b&1)+carry
        carry=1 if s>=2 else 0
        c+=carry; a>>=1; b>>=1
    return c
N=int(sys.argv[1])
S={1:{1}}
for n in range(2,N+1):
    s=set()
    for i in range(1,n//2+1):
        for a in S[i]:
            for b in S[n-i]:
                s.add(a+b+carries(a,b))
    S[n]=s
def pieces(n,j):
    t=2*n+j; L=t.bit_length()-1; e=t-(1<<L)
    if j==-1: return (1,1),(n-1,2*n-2)
    if e==0:
        da,db={0:(-1,-1),2:(-1,1),4:(1,1)}[j]
        a=2**(L-1)+3; b=2**(L-1)-5
        return ((a-da)//2,a),((b-db)//2,b)
    if e<=22:
        return (2**(L-2),2**(L-1)),((2**(L-1)+e-j)//2,2**(L-1)+e-1)
    return (2**(L-1),2**L),((e-j)//2,e)
for n in range(65,N+1):
    for j in range(-1,6):
        (i,a),(k,b)=pieces(n,j)
        assert i+k==n and a in S[i] and b in S[k] and a+b+carries(a,b)==2*n+j and 2*n+j in S[n],(n,j)
print("constructed pieces are genuinely in brute-force S(i), S(k) for n=65..",N)
for n0 in range(9,70):
    ok=True
    for n in range(n0,N+1):
        for j in range(-1,6):
            (i,a),(k,b)=pieces(n,j)
            good=i+k==n and all((m==1 and x==1) or (9<=m<n and -1<=x-2*m<=5) for m,x in ((i,a),(k,b))) and a+b+carries(a,b)==2*n+j
            if not good: ok=False;break
        if not ok: break
    if ok: print("constructions formally valid (block>=9, offsets ok) for all n from",n0,"to",N); break
# is threshold 22/23 forced?  Case D needs k>=9 -> e>=23 for j=5; Case C needs e-1<2^(L-1)
# Theorem 1 / Cor 4 counterexample search summary
print("Thm1 violations up to",N,":",[n for n in S if min(S[n])<2*n-1])
allv=set().union(*S.values())
print("unreachable below",2*N-1,":",[v for v in range(1,2*N-1) if v not in allv])
