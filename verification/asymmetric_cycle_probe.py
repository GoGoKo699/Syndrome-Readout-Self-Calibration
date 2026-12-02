import argparse
from itertools import combinations, product

import numpy as np


LATTICE_SIDE = 4
GENERATOR = np.random.default_rng(539)
EDGE_COUNT_PER_VERTEX = 3


def axis_step(vertex, axis, step=1):
    return tuple((component + (step if axis == i else 0)) % LATTICE_SIDE
                 for i, component in enumerate(vertex))


def lattice():
    vertices = list(product(range(LATTICE_SIDE), repeat=3))
    edges = [(vertex, axis) for vertex in vertices for axis in range(EDGE_COUNT_PER_VERTEX)]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    plaquettes = [set(edge_index[edge] for edge in [(v, a), (v, b),
                    (axis_step(v, a), b), (axis_step(v, b), a)])
                  for v in vertices for a, b in combinations(range(3), 2)]
    per_vertex = {}
    for v in vertices:
        per_vertex[v] = {edge_index[(vertex, axis)]
                         for axis in range(3) for vertex in (v, axis_step(v, axis, -1))}
    patches = []
    for center, (v, d) in enumerate(edges):
        w = axis_step(v, d)
        patch_edges = sorted(per_vertex[v] | per_vertex[w])
        center_local = patch_edges.index(center)
        masks = [(j, sum(1 << i for i, edge in enumerate(patch_edges) if edge in p))
                 for j, p in enumerate(plaquettes) if p.intersection(patch_edges)]
        true_trace = next(mask for j, mask in masks if center in plaquettes[j])
        assert true_trace.bit_count() == 3
        forbidden_pair = true_trace ^ (1 << center_local)
        a, b = [i for i in range(11) if forbidden_pair & (1 << i)]
        patches.append((patch_edges, masks, center_local, true_trace, forbidden_pair, a, b))
    return edges, plaquettes, patches


def transfer(histogram, matrices):
    out = histogram
    for axis, matrix in enumerate(matrices):
        out = np.einsum("ab,ibj->iaj", matrix, out.reshape(-1, 2, 1 << axis)).reshape(-1)
    return out


def matrices(u, v, invert):
    res = np.stack([np.stack([1 - u, v], axis=1), np.stack([u, 1 - v], axis=1)], axis=1)
    return np.linalg.inv(res) if invert else res


def exact_histograms(patches, perturbations, forward, backward):
    index = np.arange(1 << 11)
    observations = []
    for patch_edges, masks, *_ in patches:
        p = np.zeros(index.size)
        p[0] = 1
        for j, mask in masks:
            rate = perturbations[j]
            p = (1 - rate) * p + rate * p[index ^ mask]
        observations.append(transfer(p, matrices(forward[patch_edges], backward[patch_edges], False)))
    return observations


def empirical_histograms(edges, plaquettes, patches, rates, forward, backward, shots):
    truth = np.zeros((shots, len(edges)), dtype=bool)
    for p, rate in zip(plaquettes, rates):
        fired = GENERATOR.random(shots) < rate
        for j in p:
            truth[:, j] ^= fired
    observed = np.empty_like(truth)
    for j, (u, v) in enumerate(zip(forward, backward)):
        observed[:, j] = GENERATOR.random(shots) < np.where(truth[:, j], 1 - v, u)
    return [np.bincount(observed[:, ind].astype(np.int16) @ (1 << np.arange(11)), minlength=2048) / shots
            for ind, *_ in patches]


def initializer(patches, q):
    index = np.arange(1 << 11)
    bits = (index[None, :] >> np.arange(11)[:, None]) & 1
    u, v = [], []
    for obs, (_, _, i, _, _, a, b) in zip(q, patches):
        means = bits @ obs
        diff = bits - means[:, None]
        covariance = np.dot(obs, diff[a] * diff[b])
        kappa = np.dot(obs, diff[i] * diff[a] * diff[b])
        u.append(means[i])
        v.append(1 - means[i] - kappa / covariance)
    return np.array(u), np.array(v)


def iterate(u, v, patches, q, forward_only=False):
    n = len(u)
    new_u, new_v = u.copy(), v.copy()
    inverse = matrices(u, v, True)
    for j, (obs, patch) in enumerate(zip(q, patches)):
        edges, _, i, trace, double_forbidden, _, _ = patch
        p = transfer(obs, inverse[edges])
        contrast = 1 - u[j] - v[j]
        new_u[j] += contrast * p[1 << i] / p[0]
        if not forward_only:
            new_v[j] += contrast * p[double_forbidden] / p[trace]
    return new_u, new_v


def rate_errors(u, v, true_u, true_v):
    return np.max(np.abs(u - true_u)), np.max(np.abs(v - true_v))


def main():
    parser = argparse.ArgumentParser(description='Fit two asymmetric detector rates per face.')
    parser.add_argument('--with-sample', action='store_true', help='also fit 300000 simulated shots')
    args = parser.parse_args()
    edges, plaquettes, patches = lattice()
    true_u = GENERATOR.uniform(0.01, 0.035, len(edges))
    true_v = GENERATOR.uniform(0.04, 0.09, len(edges))
    weights = GENERATOR.uniform(0.8, 1.4, len(plaquettes))
    cases = [(0.03, 0), (0.01, 0), (0.003, 0)]
    if args.with_sample:
        cases.append((0.01, 300_000))

    for epsilon, shots in cases:
        rates = weights * epsilon
        if shots:
            histograms = empirical_histograms(edges, plaquettes, patches, rates, true_u, true_v, shots)
        else:
            histograms = exact_histograms(patches, rates, true_u, true_v)
        u, v = initializer(patches, histograms)
        initial = rate_errors(u, v, true_u, true_v)
        u, v = iterate(u, v, patches, histograms, forward_only=True)
        for _ in range(7):
            u, v = iterate(u, v, patches, histograms)
        final = rate_errors(u, v, true_u, true_v)
        source = f'{shots} shots' if shots else 'population'
        print(f'epsilon={epsilon:g}, {source}, detectors={len(edges)}')
        print(f'  initial max errors  u: {initial[0]:.7g}, v: {initial[1]:.7g}')
        print(f'  final max errors    u: {final[0]:.7g}, v: {final[1]:.7g}')
        if shots:
            if not (final[0] < 0.003 and final[1] < 0.05):
                raise AssertionError('Seeded finite sample did not reach the expected accuracy.')
        elif max(final) > 1e-11:
            raise AssertionError('The exact-histogram fit did not recover the generating rates.')
    print('PASS: simultaneous fit on a periodic cubic lattice.')


if __name__ == "__main__":
    main()
