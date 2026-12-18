
"""
EAI-1.0
Main Entry

项目主启动入口。
负责启动引擎、接收输入、展示情绪分析结果和状态。
"""

from core.engine import EAIEngine


def show_state(state):
    """显示五维状态。"""

    print("\n========== 当前 EAI 状态 ==========")

    state_names = {
        "positivity": "积极程度",
        "activity": "活跃程度",
        "input_confidence": "输入可信度估计",
        "uncertainty": "不确定性",
        "engagement": "互动投入度",
    }

    for name, value in state.items():
        display_name = state_names.get(name, name)
        print(f"{display_name}: {value:.3f}")

    print("===================================\n")


def main():
    """程序主函数。"""

    print("=" * 45)
    print("          EAI-1.0")
    print("     Emotion AI System")
    print("=" * 45)

    print("\n正在初始化 EAI...")

    try:
        engine = EAIEngine()
    except Exception as error:
        print(f"\n初始化失败：{error}")
        return

    print("EAI 初始化成功！")

    show_state(engine.state_manager.get_state())

    print("你可以输入文字进行情绪分析。")
    print("输入 exit 或 quit 可以退出程序。")
    print("输入内容不会由 EAI 写入私人对话历史。")

    while True:

        try:
            user_text = input("\n你：").strip()

            if user_text.lower() in ("exit", "quit"):
                print("\nEAI 已正常退出。")
                break

            if not user_text:
                print("请输入一些文字。")
                continue

            result = engine.process_text(user_text)

            print("\n========== 分析结果 ==========")
            print(f"情绪类别：{result['emotion']}")
            print(f"识别置信度：{result['confidence']:.2f}")

            print(
                f"是否更新状态："
                f"{'是' if result['updated'] else '否'}"
            )

            print(f"处理原因：{result['reason']}")
            print("==============================")

            show_state(result["state"])

        except KeyboardInterrupt:
            print("\n\n收到退出指令，EAI 已退出。")
            break

        except EOFError:
            print("\n输入流已结束，EAI 已退出。")
            break

        except (TypeError, ValueError) as error:
            print(f"\n输入处理失败：{error}")

        except Exception as error:
            print(f"\n程序发生内部错误：{error}")


if __name__ == "__main__":
    main()
