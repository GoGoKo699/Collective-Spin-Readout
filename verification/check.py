"""Finite tests for the adaptive information and random-mask arguments."""
from itertools import product
from math import comb, exp, sqrt
import numpy as np


def linear_prediction(rng):
    words = np.array(list(product((-1, 1), repeat=5)), dtype=float)
    for _ in range(100):
        p = rng.random(len(words)) ** 3
        p /= p.sum()
        centered = words - p @ words
        c = centered.T @ (p[:, None] * centered)
        a = rng.uniform(-1, 1, size=5)
        t = 10.0**rng.uniform(-2, 2)
        v = a @ c @ a
        for noise in (0.25, 0.5):
            coeff = sqrt(t) * (c @ a) / (noise + t * v)
            # Integrate the error for each word, including the independent noise.
            residual = centered - sqrt(t) * np.outer(centered @ a, coeff)
            mse = p @ np.sum(residual**2, axis=1) + noise * (coeff @ coeff)
            drop = np.trace(c) - mse
            exact = t * np.sum((c @ a)**2) / (noise + t * v)
            assert abs(drop - exact) < 1e-10
            assert drop + 1e-10 >= t * v * v / (5 * (1 + t * v))
            assert 1 + 8 * t * v <= 16 * (1 + sqrt(5 * t * max(drop, 0)))**2


def signs():
    for k in range(1, 11):
        sums = [sum(x) for x in product((-1, 1), repeat=k)]
        assert sum(x**4 for x in sums) == len(sums) * (3 * k**2 - 2 * k)
        for a in (0.01, 0.1, 1.0):
            q = sum(exp(-a * s**2) for s in sums) / len(sums)
            exact = sum(comb(k, i) * exp(-a * (2 * i - k)**2)
                        for i in range(k + 1)) / 2**k
            assert abs(q - exact) < 1e-12
            if a * k <= 1 / 3:
                assert q <= 1 - a * k / 2 + 1e-12
            else:
                assert q <= 1 - (1 - exp(-1 / 6)) / 12 + 1e-12


def instrument(rng):
    dim = 8
    # Orthogonal classical records with coherent amplitudes in the spin factors.
    base = np.eye(dim)
    mix = rng.uniform(size=(dim, dim))
    probabilities = 0.97 * base + 0.03 * mix / mix.sum(axis=1)[:, None]
    delta = 1 - min(np.diag(probabilities))
    psi = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim))
    psi /= np.linalg.norm(psi)
    ideal = np.diag(np.sqrt(np.diag(probabilities)))
    overlap = np.sum(np.abs(psi)**2 * np.diag(ideal)[:, None])
    assert overlap >= sqrt(1 - delta) - 1e-12
    distance = 0.0
    for z in range(dim):
        actual = (psi * np.sqrt(probabilities[:, z])[:, None]).reshape(-1)
        target = (psi * base[:, z, None]).reshape(-1)
        diff = np.outer(actual, actual.conj()) - np.outer(target, target.conj())
        distance += np.sum(np.abs(np.linalg.eigvalsh(diff))) / 2
    assert distance <= sqrt(delta) + 1e-10
    print("reference example, distance and bound", round(distance, 6), round(sqrt(delta), 6))


if __name__ == "__main__":
    rng = np.random.default_rng(1674)
    linear_prediction(rng)
    signs()
    print("200 regression tests and 30 sign sums passed")
    instrument(rng)
