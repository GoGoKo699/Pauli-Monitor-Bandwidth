# Choosing the checks to transmit

## Coordinates for a pair of nested subspaces

Write a = a_S. Symplectic elimination pairs anticommuting generators, clearing their coordinates from all others by binary addition. At termination the unpaired generators span the radical. A symplectic basis extension supplies conjugates of those generators and fills the remaining pairs. A Clifford basis change implements the result on the carriers. Thus S consists of a fully randomized wires, r phase-randomized wires and b clean wires. In particular the uniform channel replaces the first group by maximally mixed states, dephases the second group in the computational basis and preserves the third.

The same coordinates can be adapted to T. First choose t radical basis vectors spanning its intersection with R(S). Project T into the symplectic quotient S/R(S). There choose w anticommuting pairs and u unpaired independent commuting vectors for its image. Complete the quotient basis, retaining those prescribed vectors. Lift the prescribed basis vectors using preimages in T. Lift all remaining vectors arbitrarily. Since radical additions do not change any internal pairing, the resulting lifts span a nondegenerate complement to R(S). Pair the radical vectors with partners in the orthogonal complement of the lifts. For example, choose one conjugate with zero pairing against the other radical vectors and continue in the complement of that pair. This gives the promised ambient coordinates.

In this frame T contains exactly w whole pairs, one phase coordinate on each of u further fully randomized wires, and the t invisible radical coordinates. In particular

```math
b_T=b+(r-t)+(a-w-u).
```

## The linear protocol

Use the b clean wires first. If more are required, take up to r−t visible phase wires, then up to a−w−u fully visible Pauli wires. Encode in these wires in the adapted frame and apply the physical change of basis. Invert the frame at the receiver. The monitor reports each selected phase bit and both coordinates for each selected fully randomized wire. Every reported coordinate vanishes on T and therefore factors through the actual observation. Inverting the reported errors recovers the full reference.

For h = max(0,k−b) the number of transmitted bits is h + max(0,h−r+t). This fits the budget exactly under the two message inequalities. The first inequality guarantees enough eligible carriers. The construction uses binary elimination on matrices of dimension at most 2n, polynomial classical time and a Clifford circuit. It charges the actual communicated coordinates even when the error acts trivially.

Example. With three clean wires, five visible phase wires and two visible full pairs, a ninth logical qubit requires a total of seven bits. The tenth needs nine. A one-bit increase from seven to eight leaves the exact payload unchanged.
