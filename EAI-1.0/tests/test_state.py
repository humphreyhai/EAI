
import pytest

from core.state_manager import StateManager
from storage.database import Database


@pytest.fixture
def manager(tmp_path):
    """每个测试使用独立的临时数据库"""
    database = Database(tmp_path / "test_eai.db")
    return StateManager(database=database)


def test_initial_state(manager):
    state = manager.get_state()

    assert len(state) == 5

    for value in state.values():
        assert value == 0.5


def test_update_value(manager):
    result = manager.update_value("positivity", 0.9)

    assert result == pytest.approx(0.6)


def test_max_change_limit(manager):
    old_value = manager.get_value("positivity")

    manager.update_value("positivity", 1.0)

    new_value = manager.get_value("positivity")

    assert abs(new_value - old_value) <= 0.1


def test_value_range(manager):
    manager.update_value("positivity", 100)

    assert 0 <= manager.get_value("positivity") <= 1


def test_unknown_variable(manager):
    with pytest.raises(KeyError):
        manager.update_value("unknown", 0.8)


def test_reset(manager):
    manager.update_value("positivity", 0.9)
    manager.update_value("activity", 0.1)

    manager.reset_to_neutral()

    for value in manager.get_state().values():
        assert value == 0.5


def test_get_state_returns_copy(manager):
    state = manager.get_state()

    state["positivity"] = 1.0

    assert manager.get_value("positivity") == 0.5
