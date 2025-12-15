from utils import get_real_rate, save_to_history

def main():
    print("欢迎使用汇率转换器！")
    
    try:
        amount = float(input("请输入金额: "))
        
        # 增加默认值逻辑：如果用户直接回车，默认为 CNY
        from_c = input("请输入原币种 (默认 CNY): ").strip()
        if not from_c:
            from_c = "CNY"
            
        # 增加默认值逻辑：如果用户直接回车，默认为 USD
        to_c = input("请输入目标币种 (默认 USD): ").strip()
        if not to_c:
            to_c = "USD"
        
        # 调用新的获取实时汇率的函数
        rate = get_real_rate(from_c, to_c)
        result = amount * rate
        
        print(f"\n汇率: {rate}")
        print(f"{amount} {from_c} = {result} {to_c}")
        
        # 保存到历史记录
        save_to_history(amount, from_c, to_c, result)
        print("已保存至历史记录")
        
    except ValueError:
        print("输入金额无效，请输入数字。")

if __name__ == "__main__":
    main()
