# Scientific overview

Exact equality of relaxation rates is a natural simplification when engineering a reservoir. It also restricts how accurately finite-range jumps can reproduce thermal occupations. This project quantifies that restriction for an autonomous gain/loss reservoir on a one-dimensional free-fermion chain.

The [model](model.md) identifies two resources that can be controlled independently. Jump support bounds the Fourier degree of the gain and loss rates. Their sum controls how quickly occupations relax. Their ratio to the sum determines the stationary covariance. Every pair of nonnegative rate polynomials of the right degree is physically attainable by scalar spectral factorization.

The [minimax theorem](minimax.md) gives two rates of convergence as the support diameter increases at fixed temperature. With a flat relaxation spectrum, the stationary covariance is a trigonometric polynomial. Its approximation error is set by the nearest pole of the target Fermi function. With a fixed positive rate tolerance, the stationary covariance can use a rational approximation. The diagonal Padé construction realizes the faster rate with bounded gain and loss. A finite-difference converse shows that the leading factor in the logarithmic error, $`-2R\log R`$, is optimal in this model.

The [crossover theorem](crossover.md) locates the exact tolerance scale for improving on the flat order. The same nearest pole that governs the flat error sets the threshold for rate variation. Cancelling its tail across all omitted modes at bounded rescaled variation would require an analytic function to take incompatible values on the sequence of thermal poles. Above the threshold a finite family of pole cancellations yields an improvement. When the tolerance is exponentially larger than the threshold, simultaneous Padé approximation and flattening give a superexponential bound.

The [finite-ring theorem](finite_ring_optimum.md) gives the least jump diameter at a specified whole-state trace error. Independent occupation errors accumulate in Euclidean norm. Discrete Fourier sampling transfers both converses to this norm and permits an $`N`$-dependent design whose rate cap is imposed only on the sampled momenta. At fixed trace error, the optimal diameter changes from order $`\log N`$ to order $`\log N/\log\log N`$.

The [operational account](implications.md) explains the low-temperature limit, balance relative to a nearby thermal state and the extent to which translation averaging preserves the covariance converse. Exact matching requires growing range when the chain size grows.

Start with [the mode balance and physical realization](model.md), then follow [the two minimax bounds](minimax.md) and [the crossover](crossover.md). The [finite verifier](../verification/README.md) reproduces a concrete separation at short support. The [related-work account](../references/RELATED_WORK.md) traces the inherited approximation and open-system methods.
