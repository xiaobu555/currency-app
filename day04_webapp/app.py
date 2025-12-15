import streamlit as st
import pandas as pd
from utils import get_real_rate, save_to_history

def main():
    st.title("💰 AI 智能汇率转换器")
    
    # 1. 第一行：输入金额（独占一行，保证宽度）
    amount = st.number_input("请输入金额", min_value=0.0, value=100.0, step=10.0)
    
    # 2. 第二行：两个币种选择框并排（严格对齐）
    col1, col2 = st.columns(2)
    
    with col1:
        from_c = st.selectbox("原币种", ["USD", "CNY", "EUR", "JPY", "GBP"])
        
    with col2:
        to_c = st.selectbox("目标币种", ["CNY", "USD", "EUR", "JPY", "GBP"])

    if st.button("开始转换"):
        # 调用 utils 中的函数
        with st.spinner('正在获取实时汇率...'):
            rate = get_real_rate(from_c, to_c)
            result = amount * rate
            
            # 保存历史记录
            save_to_history(amount, from_c, to_c, result)
        
        # 显示结果
        st.success(f"转换成功！汇率: {rate}")
        st.metric(label=f"{amount} {from_c} =", value=f"{result:.2f} {to_c}")

    # --- 数据展示区域 ---
    st.write("---") # 分割线
    
    try:
        # 读取 CSV 文件，手动指定列名
        df = pd.read_csv("webapp_history.csv", 
                         header=None, 
                         names=["时间", "金额", "原币种", "目标币种", "转换结果"])
        
        # 计算汇率列（防止金额为0导致报错，虽然输入限制了0，但为了安全）
        df["汇率"] = df["转换结果"] / df["金额"]
        
        # 1. 展示最近交易记录
        st.subheader("📝 最近交易记录")
        # 取最近 5 条，并倒序排列（最新的在最上面）
        st.dataframe(df.tail(5).iloc[::-1])
        
        # 2. 展示汇率趋势
        st.subheader("📊 历史汇率趋势")
        # 画图只需要展示汇率的变化
        st.line_chart(df["汇率"])
        
    except FileNotFoundError:
        st.info("暂无历史记录，请先进行一次转换。")
    except Exception as e:
        st.error(f"读取历史记录出错: {e}")

if __name__ == "__main__":
    main()
