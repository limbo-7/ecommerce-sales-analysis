"""
data_loader.py - 电商销售数据加载模块
离线生成模拟电商销售数据
"""
import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
RAW_DIR = os.path.join(DATA_DIR, 'raw')
RAW_PATH = os.path.join(RAW_DIR, 'ecommerce_sales.csv')


def _generate_synthetic_sales_data(n_orders=50000) -> pd.DataFrame:
    np.random.seed(42)
    os.makedirs(RAW_DIR, exist_ok=True)

    categories = {
        '电子产品':   {'price_mean': 800,  'profit_rate': 0.18},
        '服装鞋帽':   {'price_mean': 200,  'profit_rate': 0.35},
        '家居百货':   {'price_mean': 150,  'profit_rate': 0.28},
        '食品饮料':   {'price_mean': 50,   'profit_rate': 0.22},
        '美妆个护':   {'price_mean': 120,  'profit_rate': 0.40},
        '运动户外':   {'price_mean': 350,  'profit_rate': 0.25},
    }

    regions = ['华北', '华东', '华南', '华中', '西南', '西北', '东北']
    payment_methods = ['支付宝', '微信支付', '信用卡', '货到付款']
    cat_keys = list(categories.keys())
    cat_probs = [0.25, 0.22, 0.18, 0.15, 0.12, 0.08]

    start_date = datetime(2024, 1, 1)
    records = []

    for i in range(n_orders):
        cat = np.random.choice(cat_keys, p=cat_probs)
        info = categories[cat]
        price = max(10, np.random.normal(info['price_mean'], info['price_mean'] * 0.4))
        quantity = int(np.random.choice([1, 2, 3, 4, 5], p=[0.3, 0.3, 0.2, 0.12, 0.08]))
        sales = round(price * quantity, 2)
        profit = round(sales * info['profit_rate'] * np.random.uniform(0.7, 1.3), 2)
        discount = np.random.choice([0, 0.05, 0.10, 0.15, 0.20], p=[0.4, 0.25, 0.18, 0.10, 0.07])
        days_offset = int(np.random.randint(0, 730))
        order_date = (start_date + timedelta(days=days_offset)).strftime('%Y-%m-%d')

        records.append({
            'order_id':      f'ORD{i+1:06d}',
            'order_date':    order_date,
            'customer_id':   f'CUS{np.random.randint(1, 8000):05d}',
            'product_name':  f'{cat}产品{np.random.randint(1, 500):03d}',
            'category':      cat,
            'region':        np.random.choice(regions),
            'payment_method': np.random.choice(payment_methods),
            'unit_price':    round(price, 2),
            'quantity':      quantity,
            'discount_rate': discount,
            'sales_amount':  round(sales * (1 - discount), 2),
            'profit':        round(profit * (1 - discount), 2),
            'is_returned':   int(np.random.rand() < 0.06),
        })

    return pd.DataFrame(records)


def load_raw_data() -> pd.DataFrame:
    os.makedirs(RAW_DIR, exist_ok=True)
    if os.path.exists(RAW_PATH):
        df = pd.read_csv(RAW_PATH)
        print(f'[data_loader] 已加载本地数据: {RAW_PATH}')
    else:
        print('[data_loader] 生成模拟电商销售数据 (50,000 条订单)...')
        df = _generate_synthetic_sales_data()
        df.to_csv(RAW_PATH, index=False, encoding='utf-8-sig')
        print(f'[data_loader] 数据已保存到: {RAW_PATH}')
    print(f'[data_loader] 数据集大小: {df.shape}')
    return df


def get_column_descriptions() -> dict:
    return {
        'order_id':      '订单编号',
        'order_date':    '订单日期',
        'customer_id':   '客户编号',
        'product_name':  '产品名称',
        'category':      '产品类别',
        'region':        '销售地区',
        'payment_method':'支付方式',
        'unit_price':    '单价',
        'quantity':      '数量',
        'discount_rate': '折扣率',
        'sales_amount':  '销售额',
        'profit':        '利润',
        'is_returned':  '是否退货（1=是）',
    }


if __name__ == '__main__':
    df = load_raw_data()
    print(df.head())
    print('\n字段说明:')
    for col, desc in get_column_descriptions().items():
        print(f'  {col:18s}: {desc}')
