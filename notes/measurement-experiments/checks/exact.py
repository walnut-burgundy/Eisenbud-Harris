"""Check the mathematics directly with rational arithmetic. No external packages."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

if not __debug__:
    raise RuntimeError("This check requires assertions enabled.")

# Each integer from 0 to 7 names a subset of the three cues.
def below(s, t):
    return s & t == s

def moebius(table):
    return [sum((-1)**((s^t).bit_count())*table[t] for t in range(8) if below(t,s))
            for s in range(8)]

def minimal_ground_sets(table):
    true_rows = [k for k,v in enumerate(table) if v]
    return [k for k in true_rows if not any(j!=k and below(j,k) for j in true_rows)]

for table in product([0,1],repeat=8):
    coefficients = moebius(table)
    assert tuple(sum(coefficients[t] for t in range(8) if below(t,s)) for s in range(8)) == table
veto = [int(bool(k & 4 or (k & 3)==3)) for k in range(8)]
assert minimal_ground_sets(veto) == [3,4] and moebius(veto)==[0,0,0,1,1,0,0,-1]
assert moebius([0]+[1]*7)[7] == moebius([0]*7+[1])[7] == 1
print("PASS all 256 binary verdict tables reconstructed. Veto supports 011 and 100.")
# Fixing a raw monomial's active bit to zero kills it. Fixing to one deletes that bit.
# The Walsh sign basis is preserved by flips up to sign. Count subsets closed under clamps.
subspaces = 0
for mask in range(256):
    family = {i for i in range(8) if mask & (1<<i)}
    if all((i & ~j) in family for i in family for j in [1,2,4]):
        subspaces += 1
assert subspaces==20
print("PASS 20 downward-closed families among 256, counting the zero subspace.")

cells = list(product([0,1],repeat=3))
def check_margins(mass):
    assert min(mass)>=0 and sum(mass)==1
    for i,j in combinations(range(3),2):
        actual = [sum(m for row,m in zip(cells,mass) if (row[i],row[j])==pair)
                  for pair in product([0,1],repeat=2)]
        assert actual==[F(9,20),F(3,20),F(3,20),F(1,4)]
def pool(mass, rates):
    assert min(rates)>=0 and max(rates)<=100
    return sum(m*r for m,r in zip(mass,rates))

def assignment(weight):
    # Build the actual eight cells by mixing product distributions. No polynomial ideal.
    middle = 5*weight/3
    draws = [(F(0),F(3,5)-3/(20*middle)),
             (middle,3/(20*middle*(1-middle))),
             (F(1),F(2,5)-3/(20*(1-middle)))]
    assert min(m for p,m in draws)>=0 and sum(m for p,m in draws)==1
    mass = [sum(m*prod(p if bit else 1-p for bit in row) for p,m in draws) for row in cells]
    check_margins(mass)
    assert mass[6]*4==weight
    assert sum(m for m,row in zip(mass,cells) if sum(row)>=2)==F(1,4)+weight/2
    return mass

# Rebuild the older hosted rows on the 1/4000 grid by starting from the 110 count.
compatible = 0
observed = []
for count in range(601):
    single = 600-count
    mass = [F(n,4000) for n in (1200+count,single,single,count,single,count,count,1000-count)]
    check_margins(mass)
    rates = [10,10,10,10,9,9,0,11]
    residual = 10-pool(mass,rates)
    if count and 0<=residual<=100*mass[6]:
        compatible += 1
        rates[6] = residual/mass[6]
        assert pool(mass,rates)==10
        if count in (150,375,312,520):
            at_least_two = sum(m for row,m in zip(cells,mass) if sum(row)>=2)
            observed.append((count,(rates[6]-10)*count,4000*at_least_two))
assert compatible==564
assert observed==[(150,-250,1300),(312,-88,1624),(375,-25,1750),(520,120,2040)]
print("PASS previous example. 601 tables, 564 compatible. All four published rows checked.")

# Every constraint is a*d+b*e <= c. Intersect every pair of boundary lines
# and keep only feasible points. The rate box makes each polygon bounded.
low, high = F(3,20), F(3,8)
def vertices(ascending, first=None):
    left, right = (low,high) if ascending else (high,low)
    planes = [(1,0,90),(0,1,90),(-1,0,10),(0,-1,10),
              (left,1-left,0),(-right,right-1,-1)]
    if first is not None:
        planes += [(first,1-first,0),(-first,first-1,0)]
    points=set()
    for (a,b,c),(p,q,r) in combinations(planes,2):
        det=a*q-p*b
        if not det:
            continue
        d=F(c*q-r*b,det)
        e=F(a*r-p*c,det)
        if all(u*d+v*e<=w for u,v,w in planes):
            points.add((d,e))
    return sorted(points)

def check_world(x,y,d,e):
    rates=[10,10,10,10,9,9,10+d,10+e]
    assert x!=y
    assert pool(assignment(x),rates)==F(197,20)
    assert pool(assignment(y),rates)==F(101,10)
    assert moebius(rates)[7] == e-d != 0

worlds = set()
def intervals(first=None):
    answer=[]
    for orientation in [False,True]:
        points = vertices(orientation,first)
        for d,e in points:
            assert d!=e and d!=0
            x, y = -e/(d-e),(1-e)/(d-e)
            assert first is None or x==first
            check_world(x,y,d,e)
            worlds.add((x,y,d,e))
        if points:
            answer.append((points[0][0],points[-1][0]))
    return answer

assert intervals() == [(-10,-F(25,9)),(F(34,9),F(170,3))]
assert intervals(F(1,4)) == [(-10,-F(15,2)),(6,30)]
assert intervals(low)==[(F(34,9),F(170,3))]
assert intervals(high)==[(-10,-F(25,9))]
for first in [None,low,F(5,22),F(1,4),F(15,44),high]:
    label = "hidden" if first is None else str(F(1,4)+first/2)
    print("J1",label,"  feasible d", " U ".join(f"[{a},{b}]" for a,b in intervals(first)))
assert len(intervals(F(5,22)))==len(intervals(F(15,44)))==2
assert intervals(F(5,22))[0]==(-10,-10)
assert intervals(F(15,44))[1]==(F(58,3),F(58,3))
for first in sorted(set([low+i*(high-low)/400 for i in range(401)]+[F(5,22), F(15,44)])):
    projected = intervals(first)
    assert any(hi<0 for lo,hi in projected) == (first >= F(5,22))
    assert any(lo>0 for lo,hi in projected) == (first <= F(15,44))
print(f"PASS {len(worlds)} distinct vertex witnesses checked via all 8 cells, all 12 margins and both sales totals.")
for x,y,d,e in [(F(1,4),high,6,-2),(F(1,4),low,-F(15,2),F(5,2))]:
    check_world(x,y,d,e)
    print(f"At x={x}, y={y} gives d={d}, e={e} and totals 197/20, 101/10.")
print("PASS exact")
