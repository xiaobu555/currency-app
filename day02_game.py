import random

print("欢迎来到猜数字游戏！")
print("请选择难度：")
print("1. 简单模式 (1-100，7次机会)")
print("2. 困难模式 (1-1000，10次机会)")

# 1. 设置游戏模式
while True:
    choice = input("请输入 1 或 2 选择模式：")
    if choice == "1":
        upper_bound = 100
max_attempts = 7
        break
    elif choice == "2":
        upper_bound = 1000
        max_attempts = 10
        break
    else:
        print("输入无效，请输入 1 或 2。")

# 2. 生成随机数 (使用变量 upper_bound)
answer = random.randint(1, upper_bound)

print(f"\n游戏开始！我已经选择了1到{upper_bound}之间的一个整数。")
print(f"你有最多{max_attempts}次机会。")

# 3. 游戏主循环
for attempt in range(1, max_attempts + 1):
    guess = input(f"第{attempt}次，请输入你的猜测（1-{upper_bound}）：")
    
    try:
        guess_num = int(guess)
    except ValueError:
        print("请输入一个有效的整数！")
        remaining = max_attempts - attempt
        if remaining:
            print(f"你还剩{remaining}次机会。")
        continue

    # 这里的 100 也换成了 upper_bound
    if guess_num < 1 or guess_num > upper_bound:
        print(f"数字必须在1到{upper_bound}之间，请重新输入。")
        remaining = max_attempts - attempt
        if remaining:
            print(f"你还剩{remaining}次机会。")
        continue

    if guess_num < answer:
        print("太小了！")
    elif guess_num > answer:
        print("太大了！")
    else:
        print("恭喜你，猜对了！答案就是：{}".format(answer))
        break

    remaining = max_attempts - attempt
    if remaining:
        print(f"你还剩{remaining}次机会。")
else:
    print(f"很遗憾，{max_attempts}次机会用完了。正确答案是：{answer}")
