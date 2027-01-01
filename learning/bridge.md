# From a stabilizer table to a monitor budget

Use Daniel Gottesman’s [Stabilizer Codes and Quantum Error Correction](https://arxiv.org/pdf/quant-ph/9705052), arXiv version 1, Chapters 3 and 4. Start with the binary representation of Pauli operators, then the standard form and encoding circuit. A stabilizer table represents commuting constraints. The rows of our problem instead describe errors. Keep the anticommuting pairs as well as the commuting remainder.

## Trace a single bit

Order two-wire coordinates as X₁, X₂, Z₁, Z₂. Put independent fair bits on X₂, Z₁ and Z₂. Only Z₁ commutes with every error. With no report, one wire loses all information and the other loses its off-diagonal entries. No qubit is clean.

If the monitor cannot see Z₂ it can still tell the receiver whether to undo Z₁. Put the entire message on the first wire. This costs one bit. The second wire can be discarded. If instead Z₁ is invisible, the monitor knows both errors on wire two. It must report both of them. To see the obstruction, condition on the classical value of the dephased first wire. A perfect quantum code leaves the reference maximally mixed in every such branch. In each branch the second wire averaged over errors is independent of that reference. Without a message, overlap with a Bell target is one quarter. Two choices of message can raise that to at most one half. Four suffice.

The last comparison uses perfection to identify the conditional marginal. Read [the spectral split](../science/converse.md) to see how to handle a code that is only approximately correct.
