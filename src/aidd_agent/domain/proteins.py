"""Sequence contracts for protein target preparation.

@author cylovelife
"""

AMINO_ACIDS = frozenset("ACDEFGHIKLMNPQRSTVWY")


def target_interval(sequence: str, start: int, end: int) -> str:
    """Extract a validated 1-based inclusive canonical interval."""
    if not sequence or set(sequence) - AMINO_ACIDS:
        raise ValueError("Expected a nonempty canonical amino-acid sequence")
    if not 1 <= start <= end <= len(sequence):
        raise ValueError("Target interval is outside the canonical sequence")
    return sequence[start - 1 : end]


def sequence_differences(reference: str, observed: str, start: int) -> list[dict[str, object]]:
    """Compare an already aligned equal-length interval without hiding indels."""
    if len(reference) != len(observed) or start < 1:
        raise ValueError("Explicit alignment is required for unequal sequence lengths")
    target_interval(reference, 1, len(reference))
    target_interval(observed, 1, len(observed))
    return [
        {"uniprot_position": i + start, "canonical": a, "structure": b}
        for i, (a, b) in enumerate(zip(reference, observed, strict=True))
        if a != b
    ]
