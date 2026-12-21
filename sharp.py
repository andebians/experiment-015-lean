"""Exact finite controls for the dimension-independent sharpness argument."""
from math import prod,isqrt
from fractions import Fraction as F
from itertools import combinations,product
if not __debug__: raise RuntimeError('assertions required')

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def linprod(I):
    f=[1]
    for i in I:f=mul(f,[i,1])
    return f
def rank(rows):
    m=[list(map(F,row)) for row in rows]
    n=0
    for j in range(len(m[0])):
        k=next((k for k in range(n,len(m)) if m[k][j]),None)
        if k is None:continue
        m[k],m[n]=m[n],m[k]
        m[n]=[x/m[n][j] for x in m[n]]
        for k in range(n+1,len(m)):
            r=m[k][j]
            if r:m[k]=[a-r*b for a,b in zip(m[k],m[n])]
        n+=1
    return n
def row(x):
    return [1]+list(x)+[a*a for a in x]+[a*b for a,b in combinations(x,2)]
for r in range(1,13):
    I=range(1,r+1)
    modulus=8*prod(i for i in I if i>2 and prime(i))
    p=modulus+1
    while not prime(p):p+=modulus
    roots={}
    for k in range(1,p):
        roots.setdefault(k*k%p,k)
        if len(roots)==(p-1)//2:break
    w=[roots[pow(-i,r+1,p)*pow(prod(j-i for j in I if j!=i),-1,p)%p] for i in I]
    D=linprod(I)
    v=sum(F(a*a,i) for i,a in zip(I,w))
    C=sum(I)
    C+=((int(v)-C)//p+1)*p
    def poly(c):
        f=mul(D,[-c,1])
        for i,a in zip(I,w):
            f=add(f,[a*a*z for z in linprod(j for j in I if j!=i)])
        return f
    if poly(C)[0]%(p*p)==0:C+=p
    f=poly(C)
    assert f[-1]==1 and all(a%p==0 for a in f[:-1]) and f[0]%(p*p)!=0
    assert f[0]<0 and sum(a*C**i for i,a in enumerate(f))>0
    # Rational unit vectors +/- axes and one 3-4-5 vector for every pair.
    X=[[a*int(j==i) for j in I] for i in I for a in [-1,1]]
    X.extend([[F(3*int(k==i)+4*int(k==j),5) for k in I] for i,j in combinations(I,2)])
    assert all(sum(t*t for t in x)==1 for x in X)
    N=(r+1)*(r+2)//2
    assert rank([row(x) for x in X])==N-1==len(X)
    # All sign patterns of Hamming weight at most two.
    Y=[[a*(-1 if i in J else 1) for i,a in zip(I,w)]
       for size in range(3) for J in combinations(I,size)]
    assert rank([row(y) for y in Y])==N-r
    print('r',r,'p',p,'degree',len(f)-1,'ranks',N-1,N-r,'weights',w,'C',C)

# Products of an active sphere or sign box with free coordinates.
# Use origin, +/- axes and pair sums on the free block. For mixed
# terms one needs only the product of two affine bases.
for d in range(1,9):
    I=range(d)
    X=[[a*int(j==i) for j in I] for i in I for a in [-1,1]]
    X.extend([[F(3*int(k==i)+4*int(k==j),5) for k in I] for i,j in combinations(I,2)])
    Y=[[(-1 if i in J else 1) for i in I] for size in range(3) for J in combinations(I,size)]
    for r in range(max(2,d),9):
        J=range(r-d)
        Z=[[0]*len(J)]+[[a*int(j==i) for j in J] for a in [1,-1] for i in J]
        Z.extend([[int(k in ij) for k in J] for ij in combinations(J,2)])
        for U,defect,base in [(X,1,X[::2][:d]+[X[1]]),(Y,d,Y[:d+1])]:
            pts=[x+Z[0] for x in U]+[base[0]+z for z in Z[1:]]
            pts.extend(x+z for x in base[1:] for z in Z[1:r-d+1])
            assert rank([row(x) for x in pts])==(r+1)*(r+2)//2-defect
print('all 35 rank pairs for ambient dimensions 2 through 8 checked')
