
"""
EAI-1.0
Emotion Mapper

负责：
1. 将情绪识别结果转换为五维状态更新目标
2. 根据置信度决定是否更新
3. 无法判断或混合情绪时保持原状态
4. 不保存私人对话内容
"""

from config.settings import MIN_EMOTION_CONFIDENCE


class EmotionMapper:

    MIN_CONFIDENCE = MIN_EMOTION_CONFIDENCE

    # 情绪类别对应的状态更新目标
    EMOTION_TARGETS = {
        "positive": {
            "positivity": 0.7,
            "activity": 0.6,
            "engagement": 0.7,
        },

        "negative": {
            "positivity": 0.3,
            "activity": 0.4,
            "engagement": 0.4,
        },

        "neutral": {
            "positivity": 0.5,
            "activity": 0.5,
            "engagement": 0.5,
        },
    }

    def map_emotion(self, result: dict) -> dict:
        """
        将情绪识别结果转换为状态更新目标。

        返回：
        {
            "should_update": bool,
            "targets": dict,
            "reason": str
        }
        """

        if not isinstance(result, dict):
            raise TypeError("情绪识别结果必须是字典")

        emotion = result.get("emotion")
        confidence = result.get("confidence")
        uncertain = result.get("uncertain", False)

        # 混合情绪：不更新状态
        if emotion == "mixed":
            return {
                "should_update": False,
                "targets": {},
                "reason": "mixed_emotion"
            }

        # 无法判断：不更新状态
        if emotion == "unknown":
            return {
                "should_update": False,
                "targets": {},
                "reason": "unknown_emotion"
            }

        # 其他不支持的类别
        if emotion not in self.EMOTION_TARGETS:
            return {
                "should_update": False,
                "targets": {},
                "reason": "unsupported_emotion"
            }

        if not isinstance(uncertain, bool):
            raise ValueError("uncertain 必须是布尔值")

        if uncertain:
            return {
                "should_update": False,
                "targets": {},
                "reason": "uncertain_result"
            }

        if isinstance(confidence, bool) or not isinstance(
            confidence, (int, float)
        ):
            raise ValueError("confidence 必须是数字")

        if not 0 <= confidence <= 1:
            raise ValueError("confidence 必须在 0~1 之间")

        if confidence < self.MIN_CONFIDENCE:
            return {
                "should_update": False,
                "targets": {},
                "reason": "low_confidence"
            }

        return {
            "should_update": True,
            "targets": self.EMOTION_TARGETS[emotion].copy(),
            "reason": "accepted"
        }
