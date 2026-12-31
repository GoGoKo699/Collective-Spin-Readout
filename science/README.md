# A controlled optical displacement

Write a computational basis word as $`x\in\{-1,+1\}^n`$, using the eigenvalues of the spins' Pauli Z observables. A call consumes one vacuum mode. For a real nonnegative gain parameter $`t`$ and a programmed mask $`a`$ with $`|a_i|\le1`$, its action is the isometry

```math
|x\rangle|0\rangle\ \longmapsto\
|x\rangle\left|\sqrt{t}\sum_{i=1}^n a_i x_i\right\rangle .
```

The rightmost ket denotes a coherent state in the convention of mean photon number $`|\alpha|^2`$. The formula specifies phases on superpositions, and assumes no uncontrolled disturbance. A calibrated optical reference is available. The real model restricts each displacement to a single known line in phase space per call. A common phase rotation of that line is harmless. The complex model allows both quadratures independently subject to the same bound on each coefficient's modulus.

## Resources

The experiment uses at most $`m`$ modes and $`\sum_j t_j\le E=64\ln n`$ on every record. It may choose masks and gains by any classical feedback from operations on the already emitted modes, keep quantum memory of arbitrary size and perform a final joint measurement. The data register is initially independent of the receiver. Calls are the only access to it. Masks are never controlled in quantum superposition. Each invocation uses a new vacuum input, without recycling a previous pulse through the spins.

The model gives an idealized control capability. Choosing independent coefficients at no classical cost, retaining a stable phase and addressing a fresh mode for each pulse are substantial assumptions. Total photon number in the emitted modes can be as large as $`n^2 E`$. We make no conversion of gain to scattering, time, absorbed power or heating in a particular apparatus. The constant 64 is a sufficient choice, with no assertion that it is the least possible.

## Target

Return a classical word and the original register in the corresponding projected state. With $`P_x=|x\rangle\langle x|`$, the target channel is

```math
\mathcal M(\rho)=\sum_x |x\rangle\langle x|_{\rm report}
                         \otimes P_x\rho P_x .
```

Error is half the diamond distance to this channel, so the register may be entangled with any reference. All probabilities include internal randomness. For $`r=1`$ in the real model and $`r=2`$ in the complex model, every sequence with vanishing error obeys

```math
\liminf_{n\to\infty}\frac{m\ln\ln n}{n}\ \ge\ \frac{2\ln2}{r}.
```

Sequences attaining equality in the limit exist. Logarithms throughout are natural. The [lower bound](converse.md) already applies to reading uniform classical inputs reliably. The [upper bound](construction.md) reaches the full quantum instrument. This distinction prevents an average classical decoding result from being mistaken for a nondemolition guarantee.
