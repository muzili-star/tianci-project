# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# 读取数据
df = pd.read_csv('daily_stats.csv')
df['report_date'] = pd.to_datetime(df['report_date'])

print(f"总数据天数：{len(df)}天")
print(f"数据范围：{df['report_date'].min()} 到 {df['report_date'].max()}")

# 用前80%的数据训练，后20%的数据测试（模拟预测）
split_idx = int(len(df) * 0.8)
train = df.iloc[:split_idx].copy()
test = df.iloc[split_idx:].copy()

print(f"训练集：{len(train)}天，测试集：{len(test)}天")

# 简单的特征：用“第几天”作为输入
train['day_index'] = range(len(train))
test['day_index'] = range(len(train), len(train) + len(test))

# 训练模型（预测申购金额）
model = LinearRegression()
model.fit(train[['day_index']], train['total_purchase_amt'])

# 预测
test['predicted'] = model.predict(test[['day_index']])

# 计算误差
mae = mean_absolute_error(test['total_purchase_amt'], test['predicted'])
print(f"\n平均预测误差：{mae:.0f} 元")

# 显示预测结果对比
print("\n日期 | 实际申购 | 预测申购")
for i, row in test.iterrows():
    print(f"{row['report_date'].strftime('%Y-%m-%d')} | {row['total_purchase_amt']:.0f} | {row['predicted']:.0f}")

# 保存结果
test[['report_date', 'total_purchase_amt', 'predicted']].to_csv('prediction_result.csv', index=False)
print("\n✅ 预测完成！结果已保存到 prediction_result.csv")