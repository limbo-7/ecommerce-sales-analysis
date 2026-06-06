"""
preprocessing.py - 电商销售数据清洗与特征工程
"""
import pandas as pd
import numpy as np
import os

PROCESSED_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')


def check_data_quality(df) -> dict:
    print('\n=== 数据质量报告 ===')
    print(f'数据集形状: {df.shape}')
    print(f'缺失值:\n{df.isnull().sum()}')
    print(f'重复行数: {df.duplicated().sum()}')
    return {'shape': df.shape, 'missing': df.isnull().sum().to_dict()}


def add_time_features(df) -> pd.DataFrame:
    df = df.copy()
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['year']      = df['order_date'].dt.year
    df['month']     = df['order_date'].dt.month
    df['quarter']   = df['order_date'].dt.quarter
    df['weekday']   = df['order_date'].dt.weekday  # 0=周一
    df['is_weekend'] = (df['weekday'] >= 5).astype(int)
    print('[preprocessing] 时间特征已添加: year, month, quarter, weekday, is_weekend')
    return df


def add_business_features(df) -> pd.DataFrame:
    df = df.copy()
    df['net_profit'] = df['profit'] - df['sales_amount'] * df['discount_rate']
    df['avg_order_value'] = df['sales_amount'] / df['quantity']
    df['is_large_order'] = (df['sales_amount'] > df['sales_amount'].quantile(0.9)).astype(int)
    print('[preprocessing] 业务特征已添加: net_profit, avg_order_value, is_large_order')
    return df


def preprocess(df) -> pd.DataFrame:
    check_data_quality(df)
    df = add_time_features(df)
    df = add_business_features(df)
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    out_path = os.path.join(PROCESSED_DIR, 'cleaned_sales_data.csv')
    df.to_csv(out_path, index=False, encoding='utf-8-sig')
    print(f'[preprocessing] 清洗后数据已保存: {out_path}')
    return df


if __name__ == '__main__':
    from data_loader import load_raw_data
    df = load_raw_data()
    df_clean = preprocess(df)
    print(f'\n处理后字段: {list(df_clean.columns)}')
