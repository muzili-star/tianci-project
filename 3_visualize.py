# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False


# 读取清洗好的数据
df = pd.read_csv('daily_stats.csv')

# 把日期列变成真正的日期格式
df['report_date'] = pd.to_datetime(df['report_date'])

# 画图：申购和赎回金额
plt.figure(figsize=(15, 6))
plt.plot(df['report_date'], df['total_purchase_amt'], label='申购金额', color='blue')
plt.plot(df['report_date'], df['total_redeem_amt'], label='赎回金额', color='red')
plt.xlabel('日期')
plt.ylabel('金额')
plt.title('每日申购与赎回金额走势')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print("✅ 图表已显示，关掉图表窗口继续")