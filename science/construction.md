# Random masks and the full measurement instrument

[Model](README.md) · [Converse](converse.md)

Fix $`\epsilon\gt0`$ and choose $`m`$ as the smallest integer for which

```math
M=r m\ge (2\ln2+\epsilon)n/\ln\ln n .
```

Here $`M`$ counts measured real coordinates. Use gain $`t=E/m`$ for every mode. Independently sample each mask entry as a uniform sign for real weights or $`(s+i s')/\sqrt2`$ for complex weights, with two independent uniform signs. All masks can be chosen before the first call. The receiver knows these private random choices.

Use scaled homodyne or heterodyne. On any fixed input word the resulting real observations have the form

```math
Y=\sqrt{a}\,R x+Z,\qquad a=E/M,
```

where $`R`$ has independent sign entries and the independent Gaussian noises have variance at most $`1/2`$. Decode the sign vector with smallest Euclidean residual, breaking ties deterministically. Exhaustive search uses order $`2^n n M`$ arithmetic operations in a direct implementation. This construction optimizes mode count, without an efficient decoding assertion. The ideal detector supplies real outcomes.

## Error by Hamming distance

For a competitor differing in $`k`$ places, each coordinate of the noiseless difference has law $`2\sqrt a S_k`$, with $`S_k`$ a sum of $`k`$ independent uniform signs. Conditional on the masks, the chance that this competitor is at least as close is bounded by $`\exp(-\|\Delta\|^2/4)`$ for noiseless difference $`\Delta`$, by the one-dimensional Gaussian tail along the difference. The bound is one at an exact collision. Averaging and using the union bound gives, uniformly in the true word,

```math
\Pr(\text{decoding error}\mid x)\le
\sum_{k=1}^n \binom nk Q_k^M,\qquad
Q_k=\mathbb E e^{-a S_k^2}.
```

This bound averages over fresh private masks, as permitted by the instrument.

**Nearby words.** If $`ak\le1/3`$, use $`\mathbb E S_k^2=k`$ and $`\mathbb E S_k^4=3k^2-2k`$. The quadratic Taylor upper bound on the exponential gives $`Q_k\le 1-ak/2`$. The sum here is at most $`\sum_{k\ge1}(n e^{-E/2})^k=o(1)`$.

**Intermediate words.** For $`ak\gt1/3`$ and $`k\le n/(\ln\ln n)^2`$, the second moment bound on the nonnegative variable $`S_k^2`$ gives $`\Pr(S_k^2\ge k/2)\ge1/12`$ by Cauchy. Thus $`Q_k\le1-(1-e^{-1/6})/12`$. The logarithm of the number of competitors in this range is at most order $`n\ln\ln\ln n/(\ln\ln n)^2=o(M)`$ by the elementary binomial bound. The contribution vanishes.

**Far words.** The largest point probability of $`S_k`$ is $`O(k^{-1/2})`$ by the central binomial estimate. Summing the Gaussian over the integers costs at most $`1+\sqrt{\pi/a}`$. As $`a\to0`$, this gives $`Q_k\le C/\sqrt{ak}`$. In the remaining range,

```math
\ln(ak)\ge\ln\ln n-\ln\ln\ln n-O(1).
```

Even multiplying by $`2^n`$, the logarithm of the contribution is at most $`-(\epsilon/2)n+o(n)`$. This completes the three bounds. One can approach the leading constant by a decreasing sequence of fixed positive margins on sufficiently late blocks of lengths.

## Why the register is also correct

On each basis word the complete procedure preserves the basis state. Dilate the random choices, detector, decoder and classical output to an isometry

```math
|x\rangle\ \longmapsto\
|x\rangle_{\rm spin}\sum_z |z\rangle_{\rm report}
|z\rangle_{\rm copy}|e_{x,z}\rangle .
```

The second copy implements classical dephasing of the report and is discarded. All other unobserved degrees of freedom, including the mask, are in the unnormalized vectors. The uniform error bound gives $`\|e_{x,x}\|^2\ge1-\delta_n`$ for every word, where $`\delta_n\to0`$.

Compare to the isometry that keeps only the correct term and normalizes that term separately for each word. The spin basis makes this a valid isometry, and the discarded copy ensures that its channel is exactly the ideal measurement. On a pure input with any reference the inner product of these isometric outputs is a probability-weighted average of $`\|e_{x,x}\|`$, at least $`\sqrt{1-\delta_n}`$. The pure-state trace distance is at most $`\sqrt{\delta_n}`$. Tracing out environments and purifying mixed inputs proves the half-diamond bound. No union bound over all possible superpositions is needed.
