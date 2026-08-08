"""
石头剪刀布游戏
玩家与电脑对战，支持多轮游戏和计分统计
"""

import random


def get_computer_choice():
    """电脑随机出拳"""
    return random.choice(['石头', '剪刀', '布'])


def determine_winner(player, computer):
    """判断胜负，返回 1(玩家胜)、-1(电脑胜)、0(平局)"""
    if player == computer:
        return 0
    winning_map = {
        '石头': '剪刀',
        '剪刀': '布',
        '布': '石头'
    }
    if winning_map[player] == computer:
        return 1
    return -1


def get_valid_choice():
    """获取玩家有效输入"""
    valid = {'1': '石头', '2': '剪刀', '3': '布'}
    while True:
        choice = input("请输入你的选择 (1.石头  2.剪刀  3.布): ").strip()
        if choice in valid:
            return valid[choice]
        print("无效输入，请重新输入！")


def play_round():
    """进行一轮游戏"""
    player = get_valid_choice()
    computer = get_computer_choice()
    print(f"你出了{player}，电脑出了{computer}")

    result = determine_winner(player, computer)
    if result == 1:
        print(">>> 你赢了！")
    elif result == -1:
        print(">>> 你输了！")
    else:
        print(">>> 平局！")
    return result


def main():
    """主游戏循环"""
    print("=" * 40)
    print("    欢迎来到石头剪刀布游戏！")
    print("=" * 40)

    wins, losses, draws = 0, 0, 0

    while True:
        result = play_round()
        if result == 1:
            wins += 1
        elif result == -1:
            losses += 1
        else:
            draws += 1

        print(f"当前战绩：胜{wins} 负{losses} 平{draws}")
        print()

        selection = input("再来一局？(Y/n): ").strip().lower()
        if selection in ('n', 'no', '否'):
            break
        print()

    print()
    print("=" * 40)
    print(f"游戏结束！最终战绩：胜{wins} 负{losses} 平{draws}")
    total = wins + losses + draws
    if total > 0:
        win_rate = wins / total * 100
        print(f"胜率：{win_rate:.1f}%")
    print("=" * 40)


if __name__ == '__main__':
    main()
