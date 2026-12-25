-- A ModCloth display is coded (gold shoes, black shoes, purse).
-- Calculate the ideal twice, first from the points, then from the rule.
R = QQ[a,b,c];
sevenDisplays = intersect(
    ideal(a,   b,   c),   ideal(a,   b,   c-1),
    ideal(a,   b-1, c),   ideal(a,   b-1, c-1),
    ideal(a-1, b,   c),   ideal(a-1, b,   c-1),
                          ideal(a-1, b-1, c-1));
missingDisplay = ideal(a-1,b-1,c);
allDisplays = intersect(sevenDisplays,missingDisplay);
indicatorRules = ideal(a^2-a,b^2-b,c^2-c);
onlyMissing = a*b*(1-c);
assert(allDisplays == indicatorRules);
assert(sevenDisplays == indicatorRules + ideal(onlyMissing));
assert(degree sevenDisplays == 7);
assert(degree allDisplays == 8);
assert(((a*b*c) % sevenDisplays) == a*b);
assert(((a*b*c) % allDisplays) == a*b*c);
assert(((a^9*b^2*c^4) % sevenDisplays) == a*b);

-- Removing the ambiguity in predictions on seven cells does not select
-- an extension to the eighth. Check both possible decisions there.
pairRule = 10-a+2*a*b;
tripleRule = 10-a+2*a*b*c;
blackOnly = ideal(a,b-1,c);
assert(((pairRule-tripleRule) % sevenDisplays) == 0);
assert(((pairRule-tripleRule) % allDisplays) == 2*onlyMissing);
assert((pairRule % missingDisplay) - (pairRule % blackOnly) == 1);
assert((tripleRule % missingDisplay) - (tripleRule % blackOnly) == -1);

-- Rows are 000 through 111. Evaluate the eight square-free terms.
displayCells = {ideal(a,b,c),ideal(a,b,c-1),ideal(a,b-1,c),ideal(a,b-1,c-1),
         ideal(a-1,b,c),ideal(a-1,b,c-1),missingDisplay,ideal(a-1,b-1,c-1)};
termsToCheck = {1_R,a,b,c,a*b,a*c,b*c,a*b*c};
displayEvaluations = matrix apply(displayCells, displayPoint -> apply(termsToCheck, displayTerm -> displayTerm % displayPoint));
batchChange = matrix {{1_R,-(1_R),-(1_R),1_R,-(1_R),1_R,1_R,-(1_R)}};
assert(batchChange * displayEvaluations == matrix {{0_R,0_R,0_R,0_R,0_R,0_R,0_R,-(1_R)}});
print "Verified both design ideals, opposite predictions and the three-way contrast";
