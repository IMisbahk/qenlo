from __future__ import annotations

import pytest

from qenlo import Collection, Record
from qenlo._collection import _validate_i64, _validate_u64


@pytest.mark.parametrize("value", [True, False])
def test_validate_u64_rejects_bool(value: bool) -> None:
    with pytest.raises(ValueError, match="unsigned 64-bit"):
        _validate_u64(value, "id")


@pytest.mark.parametrize("value", [True, False])
def test_validate_i64_rejects_bool(value: bool) -> None:
    with pytest.raises(ValueError, match="signed 64-bit"):
        _validate_i64(value, "timestamp")


@pytest.mark.parametrize("value", [0, 1, 2**64 - 1])
def test_validate_u64_accepts_boundaries(value: int) -> None:
    _validate_u64(value, "id")


@pytest.mark.parametrize("value", [-(2**63), -1, 0, 2**63 - 1])
def test_validate_i64_accepts_boundaries(value: int) -> None:
    _validate_i64(value, "timestamp")


@pytest.mark.parametrize(
    "validate, value",
    [
        (_validate_u64, -1),
        (_validate_u64, 2**64),
        (_validate_i64, -(2**63) - 1),
        (_validate_i64, 2**63),
    ],
)
def test_validate_still_rejects_out_of_range(validate, value: int) -> None:
    with pytest.raises(ValueError):
        validate(value, "value")


def test_bool_rejected_through_public_paths_before_native_call() -> None:
    # _config_values validates the budget before any native call.
    with pytest.raises(ValueError, match="unsigned 64-bit"):
        Collection.memory(3, gpu_allocation_budget_bytes=True)  # type: ignore[arg-type]
    # add() validates id/user_id/timestamp before any native call.
    with Collection.memory(3) as db:
        with pytest.raises(ValueError, match="unsigned 64-bit"):
            db.add(Record(True, 7, 0, (1.0, 0.0, 0.0)))  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="unsigned 64-bit"):
            db.add(Record(9, False, 0, (1.0, 0.0, 0.0)))  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="signed 64-bit"):
            db.add(Record(9, 7, True, (1.0, 0.0, 0.0)))  # type: ignore[arg-type]
