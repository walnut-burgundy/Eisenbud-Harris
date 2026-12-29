# What can the measurements determine?

Download either HTML file and open it locally. The calculations run offline.

* [When does ABC require AB?](Interaction-models.html) starts with [the shop display problem](../modcloth-research.md#next-investigation). If two campaigns release sales of 9.85 and 10.10 per hundred visits with identical pair margins, does adding gold shoes help? Section 5 lets you change how much of the first campaign’s assignment was recorded. With the fraction displaying at least two accessories fixed at 3/8, the possible changes are [−10, −15/2] and [6, 30] per hundred. At 13/40 only gains remain. At 7/16 only losses remain.
* [Which regression terms does the measurement justify?](What-the-Measurements-Determine.html) compares models for the order of a display. Change the reading of a ballot code and the same 5,738 ballots give +290 or −96. Change the ballots while preserving all 25 position totals and the contrast can change sign even with the correct reading. The last section examines how a fractional power can arise from an observed quantity.

## Reproduce the two-campaign calculations

The [instructions](checks/README.txt) give the dependencies and distinguish these calculations from the earlier hosted run.

| Check | What to compare |
| --- | --- |
| [Exact rational arithmetic](checks/exact.py) | [Archived output](checks/exact.txt) includes all six interval choices and 1,216 vertex witnesses checked against the original margins and totals. |
| [Symbolic elimination](checks/symbolic.py) | [Archived output](checks/symbolic.txt) includes the excluded diagonal and two opposite signs at the same first count. |
| [Macaulay2 companion](checks/two-campaigns.m2) | Proposed source only. This script has no recorded run. |

Both Python outputs reproduced byte for byte under Python 3.12.16 with SymPy 1.14.0. The browser examples use synthetic shop data and the published aggregate ballot counts cited in the second paper.
