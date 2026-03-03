import random

money = 200
reputation = 50
tech = 0
year = 1

print("欢迎来到《创业模拟器》！")
print("目标：活过 20 年，并尽可能赚钱。")
print("----------------------------------")

while year <= 20 and money > 0:
    print(f"\n📅 第 {year} 年")
    print(f"💰 资金: {money}")
    print(f"⭐ 口碑: {reputation}")
    print(f"🧪 技术积累: {tech}")

    print("\n选择你的策略：")
    print("1. 保守发展")
    print("2. 市场扩张")
    print("3. 研发投入")
    print("4. 裁员降本")

    choice = input("请输入选项 (1-4): ")

    market = random.randint(-30, 30)

    if choice == "1":
        change = 20 + market//2
        money += change
        print(f"稳扎稳打，资金变化: {change}")

    elif choice == "2":
        change = 30 + market
        money += change
        reputation += 5
        print(f"大胆扩张，资金变化: {change}")

    elif choice == "3":
        cost = 20
        money -= cost
        tech += 20
        print(f"投入研发，花费 {cost}")

        if tech >= 30 and random.random() < 0.4:
            bonus = 80
            money += bonus
            print("🚀 技术突破！获得爆发收益:", bonus)

    elif choice == "4":
        gain = 15
        money += gain
        reputation -= 20
        print(f"裁员降本，资金增加 {gain}，口碑下降")

    else:
        print("无效操作，本年错失机会...")

    # 随机事件
    event_roll = random.random()
    if event_roll < 0.15:
        loss = 25
        money -= loss
        print("💥 黑天鹅事件！损失:", loss)
    elif event_roll > 0.85:
        gain = 40
        money += gain
        print("🎉 获得投资！资金增加:", gain)

    year += 1

if money <= 0:
    print("\n💀 公司破产了，你的创业之路结束。")
else:
    print("\n🎉 恭喜！你成功撑过 20 年！")
    print("最终资金:", money)
