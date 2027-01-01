# Thirty milestones for an error monitor

Begin with the [textbook bridge](bridge.md). Work down each group in order. Each new group uses the previous group’s conclusion.

## Pauli coordinates

Use [Gottesman, Chapters 3–4](https://arxiv.org/pdf/quant-ph/9705052) and the [two-wire example](bridge.md).

| Step | Question | Understanding target |
|---:|---|---|
| 1 | Which phases can be dropped? | Check that conjugation by P and by iP agree. |
| 2 | Why two bits per wire? | Write I, X, Z and XZ as binary pairs. |
| 3 | What detects a minus sign? | Compute the symplectic product on one wire. |
| 4 | How do two wires combine? | Add the two local commutation parities. |
| 5 | What is a noise space? | Generate the eight errors of the example. |
| 6 | What is hidden? | Partition those errors by a linear observation. |
| 7 | Why does uniformity matter? | Average the two opposite signs of a coherence. |
| 8 | What does a Pauli pair remove? | Average all four single-wire errors on a Bell half. |

## Arrange the carriers

Use the [construction](../science/encoding.md) to turn the binary description into a recovery circuit.

| Step | Question | Understanding target |
|---:|---|---|
| 9 | How is the radical found? | Solve the commutation equations inside S. |
| 10 | Why keep a pair? | Use two anticommuting rows to clear other rows. |
| 11 | What remains after pairing? | Count commuting unpaired directions. |
| 12 | Where is clean information? | Recover b by subtracting both kinds of occupied wire. |
| 13 | How can the basis be physical? | Relate the symplectic basis change to a Clifford. |
| 14 | Which phases are invisible? | Intersect the radical with T before projecting. |
| 15 | Why take a quotient? | Check that radical additions preserve all pairings. |
| 16 | Which lifts should be chosen? | Lift the hidden generators inside T. |
| 17 | Why can a single hidden coordinate block a pair? | Average an unseen phase on that wire. |
| 18 | Which reports cost one bit? | Use the r−t available phase coordinates first. |
| 19 | Which reports cost two bits? | Count the unused fully visible pairs. |
| 20 | When does sending more stop helping? | Count the wires untouched by T. |

## Rule out better codes

Use the [fidelity proof](../science/converse.md), then [reproduce the enumeration](../verification/README.md).

| Step | Question | Understanding target |
|---:|---|---|
| 21 | Why test half of a Bell state? | Identify preservation of all logical coherences. |
| 22 | What can a low-rank branch achieve? | Apply Cauchy–Schwarz to Schmidt coefficients. |
| 23 | What if the whole record is free? | Undo a coset representative and retain T. |
| 24 | What if the receiver ignores the label? | Recognize the original uniform channel. |
| 25 | How much is one extra label worth? | Bound its subnormalized state by the sum. |
| 26 | Why resolve a hidden phase first? | Expose a classical sector independent of the other error bits. |
| 27 | Can the reference change after conditioning? | Compare exact transmission with a measurement of the input. |
| 28 | How large is the high-eigenvalue space? | Use unit trace to bound its dimension. |
| 29 | Why use square roots of fidelity? | Bound interference between the two reference projections. |
| 30 | Which claim remains outside enumeration? | Separate optimal linear reports from the unrestricted converse. |
