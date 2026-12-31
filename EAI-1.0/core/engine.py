
"""
EAI-1.0
Engine

负责协调：
1. EmotionDetector：识别情绪
2. EmotionMapper：映射状态更新目标
3. StateManager：更新并保存状态

不保存输入文本或私人对话历史。
"""

from emotion.detector import EmotionDetector
from core.emotion_mapper import EmotionMapper
from core.state_manager import StateManager
from adapters.factory import create_adapter

class EAIEngine:

    def __init__(
            self,
            detector=None,
            mapper=None,
            state_manager=None,
            model_adapter=None
    ):
        self.detector = (
            detector if detector is not None else EmotionDetector()
        )

        self.mapper = (
            mapper if mapper is not None else EmotionMapper()
        )

        self.state_manager = (
            state_manager if state_manager is not None else StateManager()
        )

        if model_adapter is not None:
            self.model_adapter = model_adapter
        else:
            self.model_adapter = create_adapter()

    def process_text(self, text: str) -> dict:
        """处理一段输入文本，不保存或返回原始输入文本。"""

        if not isinstance(text, str):
            raise TypeError("输入内容必须是字符串")

        if not text.strip():
            raise ValueError("输入内容不能为空")

        # 1. 识别情绪
        emotion_result = self.detector.analyze(text)

        if not isinstance(emotion_result, dict):
            raise TypeError("情绪识别结果必须是字典")

        required_fields = {"emotion", "confidence", "uncertain"}

        if not required_fields.issubset(emotion_result):
            raise ValueError("情绪识别结果缺少必要字段")

        # 2. 映射状态更新目标
        mapping = self.mapper.map_emotion(emotion_result)

        if not isinstance(mapping, dict):
            raise TypeError("状态映射结果必须是字典")

        if "should_update" not in mapping:
            raise ValueError("状态映射结果缺少 should_update")

        if not isinstance(mapping["should_update"], bool):
            raise TypeError("should_update 必须是布尔值")

        # 3. 根据映射结果决定是否更新
        if mapping["should_update"]:
            targets = mapping.get("targets")

            if not isinstance(targets, dict) or not targets:
                raise ValueError("状态更新目标无效")

            self.state_manager.update_multiple(targets)

        # 4. 获取最新状态
        current_state = self.state_manager.get_state()

        # 5. 返回结果，不包含原始输入文本
        return {
            "emotion": emotion_result["emotion"],
            "confidence": emotion_result["confidence"],
            "uncertain": emotion_result["uncertain"],
            "updated": mapping["should_update"],
            "reason": mapping.get("reason", "unspecified"),
            "state": current_state
        }

