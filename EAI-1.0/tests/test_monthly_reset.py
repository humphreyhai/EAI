
import pytest

from core.state_manager import StateManager
from storage.database import Database


def create_manager(tmp_path):
    database = Database(tmp_path / "monthly_test.db")
    return StateManager(database=database)


def test_same_month_does_not_reset(tmp_path, monkeypatch):
    monkeypatch.setattr(
        StateManager,
        "_current_month",
        staticmethod(lambda: "2026-12")
    )

    manager = create_manager(tmp_path)

    manager.update_value("positivity", 0.9)

    # 同一个月重新创建管理器
    manager2 = create_manager(tmp_path)

    assert manager2.get_value("positivity") == pytest.approx(0.6)


def test_cross_month_resets_state(tmp_path, monkeypatch):
    monkeypatch.setattr(
        StateManager,
        "_current_month",
        staticmethod(lambda: "2026-12")
    )

    manager = create_manager(tmp_path)
    manager.update_value("positivity", 0.9)

    # 模拟进入下一个月
    monkeypatch.setattr(
        StateManager,
        "_current_month",
        staticmethod(lambda: "2027-01")
    )

    # 读取时应自动触发月度重置
    state = manager.get_state()

    for value in state.values():
        assert value == 0.5


def test_cross_month_reset_is_saved(tmp_path, monkeypatch):
    monkeypatch.setattr(
        StateManager,
        "_current_month",
        staticmethod(lambda: "2026-12")
    )

    manager = create_manager(tmp_path)
    manager.update_value("positivity", 0.9)

    # 模拟跨月
    monkeypatch.setattr(
        StateManager,
        "_current_month",
        staticmethod(lambda: "2027-01")
    )

    manager.check_monthly_reset()

    # 使用同一个数据库重新创建管理器
    manager2 = create_manager(tmp_path)

    state = manager2.get_state()

    for value in state.values():
        assert value == 0.5

    assert manager2.database.get_metadata(
        "last_reset_month"
    ) == "2027-01"
