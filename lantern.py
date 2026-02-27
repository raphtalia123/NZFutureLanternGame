from itertools import product
from collections import Counter


class LanternGame:
    def __init__(self):
        # 花灯数量固定为5个
        self.n_lanterns = 5

        # 颜色循环顺序（固定）：蓝→紫→黄→橙→红→蓝
        self.colors = {
            1: '蓝色',
            2: '紫色',
            3: '黄色',
            4: '橙色',
            5: '红色'
        }

    def rotate(self, color_num, steps):
        """
        旋转花灯
        color_num: 当前颜色编号(1-5)
        steps: 旋转次数
        返回: 旋转后的颜色编号(1-5)
        """
        # 转换为0-4索引，旋转后再转回1-5编号
        return ((color_num - 1 + steps) % 5) + 1

    def find_optimal_solution(self, current_colors, max_steps):
        """
        找到最优解
        current_colors: 5个花灯的当前颜色编号列表 [1-5]
        max_steps: 最大旋转次数
        """
        best_solution = None
        max_same_color = 0

        # 生成所有可能的旋转组合 (每个花灯可以旋转0-4次)
        for rotation_combo in product(range(5), repeat=self.n_lanterns):
            # 检查总旋转次数
            total_steps = sum(rotation_combo)
            if total_steps > max_steps:
                continue

            # 计算旋转后的颜色
            final_colors = [self.rotate(current_colors[i], rotation_combo[i])
                            for i in range(self.n_lanterns)]

            # 统计相同颜色的最大数量
            color_counts = Counter(final_colors)
            max_count = max(color_counts.values())

            # 更新最优解（如果数量相同，选择使用步数更少的）
            if (max_count > max_same_color or
                    (max_count == max_same_color and
                     (best_solution is None or total_steps < best_solution['total_steps']))):
                max_same_color = max_count
                best_solution = {
                    'rotations': rotation_combo,
                    'total_steps': total_steps,
                    'final_colors': final_colors,
                    'max_count': max_count,
                    'target_color': max(color_counts, key=color_counts.get)
                }

        return best_solution

    def print_solution(self, current_colors, solution):
        """打印解决方案"""
        print("\n" + "=" * 70)
        print("🏮 花灯旋转最优解 🏮")
        print("=" * 70)

        print("\n【颜色编号】")
        print("  1=蓝色  2=紫色  3=黄色  4=橙色  5=红色")
        print("  循环顺序: 蓝→紫→黄→橙→红→蓝")

        print("\n【初始状态】")
        for i, color_num in enumerate(current_colors):
            print(f"  花灯{i + 1}: {color_num} ({self.colors[color_num]})")

        print(f"\n【操作步骤】(共使用 {solution['total_steps']} 次)")
        operations = []
        for i, steps in enumerate(solution['rotations']):
            if steps > 0:
                operations.append({
                    'lantern': i + 1,
                    'steps': steps,
                    'from_num': current_colors[i],
                    'to_num': solution['final_colors'][i],
                    'from_color': self.colors[current_colors[i]],
                    'to_color': self.colors[solution['final_colors'][i]]
                })

        if operations:
            for op in operations:
                print(f"  → 旋转花灯{op['lantern']} {op['steps']}次: "
                      f"{op['from_num']}({op['from_color']}) → {op['to_num']}({op['to_color']})")
        else:
            print("  → 无需旋转！当前已是最优状态")

        print(f"\n【最终状态】")
        target = solution['target_color']
        for i, color_num in enumerate(solution['final_colors']):
            mark = "✓" if color_num == target else " "
            print(f"  花灯{i + 1}: {color_num} ({self.colors[color_num]}) {mark}")

        print(f"\n【结果】")
        print(f"  🎯 目标颜色: {target} ({self.colors[target]})")
        print(f"  ✨ 相同颜色数量: {solution['max_count']} 个")
        print(f"  💡 使用次数: {solution['total_steps']}/{solution.get('max_steps', '∞')}")
        print("=" * 70)

    def solve(self):
        """交互式求解"""
        print("\n" + "=" * 70)
        print("🏮 花灯旋转求解器 (固定5个花灯) 🏮")
        print("=" * 70)
        print("\n颜色编号说明:")
        print("  1 = 蓝色")
        print("  2 = 紫色")
        print("  3 = 黄色")
        print("  4 = 橙色")
        print("  5 = 红色")
        print("\n颜色变化规律: 蓝→紫→黄→橙→红→蓝 (循环)")
        print("=" * 70)

        # 输入当前5个花灯的颜色
        current_colors = []
        print(f"\n请输入5个花灯的当前颜色编号 (1-5):")
        for i in range(self.n_lanterns):
            while True:
                try:
                    color = int(input(f"  花灯{i + 1}的颜色编号: "))
                    if 1 <= color <= 5:
                        current_colors.append(color)
                        break
                    else:
                        print("  ❌ 请输入1-5之间的数字！")
                except ValueError:
                    print("  ❌ 请输入有效的数字！")

        # 输入最大旋转次数
        while True:
            try:
                max_steps = int(input("\n请输入最大旋转次数: "))
                if max_steps >= 0:
                    break
                print("❌ 旋转次数不能为负数！")
            except ValueError:
                print("❌ 请输入有效的数字！")

        # 计算最优解
        print("\n⏳ 正在计算最优解...")
        solution = self.find_optimal_solution(current_colors, max_steps)

        if solution:
            solution['max_steps'] = max_steps  # 添加限制信息
            self.print_solution(current_colors, solution)
        else:
            print("\n❌ 未找到有效解！")

        return solution


def main():
    game = LanternGame()

    # 示例1：解决你的问题
    print("\n【示例1：你的问题】")
    current_colors = [3, 5, 2, 4, 4]  # 黄色、红色、紫色、橙色、橙色
    max_steps = 3

    print(f"初始颜色: {current_colors} (3=黄 5=红 2=紫 4=橙 4=橙)")
    print(f"最大次数: {max_steps}")

    solution = game.find_optimal_solution(current_colors, max_steps)
    if solution:
        solution['max_steps'] = max_steps
        game.print_solution(current_colors, solution)

    # 示例2：另一个案例
    print("\n\n【示例2：另一个案例】")
    current_colors = [1, 2, 3, 4, 5]  # 蓝、紫、黄、橙、红
    max_steps = 5

    print(f"初始颜色: {current_colors} (五种不同颜色)")
    print(f"最大次数: {max_steps}")

    solution = game.find_optimal_solution(current_colors, max_steps)
    if solution:
        solution['max_steps'] = max_steps
        game.print_solution(current_colors, solution)

    # 交互模式
    print("\n\n")
    while True:
        choice = input("是否继续使用交互模式求解? (y/n): ").strip().lower()
        if choice == 'y':
            game.solve()
            print("\n")
        elif choice == 'n':
            print("\n👋 感谢使用！🏮\n")
            break
        else:
            print("请输入 y 或 n")


if __name__ == "__main__":
    main()