
"""
EAI-1.0
Settings

集中管理项目的基础配置。
"""

# =========================
# 状态管理配置
# =========================

DEFAULT_STATE_VALUE = 0.5

STATE_NAMES = (
    "positivity",
    "activity",
    "input_confidence",
    "uncertainty",
    "engagement",
)

# =========================
# 状态更新配置
# =========================

STATE_UPDATE_ALPHA = 0.25

MAX_STATE_CHANGE = 0.1

MIN_STATE_VALUE = 0.0

MAX_STATE_VALUE = 1.0

# =========================
# 情绪识别配置
# =========================

MIN_EMOTION_CONFIDENCE = 0.70

# =========================
# 月度重置配置
# =========================

ENABLE_MONTHLY_RESET = True

# =========================
# 配置合法性检查
# =========================

def validate_settings():

    if not (
        MIN_STATE_VALUE
        <= DEFAULT_STATE_VALUE
        <= MAX_STATE_VALUE
    ):
        raise ValueError("默认状态值超出合法范围")

    if not 0 < STATE_UPDATE_ALPHA <= 1:
        raise ValueError("STATE_UPDATE_ALPHA 必须在 0~1 之间")

    if not 0 < MAX_STATE_CHANGE <= (
        MAX_STATE_VALUE - MIN_STATE_VALUE
    ):
        raise ValueError("MAX_STATE_CHANGE 配置无效")

    if not 0 <= MIN_EMOTION_CONFIDENCE <= 1:
        raise ValueError("MIN_EMOTION_CONFIDENCE 必须在 0~1 之间")

    if not isinstance(ENABLE_MONTHLY_RESET, bool):
        raise ValueError("ENABLE_MONTHLY_RESET 必须是布尔值")

    if len(STATE_NAMES) != len(set(STATE_NAMES)):
        raise ValueError("STATE_NAMES 不能包含重复名称")

    if not STATE_NAMES:
        raise ValueError("STATE_NAMES 不能为空")


validate_settings()


# =========================
# 语言模型配置
# =========================

MODEL_PROVIDER = "none"

MODEL_NAME = ""

MODEL_API_KEY_ENV = "EAI_API_KEY"

MODEL_TIMEOUT = 30
