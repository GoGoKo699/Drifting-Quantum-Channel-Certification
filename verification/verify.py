"""Reproduce finite matrix checks for drifting reflection certification."""

import math

import numpy as np


TOLERANCE = 5e-13


def random_frame(dimension, columns, rng):
    shape = (dimension, columns)
    sample = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    frame, _ = np.linalg.qr(sample)
    return frame


def reflection(frame):
    return np.eye(frame.shape[0]) - 2 * (frame @ frame.conj().T)


def bell_state(dimension):
    # In this matrix representation each row is a system index and each
    # column is a reference index. A bare query multiplies on the left.
    return np.eye(dimension, dtype=complex) / math.sqrt(dimension)


def prepare(oracle, bell, calls):
    state = bell.copy()
    for _ in range(calls):
        state = oracle @ state
        state = 2 * np.vdot(bell, state) * bell - state
    return state


def unprepare(oracle, bell, state, calls):
    for _ in range(calls):
        state = 2 * np.vdot(bell, state) * bell - state
        state = oracle @ state
    return state


def angle(dimension, rank):
    return math.asin(math.sqrt(rank / dimension))


def check_single_block(rng):
    max_probability_error = 0.0
    max_exact_miss = 0.0
    max_reverse_error = 0.0
    cases = [(2, 1), (4, 1), (7, 1), (16, 2), (37, 1), (37, 4)]
    for dimension, rank in cases:
        theta = angle(dimension, rank)
        threshold = math.ceil(math.pi / (4 * theta) - TOLERANCE)
        bell = bell_state(dimension)
        for _ in range(16):
            oracle = reflection(random_frame(dimension, rank, rng))
            for calls in range(1, threshold + 1):
                state = prepare(oracle, bell, calls)
                overlap = np.vdot(bell, state)
                expected = math.sin(2 * calls * theta) ** 2
                max_probability_error = max(
                    max_probability_error, abs(1 - abs(overlap) ** 2 - expected)
                )
            if threshold == 1:
                miss = abs(np.vdot(bell, prepare(oracle, bell, 1))) ** 2
            else:
                early_cosine = math.cos(2 * (threshold - 2) * theta)
                late_cosine = math.cos(2 * threshold * theta)
                late_weight = early_cosine / (early_cosine - min(late_cosine, 0))
                early_weight = 1 - late_weight
                # The initial label is weighted by square roots. Its overlap
                # with the same final label leaves the weights shown here.
                late = np.vdot(bell, prepare(oracle, bell, threshold))
                mostly_forward = prepare(oracle, bell, threshold - 1)
                reversed_last = unprepare(oracle, bell, mostly_forward, 1)
                short_rotation = prepare(oracle, bell, threshold - 2)
                max_reverse_error = max(
                    max_reverse_error, np.linalg.norm(reversed_last - short_rotation)
                )
                early = np.vdot(bell, reversed_last)
                miss = abs(late_weight * late + early_weight * early) ** 2
            max_exact_miss = max(max_exact_miss, miss)
    assert max_probability_error < TOLERANCE
    assert max_exact_miss < TOLERANCE**2
    assert max_reverse_error < TOLERANCE
    print(
        f"Single-block checks: {16 * len(cases)} projectors, maximum rejection "
        f"error {max_probability_error:.3g}, exact-test miss {max_exact_miss:.3g}, "
        f"reversed-iterate error {max_reverse_error:.3g}"
    )


def echo_schedule(theta, pattern):
    pattern_leaks = [math.sin(2 * (calls // 2) * theta) ** 2 for calls in pattern]
    maximum_phase = sum(math.atan2(leak, 1 - leak) for leak in pattern_leaks)
    repeats = math.ceil((math.pi / 2) / maximum_phase)
    lengths = pattern * repeats
    leaks = pattern_leaks * repeats

    def label_phase(phase):
        return sum(np.angle(1 - leak + leak * np.exp(1j * phase)) for leak in leaks)

    low, high = 0.0, math.pi / 2
    for _ in range(60):
        middle = (low + high) / 2
        if label_phase(middle) < math.pi / 2:
            low = middle
        else:
            high = middle
    return lengths, leaks, (low + high) / 2


def echo_block(oracle, bell, steps, phase):
    state = prepare(oracle, bell, steps)
    parallel = np.vdot(bell, state) * bell
    rotated = parallel + np.exp(1j * phase) * (state - parallel)
    return np.vdot(bell, unprepare(oracle, bell, rotated, steps))


def check_echo(rng):
    # The full patterns contain only subthreshold blocks. Several have both
    # odd and even lengths, including singletons that consume a scratch call.
    cases = [(7, 1, [2]), (16, 1, [2, 3]), (37, 1, [4, 1, 3, 2]),
             (61, 2, [2, 1, 3]), (64, 1, [2, 3, 2, 5])]
    max_block_error = 0.0
    max_null_label_false_reject = 0.0
    max_fault_label_miss = 0.0
    max_classical_product_error = 0.0
    for dimension, rank, pattern in cases:
        theta = angle(dimension, rank)
        assert all(2 * calls * theta < math.pi / 2 for calls in pattern)
        lengths, leaks, phase = echo_schedule(theta, pattern)
        bell = bell_state(dimension)
        identity = np.eye(dimension)
        plus = np.ones(2, dtype=complex) / math.sqrt(2)
        minus = np.array([1, -1], dtype=complex) / math.sqrt(2)
        expected_classical_miss = math.prod(
            math.cos(2 * calls * theta) ** 2 for calls in lengths
        )
        assert expected_classical_miss > 0
        null_label = plus.copy()
        for calls in lengths:
            for arm, sign in enumerate((1, -1)):
                null_label[arm] *= echo_block(identity, bell, calls // 2, sign * phase)
        max_null_label_false_reject = max(
            max_null_label_false_reject, abs(np.vdot(minus, null_label)) ** 2
        )

        for _ in range(16):
            label = plus.copy()
            classical_miss = 1.0
            for calls, leak in zip(lengths, leaks):
                oracle = reflection(random_frame(dimension, rank, rng))
                classical_miss *= abs(np.vdot(bell, prepare(oracle, bell, calls))) ** 2
                for arm, sign in enumerate((1, -1)):
                    overlap = echo_block(oracle, bell, calls // 2, sign * phase)
                    expected = 1 - leak + leak * np.exp(1j * sign * phase)
                    max_block_error = max(max_block_error, abs(expected - overlap))
                    label[arm] *= overlap
                # Odd blocks pad with one bare query on fresh scratch. Both
                # labels see the same scratch output, so it is factored out.
            max_classical_product_error = max(
                max_classical_product_error, abs(expected_classical_miss - classical_miss)
            )
            max_fault_label_miss = max(
                max_fault_label_miss, abs(np.vdot(plus, label)) ** 2
            )

    assert max_block_error < TOLERANCE
    assert max_null_label_false_reject < TOLERANCE**2
    assert max_fault_label_miss < TOLERANCE**2
    assert max_classical_product_error < TOLERANCE
    print(
        f"Echo checks: {16 * len(cases)} projector trajectories, maximum block "
        f"amplitude error {max_block_error:.3g}, false-reject probability "
        f"{max_null_label_false_reject:.3g}, miss {max_fault_label_miss:.3g}, "
        f"classical product error {max_classical_product_error:.3g}"
    )


def isotropic_reflections(dimension, rank, rng):
    """The mean projector of all cyclic rank-r windows is exactly (r/d)I."""
    basis = random_frame(dimension, dimension, rng)
    for offset in range(dimension):
        columns = (offset + np.arange(rank)) % dimension
        yield reflection(basis[:, columns])


def project(state):
    return np.outer(state, state.conj())


def check_adaptive_block(rng):
    max_trace_bound_fraction = 0.0
    max_operator_bound_fraction = 0.0
    max_one_sided_bound_fraction = 0.0
    max_expansion_error = 0.0
    cases = [(11, 1, 1), (21, 1, 2), (37, 2, 2), (41, 1, 3)]
    for dimension, rank, calls in cases:
        a = rank / dimension
        # The two-dimensional spectator remains in the global unitary model
        # and is available for arbitrary coherent controls between queries.
        size = 2 * dimension
        identity = np.eye(size)
        state = random_frame(size, 1, rng)[:, 0]
        null = project(state)
        controls = [random_frame(size, size, rng) for _ in range(calls)]
        expected_product = np.zeros_like(null)
        expected_density = np.zeros_like(null)
        mean_rejection = 0.0
        for oracle in isotropic_reflections(dimension, rank, rng):
            extended = np.kron(oracle, np.eye(2))
            factors = [control.conj().T @ extended @ control for control in controls]
            differences = [factor - identity for factor in factors]
            product = identity.copy()
            for factor in factors:
                product = factor @ product
            expansion = sum(differences)
            for first in range(calls - 1):
                middle = differences[first]
                for last in range(first + 1, calls):
                    expansion += differences[last] @ middle
                    middle = factors[last] @ middle
            max_expansion_error = max(
                max_expansion_error, np.linalg.norm(product - identity - expansion, ord="fro")
            )
            alternative = product @ state
            expected_product += product / dimension
            expected_density += project(alternative) / dimension
            mean_rejection += (1 - abs(np.vdot(state, alternative)) ** 2) / dimension
        delta = expected_density - null
        trace_distance = np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2
        operator_distance = np.linalg.norm(expected_product - identity, ord=2)
        rejection_bound = math.sin(2 * calls * math.asin(math.sqrt(a))) ** 2
        max_trace_bound_fraction = max(max_trace_bound_fraction, trace_distance / (4 * a * calls**2))
        max_operator_bound_fraction = max(
            max_operator_bound_fraction, operator_distance / (2 * a * calls**2)
        )
        max_one_sided_bound_fraction = max(
            max_one_sided_bound_fraction, mean_rejection / rejection_bound
        )

    assert max_expansion_error < TOLERANCE
    assert max_trace_bound_fraction <= 1 + TOLERANCE
    assert max_operator_bound_fraction <= 1 + TOLERANCE
    assert max_one_sided_bound_fraction <= 1 + TOLERANCE
    print(
        f"Adaptive block checks: {len(cases)} exact isotropic ensembles, maximum "
        f"expansion error {max_expansion_error:.3g}; bound fractions "
        f"trace distance {max_trace_bound_fraction:.6f}, mean operator "
        f"{max_operator_bound_fraction:.6f}, one-sided rejection "
        f"{max_one_sided_bound_fraction:.6f}"
    )


def main():
    rng = np.random.default_rng(20261201)
    check_single_block(rng)
    check_echo(rng)
    check_adaptive_block(rng)


if __name__ == "__main__":
    main()
