# Independent brute force. Carry counter by explicit column addition.
import sys
def carries(a,b):
    c=0; carry=0
    while a or b or carry:
        s=(a&1)+(b&1)+carry
        carry=1 if s>=2 else 0
        c+=carry
        a>>=1; b>>=1
    return c
def op(a,b): return a+b+carries(a,b)
# sanity: carry counter vs digit-string schoolbook addition
def carries_str(a,b):
    A=bin(a)[2:][::-1]; B=bin(b)[2:][::-1]
    n=max(len(A),len(B))+1; A=A.ljust(n,'0'); B=B.ljust(n,'0')
    cy=0;c=0
    for x,y in zip(A,B):
        s=int(x)+int(y)+cy; cy=s//2; c+=cy
    return c
import random
for _ in range(200000):
    a=random.getrandbits(random.randint(1,80))+1; b=random.getrandbits(random.randint(1,80))+1
    assert carries(a,b)==carries_str(a,b)
N=int(sys.argv[1]) if len(sys.argv)>1 else 70
S={1:{1}}
for n in range(2,N+1):
    s=set()
    for i in range(1,n//2+1):
        for a in S[i]:
            for b in S[n-i]:
                s.add(op(a,b)); 
    S[n]=s
# commutativity used (i<=n/2): op symmetric — verify
for _ in range(10000):
    a=random.randint(1,10**9);b=random.randint(1,10**9); assert op(a,b)==op(b,a)
print("minima n<=8:",[min(S[n]) for n in range(1,9)])
for n in range(1,9): print(n,sorted(S[n]))
# Thm1
bad=[n for n in range(1,N+1) if min(S[n])<2*n-1]; print("Thm1 violations:",bad)
# Thm2 base
W=lambda n:set(range(2*n-1,2*n+6))
fail=[(n,sorted(W(n)-S[n])) for n in range(1,N+1) if not W(n)<=S[n]]
print("window failures (all n<=N):",fail)
print("minima != 2n-1:",[(n,min(S[n])) for n in range(1,N+1) if min(S[n])!=2*n-1])
allv=set().union(*S.values())
print("values <17:",sorted(v for v in allv if v<17))
M=2*N-1
print("missing positive ints below",M,":",[v for v in range(1,M) if v not in allv])
print("sizes:",[len(S[n]) for n in (10,20,40,N)], "max",max(S[N]))
# how far does the window extend beyond +5?  first gap above 2n-1
import json
gaps={}
for n in range(9,N+1):
    x=2*n-1
    while x in S[n]: x+=1
    gaps[n]=x-2*n
print("first missing offset per n (9..N):",gaps)
