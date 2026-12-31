
import re


class EmotionDetector:
    """
    基于关键词的情绪表达识别器。

    只分析文本表达倾向，不代表对真实情绪的判断。
    不保存输入文本。
    """

    EMOTIONS = {
        "positive": [
            "开心", "高兴", "快乐", "喜欢",
            "满意", "太好了", "棒", "优秀",
            "感谢", "谢谢", "期待", "兴奋",
            "幸福", "愉快", "不错",
            "happy", "great", "good", "love",
            "excellent", "wonderful", "thanks",
            "excited", "glad", "pleased"
        ],
        "negative": [
            "难过", "伤心", "失望", "生气",
            "讨厌", "烦", "糟糕", "痛苦",
            "焦虑", "沮丧", "郁闷", "担心",
            "害怕", "失落", "不舒服",
            "sad", "angry", "bad", "terrible",
            "disappointed", "upset", "worried",
            "anxious", "hate", "awful"
        ]
    }

    CHINESE_NEGATION = re.compile(
        r"(一点也不|一点都不|并不|不是很|不是太|"
        r"不太|不再|没有|没|不|未|从不)\s*$"
    )

    ENGLISH_NEGATION = re.compile(
        r"\b(?:not|never|no|don't|doesn't|"
        r"didn't|isn't|aren't|wasn't|weren't|"
        r"cannot|can't)\s*$",
        re.IGNORECASE
    )

    def _find_matches(self, text, word):
        # 英文关键词使用完整单词匹配
        if word.isascii() and word.isalpha():
            pattern = r"\b" + re.escape(word) + r"\b"
        else:
            # 中文关键词使用普通子字符串匹配
            pattern = re.escape(word)

        return re.finditer(pattern, text, re.IGNORECASE)

    def _is_negated(self, text, start):
        prefix = text[max(0, start - 20):start]

        if self.CHINESE_NEGATION.search(prefix):
            return True

        if self.ENGLISH_NEGATION.search(prefix):
            return True

        return False

    def analyze(self, text: str) -> dict:
        if not isinstance(text, str):
            raise TypeError("输入必须是字符串")

        text = text.strip().lower()

        if not text:
            return {
                "emotion": "unknown",
                "confidence": 0.0,
                "uncertain": True
            }

        positive_count = 0
        negative_count = 0
        negated_negative_count = 0

        for emotion, words in self.EMOTIONS.items():
            for word in words:
                for match in self._find_matches(text, word):
                    negated = self._is_negated(
                        text, match.start()
                    )

                    if negated:
                        if emotion == "positive":
                            negative_count += 1
                        else:
                            negated_negative_count += 1
                        continue

                    if emotion == "positive":
                        positive_count += 1
                    else:
                        negative_count += 1

        if positive_count > 0 and negative_count > 0:
            return {
                "emotion": "mixed",
                "confidence": 0.6,
                "uncertain": True
            }

        if positive_count > 0:
            return {
                "emotion": "positive",
                "confidence": min(
                    0.95, 0.6 + 0.1 * positive_count
                ),
                "uncertain": False
            }

        if negative_count > 0:
            return {
                "emotion": "negative",
                "confidence": min(
                    0.95, 0.6 + 0.1 * negative_count
                ),
                "uncertain": False
            }

        # 只有被否定的消极词，没有其他明确情绪
        # 不直接推断为积极情绪
        return {
            "emotion": "unknown",
            "confidence": 0.0,
            "uncertain": True
        }
