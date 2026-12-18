
"""
EAI-1.0
Database Manager

负责：
1. 创建 SQLite 数据库
2. 保存和读取五个状态变量
3. 保存月度重置日期等元数据
4. 不保存私人对话内容
"""

import sqlite3
import math
from pathlib import Path


class Database:

    DEFAULT_STATE = {
        "positivity": 0.5,
        "activity": 0.5,
        "input_confidence": 0.5,
        "uncertainty": 0.5,
        "engagement": 0.5,
    }

    def __init__(self, db_path=None):
        # 默认将数据库文件放在项目根目录
        if db_path is None:
            project_root = Path(__file__).resolve().parent.parent
            db_path = project_root / "eai_state.db"

        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self._initialize_database()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _initialize_database(self):
        """创建所需的数据表"""

        with self._connect() as conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS eai_state (
                    name TEXT PRIMARY KEY,
                    value REAL NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS eai_metadata (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """)

            # 首次运行时初始化五个状态变量
            for name, value in self.DEFAULT_STATE.items():
                conn.execute("""
                    INSERT OR IGNORE INTO eai_state (name, value)
                    VALUES (?, ?)
                """, (name, value))

    def load_state(self):
        """读取五个状态变量"""

        with self._connect() as conn:
            rows = conn.execute("""
                SELECT name, value FROM eai_state
            """).fetchall()

        state = self.DEFAULT_STATE.copy()

        for name, value in rows:
            if name in state:
                state[name] = float(value)

        return state

    def save_state(self, state):
        """保存五个状态变量"""

        for name in self.DEFAULT_STATE:
            if name not in state:
                raise KeyError(f"缺少状态变量：{name}")

            value = float(state[name])

            if not math.isfinite(value) or not 0 <= value <= 1:
                raise ValueError(f"状态值无效：{name} = {value}")

        with self._connect() as conn:
            for name in self.DEFAULT_STATE:
                conn.execute("""
                    INSERT INTO eai_state (name, value)
                    VALUES (?, ?)
                    ON CONFLICT(name)
                    DO UPDATE SET value = excluded.value
                """, (name, float(state[name])))

    def get_metadata(self, key):
        """读取元数据"""

        with self._connect() as conn:
            row = conn.execute("""
                SELECT value FROM eai_metadata
                WHERE key = ?
            """, (key,)).fetchone()

        return row[0] if row else None

    def set_metadata(self, key, value):
        """保存元数据"""

        with self._connect() as conn:
            conn.execute("""
                INSERT INTO eai_metadata (key, value)
                VALUES (?, ?)
                ON CONFLICT(key)
                DO UPDATE SET value = excluded.value
            """, (key, str(value)))
