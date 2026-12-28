from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException
from pydantic import ValidationError

from app.schemas.training import AssessmentScoreInput, CRITERION_KEYS
from app.services.training_service import (
    calculate_rag,
    calculate_total_and_rag,
    enforce_assessment_approval_permission,
    enforce_management_assessment_access,
    enforce_trainer_or_management_write,
)


def _scores_for_total(total: float):
    # Distribute total across 7 criteria cleanly within [0, 10]
    base = round(total / 7.0, 2)
    vals = [base] * 6
    last = round(total - sum(vals), 2)
    vals.append(last)
    return [AssessmentScoreInput(criterion_key=k, score=v) for k, v in zip(CRITERION_KEYS, vals)]


@pytest.mark.parametrize(
    "total,expected_rag",
    [
        (70, "GREEN"),
        (62, "GREEN"),
        (61, "AMBER"),
        (55, "AMBER"),
        (54, "RED"),
        (47, "RED"),
        (46, "RED"),
        (0, "RED"),
    ],
)
def test_rag_boundary_bands(total, expected_rag):
    assert calculate_rag(total) == expected_rag
    calc_total, calc_rag = calculate_total_and_rag(_scores_for_total(total), require_all_seven=True)
    assert calc_total == total
    assert calc_rag == expected_rag


def test_missing_criterion_blocks_submission():
    incomplete = [AssessmentScoreInput(criterion_key=k, score=8) for k in CRITERION_KEYS[:-1]]
    # Partial draft allowed (no final RAG)
    total, rag = calculate_total_and_rag(incomplete, require_all_seven=False)
    assert total == 48.0
    assert rag is None
    # Submission rejected
    with pytest.raises(HTTPException) as exc:
        calculate_total_and_rag(incomplete, require_all_seven=True)
    assert exc.value.status_code == 400


@pytest.mark.parametrize("bad_score", [-0.1, -5, 10.1, 15])
def test_score_out_of_range_rejected(bad_score):
    with pytest.raises(ValidationError):
        AssessmentScoreInput(criterion_key="SAFETY", score=bad_score)


def test_invalid_criterion_key_rejected():
    with pytest.raises(ValidationError):
        AssessmentScoreInput(criterion_key="INVALID_KEY", score=8)


def test_duplicate_criterion_rejected():
    dup = [
        AssessmentScoreInput(criterion_key="SAFETY", score=8),
        AssessmentScoreInput(criterion_key="SAFETY", score=9),
    ]
    with pytest.raises(HTTPException) as exc:
        calculate_total_and_rag(dup, require_all_seven=False)
    assert exc.value.status_code == 400


@pytest.mark.parametrize("blocked_role", ["Engineer", "Field Engineer", "Client", "CLIENT", "Viewer"])
def test_management_only_access_blocks_restricted_roles(blocked_role):
    user = MagicMock(role=blocked_role)
    with pytest.raises(HTTPException) as exc:
        enforce_management_assessment_access(user)
    assert exc.value.status_code == 403


@pytest.mark.parametrize("role", ["Ops Executive", "Resource Manager", "Trainer", "Fab Manager"])
def test_trainer_can_write_but_cannot_approve(role):
    user = MagicMock(role=role)
    enforce_management_assessment_access(user)
    enforce_trainer_or_management_write(user)
    with pytest.raises(HTTPException) as exc:
        enforce_assessment_approval_permission(user)
    assert exc.value.status_code == 403


@pytest.mark.parametrize("role", ["Main Admin", "Global Admin", "Manager", "Company Admin"])
def test_management_can_approve(role):
    user = MagicMock(role=role)
    enforce_management_assessment_access(user)
    enforce_trainer_or_management_write(user)
    enforce_assessment_approval_permission(user)

