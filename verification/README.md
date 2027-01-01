# Exhaustive checks on small noise spaces

From the repository root use Python 3.10 or newer with assertions enabled. No external packages are required.

> `python3 verification/check.py`

Expect `Nested spaces and budgets checked: 1217` followed by `OK`. The program generates every binary Pauli space S on one and two qubits, every hidden subspace T and every nonredundant bit budget m. It then enumerates intermediate spaces H with T contained in H contained in S. Reporting the coset modulo H uses the codimension of H inside S. The maximum number of clean qubits across these linear messages must equal the formula.

The enumeration tests the linear construction against the threshold. It does not optimize nonlinear reports or general quantum encoders. The [converse](../science/converse.md) supplies that part of the result.
