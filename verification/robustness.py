"""Exact local checks for reverse-assignment and extraction-timing ambiguity."""

from fractions import Fraction
from itertools import product
from math import prod


def move(vertex, axis, amount=1):
    return tuple(value + (amount if coordinate == axis else 0)
                 for coordinate, value in enumerate(vertex))


def boundary(face):
    """Return the four positive-axis edge labels on one face."""
    normal, anchor = face
    first, second = [axis for axis in range(3) if axis != normal]
    return {(first, anchor), (second, anchor),
            (first, move(anchor, second)), (second, move(anchor, first))}


def cube_faces(anchor):
    return {(axis, move(anchor, axis, side))
            for axis, side in product(range(3), range(2))}


def edge_faces(edge):
    """Return the four faces incident to one bulk edge."""
    axis, anchor = edge
    faces = set()
    for normal in range(3):
        if normal == axis:
            continue
        other = next(index for index in range(3) if index not in {axis, normal})
        faces.update({(normal, anchor), (normal, move(anchor, other, -1))})
    return faces


def circuit_traces():
    left = cube_faces((0, 0, 0))
    right = cube_faces((1, 0, 0))
    shared, = left.intersection(right)
    patch = sorted(left | right)
    fault_edge = (2, (1, 0, 0))
    all_faces = set(patch) | edge_faces(fault_edge)

    # Serial CNOT schedule with the shared-face interaction first.
    first_gate = (fault_edge, shared)
    gates = [first_gate] + sorted((edge, face) for face in all_faces
                                  for edge in boundary(face)
                                  if (edge, face) != first_gate)

    def trace(before_first, after_first):
        data = {fault_edge: before_first}
        ancillas = {face: False for face in all_faces}
        for step, (edge, face) in enumerate(gates):
            ancillas[face] ^= data.get(edge, False)
            if step == 0 and after_first:
                data[fault_edge] ^= True
        return {face for face in all_faces if ancillas[face]}

    early = trace(before_first=True, after_first=False)
    late = trace(before_first=False, after_first=True)
    assert early == edge_faces(fault_edge)
    assert late == early - {shared}
    assert len(early.intersection(patch)) == 3
    assert len(late.intersection(patch)) == 2
    assert all(len(early & cube) == 2 for cube in (left, right))
    assert all(len(late & cube) == 1 for cube in (left, right))

    def pack(faces):
        return sum(1 << position for position, face in enumerate(patch) if face in faces)

    return len(patch), patch.index(shared), pack(early), pack(late)


def channel_output(distribution, forward, reverse):
    """Apply bitwise binary assignment channels to an exact distribution."""
    out = [Fraction(0)] * (1 << len(forward))
    for pattern, mass in distribution.items():
        out[pattern] = mass
    for index, (u, v) in enumerate(zip(forward, reverse, strict=True)):
        bit = 1 << index
        for base in range(0, len(out), 2 * bit):
            for x0 in range(base, base + bit):
                x1 = x0 + bit
                p0, p1 = out[x0], out[x1]
                out[x0] = (1 - u) * p0 + v * p1
                out[x1] = u * p0 + (1 - v) * p1
    return out


def total_variation(vector):
    return sum(map(abs, vector)) / 2


def verify():
    num_faces, target, early, late = circuit_traces()
    u = [Fraction(15 + i % 3, 100) for i in range(num_faces)]
    v = [Fraction(21 + i % 4, 100) for i in range(num_faces)]
    epsilon = Fraction(1, 100)
    flip_probability = Fraction(1, 20)
    contrast = 1 - u[target] - v[target]
    clean = {0: 1 - epsilon, early: epsilon}
    mixed = {0: 1 - epsilon, early: epsilon * (1 - flip_probability),
             late: epsilon * flip_probability}

    extra_reverse = v.copy()
    extra_reverse[target] += flip_probability * contrast
    recorded_reference = channel_output(clean, u, extra_reverse)
    recorded_timing_fault = channel_output(mixed, u, v)
    assert recorded_reference == recorded_timing_fault
    assert mixed[late] == epsilon * flip_probability
    assert extra_reverse[target] - v[target] == contrast * mixed[late] / epsilon

    # A uniformly small conditional channel perturbation also hides a
    # reverse-rate change when X_target=1 is rare.
    v_prime = v.copy()
    lower_bound = prod(min(p, 1 - p, q, 1 - q) for p, q in zip(u, v, strict=True))
    change = lower_bound / (4 * epsilon)
    v_prime[target] += change
    q = channel_output(clean, u, v)
    q_prime = channel_output(clean, u, v_prime)
    offset = [old - new for old, new in zip(q, q_prime, strict=True)]
    assert sum(offset) == 0
    assert total_variation(offset) == change * epsilon
    minimum_column_entry = prod(min(p, 1 - p, z, 1 - z)
                                for p, z in zip(u, v_prime, strict=True))
    assert min(offset) + minimum_column_entry > 0
    assert [new + correction for new, correction in zip(q_prime, offset, strict=True)] == q
    print("PASS: CNOT timing, latent parity contamination, and conditional channel ambiguity")


if __name__ == "__main__":
    verify()
