import numpy as np

from asymmetric_cycle_probe import axis_step, lattice, matrices, transfer


def gen_patch(edges, plaquettes, global_center, two_cubes):
    vertex, direction = edges[global_center]
    neighbor = axis_step(vertex, direction)
    centers = [vertex, neighbor] if two_cubes else [vertex]
    dimensions = sorted(j for j, (v, a) in enumerate(edges)
                        if v in centers or axis_step(v, a) in centers)
    checks = [sum(1 << i for i, (v, a) in enumerate(edges[j] for j in dimensions)
                  if v == w or axis_step(v, a) == w) for w in centers]
    traces = [(j, sum(1 << i for i, edge in enumerate(dimensions) if edge in cycle))
              for j, cycle in enumerate(plaquettes) if cycle.intersection(dimensions)]
    return len(dimensions), checks, traces, dimensions.index(global_center)


def fisher_profile(bits, checks, traces, center, eps):
    indices = np.arange(1 << bits)
    latent = np.zeros(indices.size)
    latent[0] = 1
    for j, mask in traces:
        rate = eps * (1 + .2 * (j % 4))
        latent = (1 - rate) * latent + rate * latent[indices ^ mask]

    allowed = np.array([all(int(x & c).bit_count() % 2 == 0 for c in checks)
                        for x in indices])
    if not (np.all(latent[allowed] > 0) and np.all(latent[~allowed] == 0)):
        raise AssertionError('The physical fault traces must generate exactly the parity support.')
    u = np.linspace(.013, .035, bits)
    v = np.linspace(.045, .075, bits)
    local_channels = matrices(u, v, False)
    observed = transfer(latent, local_channels)
    contrast = 1 - u - v

    forward_tangents = []
    backward_tangents = []
    for i in range(bits):
        conditional_zero = np.where((indices & (1 << i)) == 0, latent, 0)
        conditional_one = latent - conditional_zero
        for conditional, output in ((conditional_zero, forward_tangents),
                                    (conditional_one, backward_tangents)):
            tangent = (conditional[indices ^ (1 << i)] - conditional) / contrast[i]
            output.append(transfer(tangent, local_channels) / np.sqrt(observed))

    joint = np.array([[1.]])
    for local_channel in local_channels[::-1]:
        joint = np.kron(joint, local_channel)
    nuisance_latent = ((joint[:, allowed][:, 1:] - joint[:, [0]])
                       / np.sqrt(observed)[:, None])
    nuisance_other_detectors = np.stack(forward_tangents + [w for i, w in enumerate(backward_tangents)
                                                          if i != center], axis=1)
    nuisance = np.column_stack((nuisance_latent, nuisance_other_detectors))
    target = backward_tangents[center]
    fit, *_ = np.linalg.lstsq(nuisance, target, rcond=1e-12)
    miss = target - nuisance @ fit
    return np.dot(miss, miss)


def main():
    edges, plaquettes, _ = lattice()
    one = gen_patch(edges, plaquettes, 0, False)
    two = gen_patch(edges, plaquettes, 0, True)
    print('epsilon     one-cube information     two-cube information')
    values = []
    for epsilon in (1e-3, 1e-4, 1e-6, 5e-7):
        first = fisher_profile(*one, epsilon)
        second = fisher_profile(*two, epsilon)
        values.append((first, second))
        print(f'{epsilon:8g} {first:24.12g} {second:24.12g}')

    ratios = np.array(values[-2]) / values[-1]
    if not np.allclose(ratios, [16, 4], rtol=0.02, atol=0):
        raise AssertionError(f'Small-rate halving ratios disagree with 16 and 4: {ratios}')
    print('PASS: sparse precision ratios approach 16 and 4 under rate halving.')


if __name__ == '__main__':
    main()
