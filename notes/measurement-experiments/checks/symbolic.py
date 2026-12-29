"""Exact polynomial calculations. Python 3 and SymPy. Independent of the vertex checker."""
from itertools import product
from sympy import QQ, Matrix, Rational as Q, symbols, groebner, expand, simplify, diff, limit, prod, sqrt

if not __debug__:
    raise RuntimeError("This check requires assertions enabled.")

a, b, c = symbols("a b c")
bits = (a, b, c)
cells = list(product([0, 1], repeat=3))
terms = [1, c, b, b*c, a, a*c, a*b, a*b*c]
evaluation = Matrix([[prod(x for x, k in zip(row, mask) if k) for mask in cells]
                     for row in cells])
assert evaluation.det() == 1
recorded = evaluation.copy()
recorded.row_del(6)
assert recorded.rank() == 7
assert recorded.nullspace() == [Matrix([0,0,0,0,0,0,-1,1])]
cube = [x**2-x for x in bits]
missing = a*b*(1-c)
seven = groebner(cube + [missing], *bits, domain=QQ, order="lex")
full = groebner(cube, *bits, domain=QQ, order="lex")
assert seven.reduce(a**9*b**2*c**4)[1] == a*b
assert full.reduce(a**9*b**2*c**4)[1] == a*b*c
pair_rule = 10-a+2*a*b
triple_rule = 10-a+2*a*b*c
assert seven.reduce(pair_rule-triple_rule)[1] == 0
assert full.reduce(pair_rule-triple_rule)[1] == expand(2*missing)
margin_matrix = Matrix([[int(row[i] == first and row[j] == second) for row in cells]
                        for i,j in [(0,1),(0,2),(1,2)]
                        for first,second in product([0,1],repeat=2)])
move = Matrix([1,-1,-1,1,-1,1,1,-1])
assert margin_matrix.rank() == 7 and margin_matrix*move == Matrix.zeros(12,1)
assert move.T*evaluation == Matrix([[0,0,0,0,0,0,0,-1]])
print("Design. det=1. Recorded rank=7. AB=ABC on seven points. Pair-margin kernel checked.")

def eliminate(relations, hidden, observed):
    basis = groebner(relations, *hidden, *observed, order="lex", domain=QQ)
    return [p for p in basis if not p.free_symbols.intersection(hidden)]

p,q,r,u,v,w,t = symbols("p q r u v w t")
path = [u-p*q,v-p*r,t-p*q*r]
triangle = path+[w-q*r]
assert eliminate(path, (p,q,r), (t,u,v)) == []
assert eliminate(triangle,(p,q,r),(t,u,v,w)) == [t**2-u*v*w]
assert Matrix([[1,1,0],[1,0,1],[0,1,1]]).det() == -2
assert Q(1,2)*(Q(1,10)**3+Q(7,10)**3)==Q(43,250) != Q(1,8)
print("Power. Path has zero elimination ideal. Triangle gives t^2 = uvw. Lattice index 2.")

h, d, e, x, y, j = symbols("h d e x y j")
mass = [Q(3,10)+h, Q(3,20)-h, Q(3,20)-h, h, Q(3,20)-h, h, h, Q(1,4)-h]
rates = [10,10,10,10,9,9,10+d,10+e]
assert margin_matrix * Matrix(mass) == Matrix([Q(9,20),Q(3,20),Q(3,20),Q(1,4)]*3)
assert expand(Matrix(mass).dot(Matrix(rates)) - Q(197,20)-h*d-(Q(1,4)-h)*e) == 0
assert (evaluation.inv()*Matrix(rates))[7] == e-d
assert expand(mass[0]*mass[3]-mass[1]*mass[2])==Q(3,5)*(h-Q(3,80))
assert expand(mass[4]*mass[7]-mass[5]*mass[6])==Q(2,5)*(Q(3,32)-h)
assert eliminate([h*(1-d)-Q(1,10),j-Q(1,4)-2*h],(h,),(d,j)) == [expand((d-1)*(j-Q(1,4))+Q(1,5))]
releases = [e+x*(d-e),e+y*(d-e)-1]
assert eliminate(releases,(x,y),(d,e)) == []
assert eliminate(releases+[d-e],(x,y),(d,e)) == [1]
assert eliminate(releases+[x-Q(1,4)],(x,y),(d,e)) == [d+3*e]
for second, target in [(Q(3,8),(6,-2)),(Q(3,20),(-Q(15,2),Q(5,2)))]:
    basis = eliminate(releases+[x-Q(1,4),y-second],(x,y),(d,e))
    assert basis == [d-target[0],e-target[1]]
print("Campaigns. Hidden x,y eliminate to zero. Adding d=e gives the unit ideal.")
print("At J1=3/8 elimination gives d+3e=0. Fixing y gives (6,-2) or (-15/2,5/2).")
z = symbols("z")
probabilities = [Q(3,5)-3/(20*z),3/(20*z*(1-z)),Q(2,5)-3/(20*(1-z))]
for k, target in enumerate([1,Q(2,5),Q(1,4),Q(1,4)-3*z/20]):
    assert simplify(sum(weight*setting**k for weight,setting in zip(probabilities,[0,z,1]))-target)==0
print("Generator. Symbolic moments verified, including h=3z/20.")

distance, elbow, height = symbols("distance elbow height")
arm = [elbow**2+height**2-4,(elbow-distance)**2+height**2-1]
height_squared = (9-distance**2)*(distance**2-1)/(4*distance**2)
assert eliminate(arm,(elbow,),(distance,height)) == [expand(4*distance**2*(height**2-height_squared))]
assert limit(height_squared/(3-distance),distance,3,dir="-")==Q(4,3)
speed = sqrt(1+t**2)
offset = Matrix([t,t*t/2]) + Q(5,4)*Matrix([-t,1])/speed
for parameter in [Q(3,4),-Q(3,4)]:
    assert offset.subs(t,parameter)==Matrix([0,Q(41,32)])
    assert diff(offset,t).subs(t,parameter)==Q(9,25)*Matrix([1,parameter])
print("Fulton. Elbow limit 4/3. Offset crossing (0,41/32) with regular factors 9/25.")
print("PASS symbolic")
