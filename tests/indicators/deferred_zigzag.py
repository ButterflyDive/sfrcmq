# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Explicit TASK-024 comparisons; excluded from default discovery by filename only."""
import pytest

from indicators import archive_partition as archive


@pytest.mark.parametrize('case_id', [case['id'] for case in archive.DEFERRED_CASES])
def test_archive_case(reference, case_id):
    archive.run_archive_case(reference, case_id)
