-- Proposed Macaulay2 companion. Not run in this workspace.
-- x, y are the conditional fractions of no purse given both pairs of shoes.
-- d and e are changes from 10 in cells 110 and 111, respectively.
R = QQ[x,y,d,e];
releases = ideal(e+x*(d-e),e+y*(d-e)-1);
assert(eliminate({x,y},releases) == ideal(0_R));
assert(releases + ideal(d-e) == ideal(1_R));
assert(releases + ideal(x-y) == ideal(1_R));
firstCount = releases + ideal(4*x-1);
assert(eliminate({x,y},firstCount) == ideal(d+3*e));
moreWithoutPurse = firstCount + ideal(8*y-3);
lessWithoutPurse = firstCount + ideal(20*y-3);
assert(eliminate({x,y},moreWithoutPurse) == ideal(d-6,e+2));
assert(eliminate({x,y},lessWithoutPurse) == ideal(2*d+15,2*e-5));
-- The unrestricted equality model admits d=0, x=1, which is infeasible
-- for the stated pair margins. Real bounds must be applied separately.
assert(isSubset(releases,ideal(d,e-1,x-1,y)));
-- Check both determinants directly on the reconstructed table.
S = QQ[h];
emptyMass = 3/10+h;
singleMass = 3/20-h;
tripleMass = 1/4-h;
assert(emptyMass*h-singleMass^2 == (3/5)*(h-3/80));
assert(singleMass*tripleMass-h^2 == (2/5)*(3/32-h));
print "Two-campaign equalities checked. Feasible intervals require real inequalities.";

