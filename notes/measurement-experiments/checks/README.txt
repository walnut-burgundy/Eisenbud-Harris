Interaction models | 26 December 2026

This is a companion to Interaction-models.html. All rates in the shop examples
are invented population means, in purchases per 100 assigned visits.

Run exact.py using Python 3.12 (standard library only). It uses rational
numbers, enumerates the binary tables, intersects half-planes directly and
reconstructs actual assignments from product distributions. It checks every
vertex for the reported examples and probes a grid of additional first counts.
The proof in the note covers real weights between those probes.

Run symbolic.py using Python 3.12 with SymPy 1.14.0. It uses rational
Groebner bases, exact linear algebra and symbolic differentiation. Both
programs take no arguments, refuse disabled assertions, and print their
checks. The two .txt outputs record runs here. Neither program invokes M2.

two-campaigns.m2 is an additional source file for the new calculation.
It has NOT been executed here. It can be passed to M2 with --script.
The pre-existing hosted Macaulay2 1.22 run covers different files.
https://github.com/walnut-burgundy/Eisenbud-Harris/actions/runs/51907637373/job/160485330674
https://github.com/walnut-burgundy/Eisenbud-Harris/blob/9f5b3d9489bd93442ffcbd9e03c7100b2c2aabef/notes/modcloth-research.md
https://github.com/isomorphisms/flexible-pipes/blob/5f4f4c4dba34b993040af6f233bf4a5e04f7199e/pipelines/modcloth-pooled.json
https://github.com/bl4ckb4ll/econometrician/blob/08b880af179782f95649be0fc6705cb8e8c2bb05/notes/three-factor-displays/check_pooled.pi

