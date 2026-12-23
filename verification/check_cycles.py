"""K4 assignment calibration, cycle ratios and valid word separation. Python 3.9+."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

vertices = range(4)
edges = list(combinations(vertices, 2))
words = list(product((1, -1), repeat=6))
valid = [tuple(y[i]*y[j] for i,j in edges)
         for y in product((1,-1), repeat=4) if y[0]==1]
# Distinct asymmetric rates, each in [rho/2, rho].
rho = F(1, 50)
a = [F(10+i,1000) for i in range(6)]
b = [F(20-i,1000) for i in range(6)]
d = [1-u-v for u,v in zip(a,b)]
bias = [v-u for u,v in zip(a,b)]

def readout(x, y):
    return prod((1-f if t == r else f)
                for j,(t,r) in enumerate(zip(x,y))
                for f in [a[j] if t == 1 else b[j]])

def cycles():
    # Use nonuniform weights with a fourth-order correlation.
    p = {x: (1 + F(3,5)*x[0]*x[-1])/8 for x in valid}
    assert sum(p.values())==1
    assert all(sum(p[x]*x[i] for x in valid)==0 for i in range(6))
    obs = {y:sum(p[x]*readout(x,y) for x in valid) for y in words}
    assert sum(obs.values())==1
    m = [sum(y[i]*obs[y] for y in words) for i in range(6)]
    assert m==bias
    def moment(c, center):
        return sum(obs[y]*prod(y[j]-center[j] for j in c) for y in words)
    for i,e in enumerate(edges):
        t,u = [{edges.index(pair) for pair in combinations(sorted((*e,k)),2)}
               for k in vertices if k not in e]
        assert t & u == {i}
        def ratio(center):
            return moment(t,center)*moment(u,center)/moment(t^u,center)
        assert ratio(m)==d[i]**2
        assert ratio([0]*6)!=d[i]**2
        assert ((1-d[i]-m[i])/2,(1-d[i]+m[i])/2)==(a[i],b[i])
        for t in (1,-1):
            f = a[i] if t==1 else b[i]
            means = [(1-4*rho)*(r-m[i])/d[i] for r in (t,-t)]
            assert max(map(abs,means))<=1
            assert (1-f)*means[0]+f*means[1]==(1-4*rho)*t
    print("PASS 8 hidden words, 64 reports, 12 directional rates and symmetrization.")
    print("PASS Uncentered cycle ratio fails on every test edge.")

def distance():
    def dist(x,y):
        return sum(r!=s for r,s in zip(x,y))
    assert min(dist(x,y) for x,y in combinations(valid,2))==3
    neighbors = [tuple(-s if j==i else s for j,s in enumerate(x))
                 for x in valid for i in range(6)]
    assert len(set(neighbors))==48 and set(valid).isdisjoint(neighbors)
    # A lone triangle has competing single-bit repairs.
    triangle = [x for x in product((1,-1),repeat=3) if prod(x)==1]
    assert sum(dist(x,(-1,1,1))==1 for x in triangle)==3
    print("PASS All 48 one-error words have unique parents. A triangle alone fails.")

if __name__=='__main__':
    cycles()
    distance()
