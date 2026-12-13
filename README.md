Computer verification for The inducibility of rainbow cliques
This repository contains the computer-assisted part of the paper The inducibility of rainbow cliques: the flag-algebra certificate used in the proof of Theorem 1.3, a C++ program that verifies the certificate in exact integer arithmetic, and a Python script that checks the numerical comparisons of the paper in exact rational arithmetic. Notation and numbering follow the paper.
Background
For k ≥ 3, the rainbow clique Rₖ is the complete graph on k vertices whose edges have distinct colors. The paper proves that, for k = 4 and for every k ≥ 6, Rₖ is a fractaliser and ind(Rₖ) = k!/(k^k − k) (Theorem 1.2). The proof for k ≥ 6 is elementary and does not use the certificate. The case k = 4 follows from Theorem 1.3, which states that the properly three-edge-colored complete graph Q on four vertices is a fractaliser and ind(Q) = 2/21. Section 4 proves Theorem 1.3 with the help of the certificate, and Appendix A describes the certificate.
Files
File	Contents
factors.txt	The certificate: the scale D = 10⁹, the constants c and λ, and the integer matrices B₀, …, B₁₆ (see the format below)
verify.cpp	Verifies the certificate inequality of Section 4 for every three-edge-colored complete graph on six vertices
verification.txt	Expected output of verify.cpp
check_constants.py	Checks the numerical comparisons and exact values in Sections 2–4, and names for each check the lemma or proof it belongs to
constants_verification.txt	Expected output of check_constants.py


Requirements
- A 64-bit C++17 compiler that supports the type __int128, such as GCC or Clang. On Windows, use GCC through WSL or MinGW-w64, since Microsoft Visual C++ does not support __int128.
- Python 3.6 or later. Only the standard library is used.
No solver, numerical library or internet access is needed.
Usage
In the folder containing the files, run
g++ -O3 -std=c++17 verify.cpp -o verify
./verify
python3 check_constants.py
The program verify reads factors.txt from the current folder and finishes within a few seconds. Do not compile it with -DNDEBUG, because some of its checks use assert.

The output of ./verify should be
PASS: all 14348907 labelled 3-colour K6 graphs in 4300 orbits.
Exact maximum lhs = -22538213787151536/30240000000000000000000 at base-3 graph code 28539.
Hence the certificate inequality holds for every 3-colour K6 graph.
and the last line printed by python3 check_constants.py should be
PASS: 31 strict inequalities and 21 exact values hold in exact rational arithmetic.
To compare the complete outputs with the expected ones, run
./verify > my_verification.txt
diff my_verification.txt verification.txt
python3 check_constants.py > my_constants.txt
diff my_constants.txt constants_verification.txt
Both diff commands print nothing when the outputs agree.
What verify.cpp checks
For a three-edge-colored complete graph H on six vertices, let
Ψ(H) = c q_H − a_H + λ(q_H − 2/21) + Σ_{j=0}^{16} ⟨M_j, P_j(H)⟩,
where q_H and a_H are defined in Section 4, the matrices P_j(H) are defined in Appendix A, c = 2761/10⁵, λ = 1595922583/10⁹ and M_j = B_j B_jᵀ/D².

Since
zᵀ M_j z = ‖B_jᵀ z‖² / D² ≥ 0
for every vector z, each M_j is positive semidefinite. The program does the following.
1. It reads factors.txt and computes each B_j B_jᵀ exactly.
2. It checks that the 3¹⁵ = 14348907 graphs H on six labeled vertices form 4300 classes under permutations of the vertices and of the colors.
3. For one graph H in each class, it computes the integer 30240 D² Ψ(H) exactly with signed 128-bit integers and checks that it is negative.
4. It checks that the maximum of these integers is −22538213787151536, attained at the graph with code 28539. Codes are defined in Appendix A.
The script check_constants.py checks that 22538213787151536 = 30240 D² γ, where
γ = 469546120565657 / (63 × 10¹⁹).
Since Ψ(H) does not change when the vertices or the colors of H are permuted, it follows that Ψ(H) ≤ −γ for every H. This is the certificate inequality of Section 4.
What check_constants.py checks
The script checks the numerical comparisons and exact values in Sections 2–4, namely 31 strict inequalities and 21 exact values, in exact rational arithmetic with Python's fractions module. Its variable names follow the paper. For k ≥ 7, the paper bounds the relevant quantities by their values at k = 7, and the script checks the resulting inequalities. The counting arguments of the paper are not checked.
Format of factors.txt
The first line contains D, the numerator and denominator of c, and the numerator and denominator of λ:
1000000000 2761 100000 1595922583 1000000000
It is followed by 17 blocks, one for each j = 0, …, 16. Block j consists of a line containing the order d_j of B_j, followed by the d_j rows of B_j, one per line, with entries separated by spaces. The orders are d₀ = 10, d₁ = 135 and d_j = 81 for 2 ≤ j ≤ 16. All entries are integers of absolute value at most 10¹¹. The rows of B_j are indexed by the flags Λ₀, Λ₁, … of type τ_j listed in Appendix A.
