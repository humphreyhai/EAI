
"""
EAI-1.0
Emotion State Manager

负责：
1. 管理五个状态变量
2. 自动更新并保存状态
3. 程序启动时恢复状态
4. 每月自动恢复中性状态
5. 保证状态数值始终在配置范围内

本模块不保存私人对话内容。
"""

from datetime import datetime
from typing import Dict
import math

from storage.database import Database

from config.settings import (
    DEFAULT_STATE_VALUE,
    STATE_NAMES,
    STATE_UPDATE_ALPHA,
    MAX_STATE_CHANGE,
    MIN_STATE_VALUE,
    MAX_STATE_VALUE,
    ENABLE_MONTHLY_RESET,
)


class StateManager:

    # 从统一配置文件加载状态定义
    DEFAULT_STATE = {
        name: DEFAULT_STATE_VALUE
        for name in STATE_NAMES
    }

    ALPHA = STATE_UPDATE_ALPHA
    MAX_CHANGE = MAX_STATE_CHANGE

    def __init__(self, database=None):

        # 默认使用 SQLite，也允许注入独立数据库
        self.database = (
            database if database is not None else Database()
        )

        # 从数据库恢复状态
        self._state = self.database.load_state()

        # 检查状态完整性
        for name in self.DEFAULT_STATE:
            value = self._state.get(
                name,
                DEFAULT_STATE_VALUE
            )
            self._state[name] = self._clamp(value)

        # 检查月度重置
        if ENABLE_MONTHLY_RESET:

            current_month = self._current_month()

            last_reset_month = self.database.get_metadata(
                "last_reset_month"
            )

            if last_reset_month is None:
                self.database.set_metadata(
                    "last_reset_month",
                    current_month
                )
                self.last_reset_month = current_month

            else:
                self.last_reset_month = last_reset_month

                if current_month != last_reset_month:
                    self.reset_to_neutral()

        else:
            self.last_reset_month = None

        # 保存整理后的状态
        self.database.save_state(self._state)

    @staticmethod
    def _current_month():
        return datetime.now().astimezone().strftime("%Y-%m")

    @staticmethod
    def _clamp(value: float) -> float:

        value = float(value)

        if not math.isfinite(value):
            raise ValueError("状态值必须是有限数字")

        return max(
            MIN_STATE_VALUE,
            min(MAX_STATE_VALUE, value)
        )

    def get_state(self) -> Dict[str, float]:

        self.check_monthly_reset()

        return self._state.copy()

    def get_value(self, name: str) -> float:

        if name not in self._state:
            raise KeyError(f"未知状态变量：{name}")

        self.check_monthly_reset()

        return self._state[name]

    def update_value(
        self,
        name: str,
        target: float
    ) -> float:

        if name not in self._state:
            raise KeyError(f"未知状态变量：{name}")

        # 更新前检查是否跨月
        self.check_monthly_reset()

        target = self._clamp(target)

        old_value = self._state[name]

        change = self.ALPHA * (target - old_value)

        change = max(
            -self.MAX_CHANGE,
            min(self.MAX_CHANGE, change)
        )

        new_value = self._clamp(old_value + change)

        self._state[name] = new_value

        # 自动保存
        self.database.save_state(self._state)

        return new_value

    def update_multiple(
        self,
        targets: Dict[str, float]
    ) -> Dict[str, float]:

        for name, target in targets.items():
            self.update_value(name, target)

        return self.get_state()

    def reset_to_neutral(self):

        for name in self._state:
            self._state[name] = DEFAULT_STATE_VALUE

        self.last_reset_month = self._current_month()

        # 保存状态和重置日期
        self.database.save_state(self._state)

        self.database.set_metadata(
            "last_reset_month",
            self.last_reset_month
        )

    def check_monthly_reset(self):
        """检查月份变化，跨月时恢复中性状态。"""

        if not ENABLE_MONTHLY_RESET:
            return False

        current_month = self._current_month()

        last_reset_month = self.database.get_metadata(
            "last_reset_month"
        )

        # 如果还没有重置记录，先记录当前月份
        if last_reset_month is None:
            self.database.set_metadata(
                "last_reset_month",
                current_month
            )
            self.last_reset_month = current_month
            return False

        # 同一个月，不执行重置
        if current_month == last_reset_month:
            self.last_reset_month = current_month
            return False

        # 跨月，恢复中性状态并保存
        self.reset_to_neutral()

        return True

    def __str__(self):

        return "\n".join(
            f"{name}: {value:.3f}"
            for name, value in self._state.items()
        )
