# -*- coding: utf-8 -*-
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import pandas as pd

# 读取数据
df_balance = pd.read_csv('user_balance_table.csv')
df_user = pd.read_csv('user_profile_table.csv')
df_interest = pd.read_csv('mfd_day_share_interest.csv')
df_shibor = pd.read_csv('mfd_bank_shibor.csv')

# 查看数据大小
print("用户余额表：", df_balance.shape)
print("用户信息表：", df_user.shape)
print("收益率表：", df_interest.shape)
print("利率表：", df_shibor.shape)

# 查看前几行
print("\n用户余额表前5行：")
print(df_balance.head())

print("\n用户信息表前5行：")
print(df_user.head())