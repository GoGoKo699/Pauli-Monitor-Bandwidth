# Why nonlinear reports cannot buy more qubits

Let K = 2ᵏ and M = 2ᵐ. We give three finite-block bounds. Each holds for a reference initially maximally entangled with the logical input. All decoder maps below preserve trace when conditioned on a given message.

## Reveal everything the monitor sees

An oracle can reveal the complete observed coset. After removing a representative, the receiver faces the uniform T channel. The message can be simulated locally from the coset, including any private randomness. In the [adapted frame](encoding.md) this leaves a quantum system of dimension 2 raised to b_T, together with classical flags and a fixed mixed state. Conditional on the flags every pure component across reference and receiver has Schmidt rank at most that dimension. Decoding cannot increase the rank of individual Kraus branches. By Cauchy–Schwarz on Schmidt coefficients, squared overlap with the rank-K maximally entangled state is at most rank divided by K. Therefore

```math
F\le 2^{b_T-k}.
```

## Forget the monitor instead

Ignoring the message gives the S channel and the analogous upper bound 2ᵇ/K. To see how this applies to a code using the message, fix each possible label y. The subnormalized state for y is dominated in positive order by the sum over all labels. Apply decoder y to both and test the desired maximally entangled state. Summing the M bounds gives

```math
F\le 2^{m+b-k}.
```

This argument alone counts each bit as potentially restoring one qubit. A fully randomizing channel demands a second bound.

## Condition on phases that nobody observes

The t hidden radical phases are uniform even conditional on all messages and on the other error coordinates. They dephase t wires completely. Resolve those computational basis labels first, even before applying the rest of the channel. All other errors commute with this projection in the adapted coordinates. The receiver has exactly the classical value and the remaining wires. For every value of positive probability, let σ denote the normalized conditional joint state of the reference and the remaining encoded inputs. Its reference marginal ρ may now be far from uniform.

Within this branch, **without a report**, we have the uniform S channel on the remaining wires. Discard the fixed mixed factors, which can be restored locally at no cost for the unreported channel. The remaining output space has dimension

```math
L=2^{b+r-t}.
```

For clarity, when a report is actually present the randomized wires can still be useful. The argument below reinstates them in the comparison state before using any decoder.

Take a threshold λ ≥ 1. Split the reference into a high part where eigenvalues of ρ exceed λ/K and its complement, with projections H and P. The high part has rank at most K/λ. The contribution to fidelity from the projected high block is at most 1/λ by Schmidt rank, even with all reports. For the low block apply the following elementary comparison. Write D = 2ᵇ and C = 2 raised to r−t. Each classical sector c contains a positive operator X on the reference and the D-dimensional clean wire space with reference marginal bounded by (λ/K)I. In a basis of the clean system each diagonal block is bounded by that same operator. Cauchy–Schwarz for a positive block matrix therefore bounds the quadratic form on components vⱼ by (λ/K)(Σⱼ ‖vⱼ‖)². Consequently X ≤ (Dλ/K)I.

Summing the low block over reports, the same inequality holds simultaneously on the direct sum of the C sectors. With the discarded maximally mixed factor τ restored, the low state for **each** label is thus bounded by (Dλ/K) I on the reference and the L = DC output coordinates, tensored with τ. Apply decoder y to this comparison operator. The output of I on the L coordinates tensored with τ has trace L. Contracting its tensor product with the reference identity against the target contributes exactly L/K. Summing gives a low-block fidelity contribution at most M D² C λ/K².

The two projected amplitudes can interfere. Use a purification including every channel environment, project onto the desired maximally entangled output, and apply the triangle inequality before squaring. This proves for every initial classical value, hence also after averaging,

```math
\sqrt F\le \lambda^{-1/2}+\sqrt{\lambda M D^2 C/K^2}.
```

If M D² C/K² ≤ 1 take λ = K/(D√(MC)). The resulting bound F ≤ 4√(M D² C/K²) decays exponentially in any growing excess of 2k over 2b+r−t+m.

## Remove the factor four for exact codes

For F = 1 every positive-probability classical value must already yield the target with certainty. The reference is untouched by the trace-preserving decoder, so ρ must be I/K in each branch. Set λ = 1 and omit the absent high block. This gives 1 ≤ M D² C/K², the exact remaining inequality. Equivalently, tensor repetitions of any perfect counterexample would contradict the exponential bound.

Treating the conditional reference as uniform without this argument would leave a gap for imperfect codes. Simply erasing the invisible classical wires before conditioning would also discard possible side information.
