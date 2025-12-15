import requests
import random
from datetime import datetime

def get_real_rate(from_c, to_c):
    """
    获取实时汇率的函数
    :param from_c: 原币种
    :param to_c: 目标币种
    :return: 实时汇率 或 模拟的随机汇率
    """
    print("正在连接服务器...")
    
    # 将币种转换为大写，因为 API 通常使用大写代码
    from_c = from_c.upper()
    to_c = to_c.upper()
    
    # 更换为新的 API 地址
    url = f"https://open.er-api.com/v6/latest/{from_c}"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # 检查 HTTP 响应状态码，如果不是 200 会抛出异常
        
        data = response.json()
        rates = data.get("rates", {})
        
        if to_c in rates:
            return rates[to_c]
        else:
            print(f"警告：找不到目标币种 {to_c} 的汇率，将切换至仿真模式。")
            # 找不到币种也切换到仿真逻辑
            return _get_simulation_rate()
            
    except requests.exceptions.RequestException as e:
        print(f"连接失败：{e}。")
        return _get_simulation_rate()
    except Exception as e:
        print(f"发生错误：{e}。")
        return _get_simulation_rate()

def _get_simulation_rate():
    """
    内部辅助函数：生成一个模拟汇率
    """
    print("网络连接受限，切换至本地仿真模式...")
    # 生成 7.15 到 7.35 之间的随机数
    random_rate = random.uniform(7.15, 7.35)
    # 保留 2 位小数
    return round(random_rate, 2)

def save_to_history(amount, from_c, to_c, result):
    """
    将交易记录保存到 CSV 文件
    :param amount: 转换金额
    :param from_c: 原币种
    :param to_c: 目标币种
    :param result: 转换结果
    """
    # 获取当前时间，格式如：2023-10-27 10:30:05
    time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 准备要写入的一行数据，使用逗号分隔
    line = f"{time_str},{amount},{from_c},{to_c},{result}\n"
    
    try:
        # 修改点：文件名改为 webapp_history.csv
        with open("webapp_history.csv", "a", encoding="utf-8") as f:
            f.write(line)
    except Exception as e:
        print(f"保存历史记录失败：{e}")

