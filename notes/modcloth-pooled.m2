-- Keep the hidden probabilities distinct from the assignment bits.
-- With two edge reports, t is free. The third edge forces degree two.
R = QQ[p,q,r,u,v,w,t];
pathData = ideal(u-p*q,v-p*r,t-p*q*r);
triangleData = pathData + ideal(w-q*r);
assert(eliminate({p,q,r},pathData) == ideal(0_R));
assert(eliminate({p,q,r},triangleData) == ideal(t^2-u*v*w));
assert(((p*t-u*v) % triangleData) == 0);
-- Adding a singleton rate removes the need for a square root.
-- Each observable mean splits into an even part and t times a rational part.
assert((p*w-t) % triangleData == 0 and
       (q*v-t) % triangleData == 0 and
       (r*u-t) % triangleData == 0);

-- Reconstruct the entire assignment line from the pair reports.
-- x,y,z are masses of 000, each singleton and 111. h is each double.
S = QQ[x,y,z,h,d,j];
reports = ideal(h+z-1/4, y+2*h+z-2/5, x+3*y+3*h+z-1);
assert(reports == ideal(z-1/4+h,y-3/20+h,x-3/10-h));
-- Multiply each individual display weight by its old or unknown sales rate.
orderWeights = matrix {{x,y,y,h,y,h,h,z}};
saleRates = transpose matrix {{10_S,10_S,10_S,10_S,9_S,9_S,10+d,11_S}};
allSales = (orderWeights * saleRates)_(0,0);
jointReport = reports + ideal(allSales-10,j-3*h-z);
assert(eliminate({x,y,z,h},jointReport) == ideal((1-d)*(j-1/4)-1/5));
assert((1-(1-d)*10*h) % jointReport == 0);
-- No triple term on the response scale would force d=1.
assert(jointReport + ideal(d-1) == ideal(1_S));

-- Matrix determinants from a mixture with one fill probability per visit.
-- Retain the real inequalities in the proof. These are equality checks.
meanSlot = 2/5;
meanPair = 1/4;
leastDouble = (meanSlot-meanPair)^2/(1-meanSlot);
mostDouble = meanPair - meanPair^2/meanSlot;
assert(leastDouble == 3/80 and mostDouble == 3/32);
assert((det(matrix {{1-meanSlot,meanSlot-meanPair},{meanSlot-meanPair,h}})
       - (1-meanSlot)*(h-leastDouble)) == 0);
assert((det(matrix {{meanSlot,meanPair},{meanPair,meanPair-h}})
       - meanSlot*(mostDouble-h)) == 0);
assert(101/10-mostDouble == 10+1/160);

-- Pool two generators. Taking the square root after pooling would give 1/8.
pooledTriple = ((1/10)^3+(7/10)^3)/2;
assert(((1/10)^2+(7/10)^2)/2 == meanPair);
assert(pooledTriple^2 != meanPair^3);
pooledDouble = meanPair-pooledTriple;
assert(pooledDouble == 39/500);
symmetricDouble = 13/100;
assert(symmetricDouble > mostDouble and symmetricDouble < 3/20);

-- Label, mass of 110, gain numerator, mass with at least two accessories.
-- The other implementation counts words from dice and reconstructs cells.
emitWitness = (label, doubleMass) -> (
    liftValue := 1-1/(10*doubleMass);
    twoOrMore := meanPair+2*doubleMass;
    pointIdeal := ideal(h-doubleMass,d-liftValue,j-twoOrMore,
                       z-meanPair+doubleMass,y-3/20+doubleMass,x-3/10-doubleMass);
    assert(isSubset(jointReport,pointIdeal));
    assert(doubleMass > 0 and doubleMass < 3/20);
    print(label | " " | toString(4000*doubleMass) | " " |
          toString(4000*doubleMass*liftValue) | " " | toString(4000*twoOrMore))
    );
emitWitness("lower",leastDouble);
emitWitness("upper",mostDouble);
emitWitness("pooled",pooledDouble);
emitWitness("symmetric",symmetricDouble);
