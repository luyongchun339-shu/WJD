Exact certificate used to prove the inducibility of the rainbow four-clique

Result proved in the accompanying paper
  ind(Q) = ind(R_4) = 2/21,
where Q is the properly three-edge-coloured K_4 and R_4 has six fixed
distinct edge colours. The complete argument consists of the exact
conditional inequality verified here and the combinatorial proof in
Section 4 of the paper.

Certified input
  If the asymptotic Q-density is at least 2/21, the average replacement-
  class potential is at least 2761/100000 = 0.02761, where
  Phi = 2 sum_{i<j} p_i p_j - 2f - (26/9) sum_i p_i^2 + (27/1000)b.
  Here b is the exceptional vertex proportion and f is the bad cross-
  edge count divided by n^2. The finite-host form has an O(1/n) error.
  The paper uses the smaller threshold 0.02760856 for all sufficiently
  large extremal hosts.

Files
  factors.txt : integer scale D=10^9, rational c and lambda, followed by
                seventeen square integer factor matrices. Their orders
                are 10, 135, and fifteen blocks of order 81.
                Each Gram matrix is BB^T / D^2, exactly.
  verify.cpp : standalone exact verification of the conditional inequality.
  check_constants.py : exact rational checks of the numerical comparisons and
                       exact values in Sections 2-4 of the paper; each output
                       line names the lemma it belongs to (Python standard
                       library only).
  verification.txt : output of a successful exact certificate check.
  constants_verification.txt : output of the rational constant checks.

Reproduction
  Use a C++17 compiler supporting signed __int128 (GCC or Clang).
  Run the following commands in this directory:

    g++ -O3 -std=c++17 verify.cpp -o verify
    ./verify
    python3 check_constants.py

  Keep assertions enabled: do not compile with -DNDEBUG.
  No solver, numerical linear algebra library or network access is needed.

The verifier checks all 4300 orbits under S_6 x S_3, and checks that the
orbits cover all 14348907 labelled three-coloured complete graphs on
six vertices. With c=2761/100000 and lambda=1595922583/10^9, it verifies

  c q_H - a_H + lambda(q_H-2/21) + sum_j <M_j,P_j(H)> < 0.

All the small-graph frequencies, matrices and normalizations are defined
in Section 4 and Appendix A of the paper. The exact maximum left side is
-22538213787151536/30240000000000000000000, at graph code 28539. This is
-gamma, with gamma = 469546120565657/(63*10^19) as in the paper.
Positive semidefiniteness follows directly from the integer factorization.
Disjoint sampling differs from independent sampling by O(1/n); this
justifies the passage to asymptotic nonnegative quadratic forms.

The proof for every k>=6 in the same paper is elementary and does not
use this computational certificate. The case k=5 uses the previously
known inducibility of the five-cycle.
