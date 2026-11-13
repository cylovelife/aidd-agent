"""Protein input and numbering regression contracts.

@author cylovelife
"""

import pytest

from aidd_agent.domain.proteins import sequence_differences, target_interval


def test_interval_is_one_based_inclusive():
    assert target_interval("MACDEFG", 2, 5) == "ACDE"


@pytest.mark.parametrize("start,end", [(0, 2), (3, 2), (1, 9)])
def test_outside_interval_fails(start, end):
    with pytest.raises(ValueError):
        target_interval("ACDE", start, end)


def test_noncanonical_and_missing_sequences_fail():
    for sequence in ["", "ACX", "AC D", "acd"]:
        with pytest.raises(ValueError):
            target_interval(sequence, 1, 2)


def test_mutation_uses_canonical_numbering():
    assert sequence_differences("NIT", "NTT", 65) == [
        {"uniprot_position": 66, "canonical": "I", "structure": "T"}
    ]
    with pytest.raises(ValueError, match="alignment"):
        sequence_differences("NIT", "NITT", 65)
