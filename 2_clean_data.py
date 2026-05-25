# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd

# 1. 读取数据
df_balance = pd.read_csv('user_balance_table.csv')
df_user = pd.read_csv('user_profile_table.csv')

# 2. 看一下数据有没有缺失值
print("=== 缺失值统计 ===")
print(df_balance.isnull().sum())
print("\n")
print(df_user.isnull().sum())

# 3. 把日期（report_date）从数字变成真正的日期格式，方便后续按天分析
df_balance['report_date'] = pd.to_datetime(df_balance['report_date'], format='%Y%m%d')
print("\n=== 转换后的日期 ===")
print(df_balance[['user_id', 'report_date']].head())

# 4. 按天汇总：计算每一天所有用户的总申购和总赎回
daily_stats = df_balance.groupby('report_date').agg({
    'total_purchase_amt': 'sum',   # 申购总额
    'total_redeem_amt': 'sum'      # 赎回总额
}).reset_index()

print("\n=== 按天汇总的前几行 ===")
print(daily_stats.head())

# 5. 把结果保存下来，以备后用
daily_stats.to_csv('daily_stats.csv', index=False)
print("\n✅ 清洗完成！ daily_stats.csv 已保存，可以关掉了。")