-- Exact bounds on the effect of adding A when B is present and C absent.
-- Inputs are rational probabilities for A, B, C, AB, AC, BC and rates
-- per 100 in order 000 001 010 011 100 101 111, then the pooled rate.
-- Output is the sharp closed interval. {} means incompatible inputs.
-- See modcloth-pooled.md for the assignment and stability assumptions.

modclothBounds = (shares, knownRates, overall, atMostThree) -> (
    if not (atMostThree === true or atMostThree === false) then error "specify true or false for atMostThree";
    if #shares != 6 or #knownRates != 7 then error "need six shares and seven rates";
    if not all(join(shares,knownRates,{overall}), value ->
        (class value === QQ or class value === ZZ)) then error "use exact rational inputs";
    if not all(shares, value -> (value >= 0 and value <= 1)) then error "share outside [0,1]";
    if not all(append(knownRates,overall), value -> (value >= 0 and value <= 100))
        then error "rate outside [0,100]";
    (gold,black,purse,both,goldPurse,blackPurse) := toSequence shares;
    -- Intercept at mass zero for 110, possibly outside the feasible interval.
    baseCells := {1-gold-black-purse+goldPurse+blackPurse,
                  purse-goldPurse-blackPurse+both, black-blackPurse,
                  blackPurse-both, gold-goldPurse, goldPurse-both, 0, both};
    directions := {1,-1,-1,1,-1,1,1,-1};
    leastMass := max apply({0,3,5,6}, index -> -baseCells#index);
    mostMass := min apply({1,2,4,7}, index -> baseCells#index);
    if leastMass > mostMass then return {};
    -- Leave the 110 contribution out. Its required value is offset + slope*h.
    rates := join(take(knownRates,6),{0,knownRates#6});
    offset := overall - sum(8, index -> baseCells#index * rates#index);
    slope := -sum(8, index -> directions#index * rates#index);
    baseline := knownRates#2;
    -- Restrict the interval by 0 <= offset + slope*h <= 100*h.
    for constraint in {{offset,slope},{-offset,100-slope}} do (
        (intercept,change) := toSequence constraint;
        if change > 0 then leastMass = max(leastMass,-intercept/change);
        if change < 0 then mostMass = min(mostMass,-intercept/change);
        if change == 0 and intercept < 0 then return {};
        );
    if leastMass > mostMass then return {};
    -- Seigal and Montufar, Corollary 1.3. Hold a bit fixed. Each slice
    -- determinant is affine, with slopes of opposite sign. At least
    -- one axis must have both determinants weakly of the same sign.
    axes := {{0,1,2,3,4,5,6,7},{0,1,4,5,2,3,6,7},{0,2,4,6,1,3,5,7}};
    axisInterval := indices -> (
        entries := apply(indices,index -> baseCells#index);
        massOff := sum take(entries,4);
        massOn := 1-massOff;
        if massOff == 0 or massOn == 0 then return {leastMass,mostMass};
        rootOff := (entries#1*entries#2-entries#0*entries#3)/massOff;
        rootOn := (entries#4*entries#7-entries#5*entries#6)/massOn;
        {max(leastMass,min(rootOff,rootOn)),min(mostMass,max(rootOff,rootOn))}
        );
    bands := if atMostThree then apply(axes,axisInterval) else {{leastMass,mostMass}};
    bands = select(bands, band -> band#0 <= band#1);
    -- When h=0 fits, the missing display may have any response.
    if any(bands, band -> band#0 == 0) then return {-baseline,100-baseline};
    gainAt := mass -> offset/mass + slope - baseline;
    if #bands == 0 then return {};
    -- Before clipping, all three intervals contain the table with equal
    -- products on even and odd cells. Their union stays connected after
    -- clipping by the common rate constraints. See modcloth-pooled.md.
    smallest := min apply(bands, band -> band#0);
    largest := max apply(bands, band -> band#1);
    sort {gainAt(smallest),gainAt(largest)}
    );
