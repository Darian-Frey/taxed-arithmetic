import csv,sys,random
def carries(a,b):
    c=0; carry=0
    while a or b or carry:
        s=(a&1)+(b&1)+carry
        carry=1 if s>=2 else 0
        c+=carry; a>>=1; b>>=1
    return c
# F1, F2 and popcount identity randomised
for _ in range(200000):
    a=random.getrandbits(random.randint(1,70))+1; b=random.getrandbits(random.randint(1,70))+1
    if a&b==0: assert carries(a,b)==0
    if a&1 and b&1: assert carries(a,b)>=1
    assert carries(a,b)==bin(a).count('1')+bin(b).count('1')-bin(a+b).count('1')
N=int(sys.argv[1]); S={1:{1}}
for n in range(2,N+1):
    S[n]={a+b+carries(a,b) for i in range(1,n//2+1) for a in S[i] for b in S[n-i]}
bad=0
for r in csv.DictReader(open(sys.argv[2])):
    n=int(r['n'])
    if n>N: continue
    s=S[n]; holes=[x for x in range(min(s),max(s)+1) if x not in s]
    if (int(r['size']),int(r['min']),int(r['max']))!=(len(s),min(s),max(s)) or r['holes'].split()!=[str(h) for h in holes]:
        bad+=1; print("MISMATCH",n)
print("rows compared up to",N,"mismatches",bad)
