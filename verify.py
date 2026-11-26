"""Exact P8 quantum-walk uniform-average-mixing certificate. Python >=3.8."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial


# Coefficient vectors of eigenvalues theta_r in the basis (x, x^2-2, 1).
V = [(1,1,0),(1,0,0),(0,0,1),(0,1,0),(0,-1,0),(0,0,-1),
     (-1,0,0),(-1,-1,0)]
TWICE_T = [0,2,3,5,6,8,9,12,13,15,16,19,20,22,23,30,31]
SCALE = 10**13


def require(p):
    if not p:
        raise ArithmeticError("certificate assertion failed")


def gaps():
    wanted = {}
    for r, s in combinations(range(8), 2):
        a = tuple(i-j for i,j in zip(V[r],V[s]))
        a = min(a, tuple(-v for v in a))
        target = F(0) if (s-r)%2 else -F(1,8)
        require(wanted.setdefault(a, target) == target)
    require(len(wanted) == 16)
    return wanted


def isolate_x():
    lo, hi = F(3,2), F(8,5)
    def f(a):
        return a**3-3*a+1
    require(f(lo)<0<f(hi))
    for _ in range(60):
        m = (lo+hi)/2
        if f(m) < 0: lo=m
        else: hi=m
    require(hi-lo < F(1,10**18))
    return (lo+hi)/2


def tidy(v):
    # Projection to [-1,1] and rounding down onto a rational lattice.
    return F(min(SCALE, max(-SCALE, (v*SCALE).__floor__())), SCALE)


def cos_surrogate(angle):
    u = angle/64
    require(abs(u)<=1)
    z = tidy(sum((-1)**i*u**(2*i)/factorial(2*i) for i in range(8)))
    for _ in range(6):
        z=tidy(2*z*z-1)
    return z


def inverse(A):
    n=len(A)
    R=[list(row)+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if R[k][i])
        R[i],R[k]=R[k],R[i]
        p=R[i][i]
        R[i]=[t/p for t in R[i]]
        for k in range(n):
            if k!=i:
                p=R[k][i]
                if p:
                    R[k]=[u-p*v for u,v in zip(R[k],R[i])]
    return [r[n:] for r in R]


def check_real_time(w):
    x=isolate_x()
    # Each coordinate difference has |a|,|b|<=2, and x,x_hat<8/5:
    # error in angle <= 16*(2+2*16/5)*1e-18 < 2e-16.
    angle_error=F(2,10**16)
    # cos Taylor expansion through deg 15 (its odd coefficient vanishes).
    # Projection is nonexpansive; each doubling on [-1,1] is 4-Lipschitz.
    entry_error=angle_error+4**6*(F(1,factorial(16))+F(1,SCALE)) + sum(4**i for i in range(6))*F(1,SCALE)
    require(entry_error < F(1,10**8))
    A = [[F(1)]*17]
    for a,b,c in w:
        require(abs(a)<=2 and abs(b)<=2)
        freq = a*x+b*(x*x-2)+c
        A.append([cos_surrogate(freq*h/2) for h in TWICE_T])
    R=inverse(A)
    B=[F(1)]+list(w.values())
    p=[sum(u*v for u,v in zip(row,B)) for row in R]
    norm=max(sum(map(abs,row)) for row in R)
    pmin=min(p); pnorm=max(map(abs,p))
    require(norm<7 and pmin>F(9,1000) and pnorm<1)
    # With E=A_exact-A, k bounds ||R E||_infty.
    k=norm*17*entry_error
    correction=k*pnorm/(1-k)
    require(0<k<1 and correction<F(1,100000) and pmin>correction)
    print("physical times=17; ||R||_inf < 7; min surrogate weight > 9/1000;"
          " max exact-weight correction < 1/100000; all weights positive")


def check_torus(w):
    grid=list(product(range(6), repeat=3))
    cos2=[2,1,-1,-2,-1,1]
    weight={g:5 for g in grid}   # denominator 1728
    for g in [(0,3,0),(3,0,0),(3,3,0)]: weight[g]+=72
    for g in [(1,1,2),(1,4,2),(2,5,4)]: weight[g]+=144
    require(sum(weight.values())==1728 and min(weight.values())>0)
    chars=set()
    for a,target in w.items():
        u=tuple(v%6 for v in a); nu=tuple(-v%6 for v in a)
        require(u!=nu and (0,0,0) not in (u,nu) and u not in chars and nu not in chars)
        chars.update([u,nu])
        exact=F(sum(weight[g]*cos2[sum(i*j for i,j in zip(g,a))%6] for g in grid),3456)
        require(exact == target)
    print("torus points=216; gap characters up to sign=16; exact prescribed moments verified")


if __name__ == "__main__":
    w=gaps()
    check_real_time(w)
    check_torus(w)
