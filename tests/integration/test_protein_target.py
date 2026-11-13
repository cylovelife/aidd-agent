"""Immutable protein inputs and output preservation.

@author cylovelife
"""

import json

import pytest

from aidd_agent.adapters.protein_target import prepare_il7ra


def test_source_mismatch_fails_before_writing(tmp_path):
    (tmp_path / "source").write_text("changed")
    lock = tmp_path / "lock.json"
    lock.write_text(json.dumps({"sources": {"source": {"sha256": "wrong"}}}))
    output = tmp_path / "out"
    with pytest.raises(ValueError, match="checksum"):
        prepare_il7ra(tmp_path, lock, output)
    assert not output.exists()


def test_existing_output_is_never_overwritten(tmp_path):
    output = tmp_path / "out"
    output.mkdir()
    marker = output / "previous-result"
    marker.write_text("preserve")
    with pytest.raises(FileExistsError):
        prepare_il7ra(tmp_path, tmp_path / "missing-lock", output)
    assert marker.read_text() == "preserve"
