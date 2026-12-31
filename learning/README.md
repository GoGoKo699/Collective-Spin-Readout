# How an optical signal becomes a register measurement

## Start here

[Christian Weedbrook et al., Gaussian Quantum Information (arXiv v1, 2011)](https://arxiv.org/pdf/1110.3234), Sections II.B.1–2, II.B.6, II.C.1 and II.E.1–2, is the educational starting point. Coherent amplitudes, passive mode mixing, quadrature noise and one-mode entropy distinguish a single real projection from two measured quadratures.

Use the review's unit-vacuum-variance quadratures. A coherent amplitude has twice its real and imaginary components as the mean quadratures. Dividing a homodyne record by two therefore leaves variance one quarter. A heterodyne record in amplitude units has variance one half per component. The noisier instrument can still win on mode count because it simultaneously supplies both components.

A sum of spin eigenvalues programs the amplitude. The observer in the proof is a way to control how much the conditional distribution of the next sum can spread. The extra pulse is introduced only after restricting to classical test inputs. The actual receiver gets one pulse per call.

Twelve steps build the physical and information model. Eighteen steps follow a hypothetical extra observation for the lower bound and then return to the actual receiver to construct the measurement. The map organizes the ideas needed to follow the [scientific account](../science/README.md). The linked proofs give the technical details.

## Background and preliminaries

### M01 What should the measurement return?

Identify a binary word through Pauli Z eigenvalues. A nondemolition measurement must also leave the projected spin state.

[Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M02 What is stored by a coherent mode?

Read a ket's complex amplitude as two quadrature means rather than a pair of perfectly accessible numbers.

Builds on M01. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M03 How can several spins influence one pulse?

Expand the displacement as a linear sum of the individual weighted signs. Distinguish the chosen gain from the resulting signal intensity.

Builds on M02. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M04 Why do mask phases matter?

For a common line one oscillator coordinate carries the signal. Varying the phases across sites gives two different weighted sums in one mode.

Builds on M02, M03. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M05 What do homodyne and heterodyne measure?

Match each detector to its measured real components and noise variance in amplitude units. Estimating two coordinates costs additional noise.

Builds on M02, M04. [Construction](../science/construction.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M06 Which gain budget is constrained?

Sum squared amplitude prefactors along a record. Aligned spins can produce a much larger emitted energy than this sum.

Builds on M03. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M07 What is allowed to feed back?

Separate the choice of a classical mask from retaining the quantum state of earlier pulses. Future choices may depend on observed classical results.

Builds on M03, M05. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M08 Why include an external reference in the target?

Testing the entire measurement instrument rules out a readout that returns likely words while corrupting the corresponding basis states.

Builds on M01, M07. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M09 How hard is reliable reading of uniform words?

A uniformly chosen binary register contains n bits. Fano's inequality shows that vanishing word error requires essentially all this information.

Builds on M01, M08. [Information bound](../science/converse.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M10 How can squeezing help upper-bound entropy?

Balance the two quadrature variances without changing entropy. Thermal maximality then gives an energy bound that distinguishes a single modulated quadrature.

Builds on M02, M04. [Information bound](../science/converse.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M11 Why track posterior uncertainty?

Even if the input signs are independent, a data-dependent mask can align with correlated uncertainty. The initial variance bound need not apply at later times.

Builds on M07, M09. [Information bound](../science/converse.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

### M12 Which comparison would rule out a faster receiver?

A lower bound on classical words must allow stored quantum signals and adaptive masks. A matching implementation must additionally respect the reference-system guarantee.

Builds on M06, M08, M10, M11. [Model](../science/README.md) · [Background reading](https://arxiv.org/pdf/1110.3234)

## The argument and its consequences

### M13 Why can the proof generate a second coherent state?

The test word is classical and the gain and mask are known. A mathematical observer can therefore prepare a matching amplitude without copying an unknown quantum state.

Builds on M09, M12. [Information bound](../science/converse.md)

### M14 What is kept private from the receiver?

Place a classical observation of the second pulse into the proof transcript. Its value never selects the actual mask.

Builds on M07, M13. [Information bound](../science/converse.md)

### M15 How much entropy can the two pulses add?

Use conditional purity given the word and the history to bound the information increment by the entropy of the incoming pair alone.

Builds on M13, M14. [Information bound](../science/converse.md)

### M16 Why do the two pulses count as one signal direction?

Mix the equal displacements on a balanced beam splitter. One mode becomes vacuum, and the other has its amplitude scaled by the square root of two.

Builds on M10, M15. [Information bound](../science/converse.md)

### M17 How much can a scalar observation reduce uncertainty?

Predict all spin coordinates from the noisy sum with a linear estimator. Its reduction in squared error lower-bounds what the optimal estimator gains.

Builds on M05, M14. [Information bound](../science/converse.md)

### M18 Why does the number of spins enter the inequality?

Apply Cauchy to the conditional covariance times the mask. The squared norm of a bounded mask can be as large as n.

Builds on M17. [Finite checks](../verification/README.md)

### M19 What stops uncertainty from being spent repeatedly?

Track the trace of classical posterior covariance. Its expected decreases telescope even when additional receiver records are revealed.

Builds on M11, M17. [Information bound](../science/converse.md)

### M20 How can the entropy bound be summed over adaptive gains?

Relate the conditional signal variance to the trace drop, then use concavity and Cauchy over both records and rounds.

Builds on M16, M18, M19. [Information bound](../science/converse.md)

### M21 Where does the double logarithm appear?

Substitute the logarithmic gain budget into the information bound. Compare the result with the entropy of a uniform word at the proposed mode count.

Builds on M09, M20. [Information bound](../science/converse.md)

### M22 How does a complex mask supply two real rows?

Choose two independent sign patterns with amplitude divided by the square root of two. Check the modulus constraint and effective per-row gain.

Builds on M04, M05, M21. [Construction](../science/construction.md)

### M23 Which alternative words are easy to confuse?

Condition on the random masks and project Gaussian noise onto the separation between two signal means. Include exact collisions.

Builds on M22. [Construction](../science/construction.md)

### M24 Why group errors by Hamming distance?

A difference on k sites gives a sum of k independent signs on each coordinate. Its averaged error bound is the same for any true word.

Builds on M23. [Construction](../science/construction.md)

### M25 How are close alternatives suppressed?

Use the second and fourth sign moments to bound the exponential moment near the origin. A logarithmic gain defeats the number of nearby words.

Builds on M24. [Construction](../science/construction.md)

### M26 What controls the intermediate distances?

A positive chance of a sizable random sum penalizes every row. Compare that exponential penalty with the number of intermediate competitors.

Builds on M24, M25. [Construction](../science/construction.md)

### M27 How do far alternatives set the coefficient?

A bound on the largest lattice atom and a Gaussian sum give a square-root reduction per row. Balance it against all binary words.

Builds on M24, M26. [Construction](../science/construction.md)

### M28 Why is a classical word guarantee not the last step?

Dilate the decoder and retain a duplicate record in the discarded environment. Identify the vector associated with a correct report for each basis input.

Builds on M08, M27. [Construction](../science/construction.md)

### M29 How can one comparison cover every superposition?

Normalize each correct component separately. Their inner products with the actual outputs average with nonnegative weights on any referenced input.

Builds on M28. [Construction](../science/construction.md)

### M30 What resource is saved by the second quadrature?

Match the two leading coefficients and identify the assumptions behind the factor of two. Discuss why the mode count alone gives no decoder runtime or heating bound.

Builds on M12, M21, M27, M29. [Model](../science/README.md)
