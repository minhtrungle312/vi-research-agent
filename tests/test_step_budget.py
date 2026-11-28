import pytest

from vi_research_agent.pipeline.step_budget import StepBudget, WorkflowLimitExceeded


def test_consume_within_budget_does_not_raise():
    budget = StepBudget(max_steps=5)
    budget.consume(3)
    assert budget.used == 3
    assert budget.remaining == 2
    assert not budget.exhausted


def test_consume_exactly_to_limit_is_allowed():
    budget = StepBudget(max_steps=3)
    budget.consume(3)
    assert budget.exhausted
    assert budget.remaining == 0


def test_consume_beyond_limit_raises():
    budget = StepBudget(max_steps=2)
    budget.consume(2)
    with pytest.raises(WorkflowLimitExceeded):
        budget.consume(1)


def test_remaining_never_negative():
    budget = StepBudget(max_steps=1)
    with pytest.raises(WorkflowLimitExceeded):
        budget.consume(5)
    assert budget.remaining == 0
