import random

def guess_number():
    # 生成一个1到100之间的随机数
    number = random.randint(1, 100)
    attempts = 5
    print("欢迎来到猜数字游戏！你有5次机会猜一个1到100之间的数字。")

    while attempts > 0:
        try:
            guess = int(input(f"你还有{attempts}次机会。请输入你的猜测: "))
            if guess < number:
                print("猜的数字小了！")
            elif guess > number:
                print("猜的数字大了！")
            else:
                print("恭喜你，猜对了！")
                break
            attempts -= 1
        except ValueError:
            print("请输入有效的数字！")

    if attempts == 0:
        print(f"游戏结束！正确的数字是: {number}")

# 运行游戏
guess_number()
