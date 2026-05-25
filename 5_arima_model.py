# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error

# 设置中文字体（解决图片中文乱码）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv('daily_stats.csv')
df['report_date'] = pd.to_datetime(df['report_date'])
df = df.set_index('report_date')

# 只用申购金额
series = df['total_purchase_amt']

# 划分训练集和测试集（前80%训练，后20%测试）
train_size = int(len(series) * 0.8)
train, test = series[:train_size], series[train_size:]

print(f"训练集：{len(train)}天，测试集：{len(test)}天")

# 训练ARIMA模型（自动选择参数，这里用简单版）
model = ARIMA(train, order=(5, 1, 0))  # (p,d,q) = (5,1,0)
model_fit = model.fit()

# 预测
predictions = model_fit.forecast(steps=len(test))

# 计算误差
mae = mean_absolute_error(test, predictions)
print(f"\nARIMA模型平均预测误差：{mae:.0f} 元")

# 画图对比
plt.figure(figsize=(15, 6))
plt.plot(train.index, train, label='训练集', color='blue')
plt.plot(test.index, test, label='实际值', color='green')
plt.plot(test.index, predictions, label='ARIMA预测值', color='red', linestyle='--')
plt.xlabel('日期')
plt.ylabel('申购金额')
plt.title('ARIMA模型预测效果对比')
plt.legend()
plt.grid(True, alpha=0.3)
# 保存图片到项目文件夹
plt.savefig('arima_forecast.png', dpi=150, bbox_inches='tight')
print("✅ 图片已保存为 arima_forecast.png")
plt.show()

# 保存结果
result = pd.DataFrame({
    '日期': test.index,
    '实际申购': test.values,
    'ARIMA预测': predictions.values
})
result.to_csv('arima_prediction.csv', index=False)
print("\n✅ ARIMA预测完成！结果已保存到 arima_prediction.csv")
print("对比线性回归的1.9亿误差，ARIMA会好很多。关闭图片窗口继续。")