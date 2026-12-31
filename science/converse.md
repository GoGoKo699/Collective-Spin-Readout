# Bounding information under adaptive optical readout

[Model](README.md) · [Matching protocol](construction.md)

Feed in independent uniform classical signs $`X`$. Reliable recovery requires $`n\ln2-o(n)`$ nats of information by Fano's inequality. A fixed mask has variance at most $`n`$ on this source, but after adaptive choices the signs can be conditionally correlated. The bound must also allow quantum memory that the receiver never measures until the end.

## A second observation for the proof

For each selected mask, supply a mathematical observer with one additional coherent state of the **same** amplitude, generated from the classical input. This argument is only for classical test words. It does not copy an unknown state or insert a measurement into the actual receiver. Measure the extra mode immediately by homodyne for real masks and heterodyne for complex masks. Save its output privately. The original receiver does not see it, so its statistics and every branch budget remain unchanged.

Let $`H`$ denote the classical transcript so far, including the observer's extra results and any randomized choices up to and including the present mask. Let $`M`$ be all receiver quantum memory. Conditional on $`X,H`$, the incoming pair of modes $`B`$ is pure and independent of $`M`$. The increment in mutual information on adjoining it is bounded by

```math
I(X;B\mid M,H)=S(B\mid M,H)\le S(B\mid H).
```

All subsequent processing of these modes and memory, including storing new classical outcomes, can only reduce the total information. Thus a sum of the conditional pair entropies bounds the information at the end. The conditional quantities involving a classical transcript are averages over that transcript. One can use the mutual-information chain rule for the finite classical input and the finite-entropy incoming modes, without subtracting two potentially infinite memory entropies.

## Entropy of a fresh pair

Given a transcript, write the real and, when used, imaginary parts of the weighted sum as $`L_j=a^{(j)}\cdot X`$, for $`1\le j\le r`$. Put $`V_j=\mathrm{Var}(L_j\mid H)`$. The coefficient vector of each real part has squared norm at most $`n`$. A balanced beam splitter transforms the pair of identical coherent states into a single mode of amplitude $`\sqrt2`$ times the original and one vacuum. The pair does not give two independent signal modes.

Choose quadratures with vacuum variance one and means twice the respective real and imaginary amplitudes. After subtracting the conditional means, the nonvacuum mode has quadrature variances $`1+8tV_j`$, with the unused quadrature of variance one. Its entropy is at most

```math
1+\frac12\sum_{j=1}^r \ln(1+8t V_j).
```

To verify this directly, squeeze the two marginal variances $`u,v`$ to their geometric mean. This preserves entropy and gives mean excitation $`N=(\sqrt{uv}-1)/2`$ by the oscillator energy identity. A thermal state maximizes entropy at fixed mean energy by nonnegativity of relative entropy. Its entropy is at most $`1+\ln(N+1)\le1+\ln\sqrt{uv}`$. Correlations between quadratures do not affect this upper bound.

## Amortize the conditional variances

Let $`C`$ be the classical conditional covariance of the entire input word before the extra observation. Denote the expected reduction of its trace from the extra observation, conditional on $`H`$, by $`D`$. This is nonnegative by total variance. Additional classical transcript records can only further reduce the trace in expectation. Including all rounds (and padding unused modes by zero gain),

```math
\sum_{\ell=1}^m \mathbb E D_\ell\le n .
```

For any active quadrature the extra record contains $`\sqrt t L_j+Z`$, where $`Z`$ is independent centered Gaussian noise of variance $`1/4`$ for scaled homodyne or $`1/2`$ per heterodyne coordinate. Even a linear predictor of the whole word from that one scalar reduces its total squared error by the squared covariance norm divided by the record variance. The optimal posterior mean does at least as well, giving

```math
D\ge\frac{t\|C a^{(j)}\|^2}{1+t V_j}
\ge\frac{t V_j^2}{n(1+t V_j)}.
```

For the last step use $`V_j=(a^{(j)})^{\mathsf T}C a^{(j)}`$ and Cauchy. If $`tV_j\ge1`$ then $`tV_j\le2tnD`$. Otherwise $`tV_j\lt1`$. In either case,

```math
1+8tV_j\le 16(1+\sqrt{tnD})^2 .
```

This uses the same trace drop for each coordinate, a valid inequality per coordinate with the factor $`r`$ retained. There is no assumption that a quantum measurement revealing the spin sum occurred in the actual protocol.

## Sum the budget

The entropy bound, concavity of the logarithm, and Cauchy across histories and rounds now give

```math
\begin{aligned}
I(X;\mathrm{output})
&\le O(m)+r m\ln\left(1+\frac{1}{m}
       \sum_\ell\mathbb E\sqrt{nt_\ell D_\ell}\right)\\
&\le O(m)+r m\ln\left(1+\frac{n\sqrt E}{m}\right).
\end{aligned}
```

The constant in the first term is absolute. The right side can be taken increasing in $`m`$. At $`m=A n/\ln\ln n`$ for fixed positive $`A`$, the logarithm is $`(1/2+o(1))\ln\ln n`$. If $`A\lt 2\ln(2)/r`$, Fano's required information is larger. This proves the lower bound even with classical feedback and a receiver that stores quantum systems.
