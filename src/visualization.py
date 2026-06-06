"""
visualization.py - 电商销售数据可视化模块
"""
import os
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns

matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
matplotlib.rcParams['axes.unicode_minus']  = False

FIG_DIR = os.path.join(os.path.dirname(__file__), '..', 'outputs', 'figures')
os.makedirs(FIG_DIR, exist_ok=True)

PALETTE_BLUE  = '#1a73e8'
PALETTE_GREEN = '#34a853'
PALETTE_RED   = '#ea4335'
PALETTE_YELLOW= '#fbbc04'


def _save(name):
    path = os.path.join(FIG_DIR, f'{name}.png')
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f'[visualization] 已保存: {path}')


def plot_sales_trend(df):
    """月度销售趋势"""
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['ym'] = df['order_date'].dt.strftime('%Y-%m')
    monthly = df.groupby('ym')['sales_amount'].sum().reset_index()
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(monthly['ym'], monthly['sales_amount'],
            marker='o', color=PALETTE_BLUE, linewidth=2)
    ax.set_title('月度销售额趋势', fontsize=14, fontweight='bold')
    ax.set_xlabel('月份')
    ax.set_ylabel('销售额（元）')
    ax.tick_params(axis='x', rotation=45)
    ax.grid(alpha=0.3)
    _save('01_sales_trend')


def plot_category_sales(df):
    """品类销售额占比"""
    cat = df.groupby('category')['sales_amount'].sum().sort_values(ascending=True)
    fig, axes = plt.subplots(1, 2, figsize=(13, 6))
    axes[0].barh(cat.index, cat.values, color=PALETTE_BLUE, alpha=0.8)
    axes[0].set_title('各品类销售额', fontsize=13, fontweight='bold')
    axes[0].set_xlabel('销售额（元）')

    axes[1].pie(cat.values, labels=cat.index, autopct='%1.1f%%',
                 colors=plt.cm.Set3(range(len(cat))))
    axes[1].set_title('品类销售额占比', fontsize=13, fontweight='bold')
    _save('02_category_sales')


def plot_region_sales(df):
    """地区销售额对比"""
    reg = df.groupby('region')['sales_amount'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(reg.index, reg.values,
                  color=[PALETTE_BLUE, PALETTE_GREEN, PALETTE_YELLOW, PALETTE_RED,
                          '#795548', '#9c27b0', '#0097a7'][:len(reg)])
    ax.set_title('各地区销售额对比', fontsize=14, fontweight='bold')
    ax.set_ylabel('销售额（元）')
    ax.tick_params(axis='x', rotation=30)
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + h*0.01,
                f'{h/1e6:.1f}M', ha='center', fontsize=9)
    _save('03_region_sales')


def plot_profit_analysis(df):
    """利润分析：品类利润率 + 折扣影响"""
    df['profit_rate'] = df['profit'] / df['sales_amount']
    cat_profit = df.groupby('category')['profit_rate'].mean().sort_values(ascending=False)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].bar(cat_profit.index, cat_profit.values, color=PALETTE_GREEN, alpha=0.8)
    axes[0].set_title('各品类平均利润率', fontsize=13, fontweight='bold')
    axes[0].set_ylabel('利润率')
    axes[0].tick_params(axis='x', rotation=30)

    # 折扣 vs 利润率
    sample = df.sample(min(5000, len(df)), random_state=42)
    sc = axes[1].scatter(sample['discount_rate'], sample['profit_rate'],
                         alpha=0.3, s=8, color=PALETTE_RED)
    axes[1].set_title('折扣率 vs 利润率', fontsize=13, fontweight='bold')
    axes[1].set_xlabel('折扣率')
    axes[1].set_ylabel('利润率')
    _save('04_profit_analysis')


def plot_customer_segmentation(df):
    """客户消费分层：RFM 简易分析"""
    cust = df.groupby('customer_id').agg(
        total_sales=('sales_amount', 'sum'),
        order_count=('order_id', 'nunique'),
        avg_order=('sales_amount', 'mean'),
    ).reset_index()

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].hist(cust['total_sales'], bins=40, color=PALETTE_BLUE, alpha=0.8, edgecolor='white')
    axes[0].set_title('客户总消费额分布', fontsize=13, fontweight='bold')
    axes[0].set_xlabel('总消费额（元）')
    axes[0].set_ylabel('客户数')

    axes[1].hist(cust['order_count'], bins=30, color=PALETTE_GREEN, alpha=0.8, edgecolor='white')
    axes[1].set_title('客户订单数分布', fontsize=13, fontweight='bold')
    axes[1].set_xlabel('订单数')
    axes[1].set_ylabel('客户数')
    _save('05_customer_segmentation')

    # 返回 Top 10 客户
    top10 = cust.nlargest(10, 'total_sales')[['customer_id', 'total_sales', 'order_count']]
    return top10


def plot_payment_preference(df):
    """支付方式偏好"""
    pay = df.groupby('payment_method')['sales_amount'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = [PALETTE_BLUE, PALETTE_GREEN, PALETTE_YELLOW, PALETTE_RED]
    bars = ax.bar(pay.index, pay.values, color=colors[:len(pay)], alpha=0.85)
    ax.set_title('各支付方式销售额', fontsize=14, fontweight='bold')
    ax.set_ylabel('销售额（元）')
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + h*0.01,
                f'{h/1e6:.1f}M', ha='center', fontsize=10, fontweight='bold')
    _save('06_payment_preference')


def plot_return_analysis(df):
    """退货分析"""
    ret = df[df['is_returned'] == 1]
    if len(ret) == 0:
        print('[visualization] 无退货数据，跳过退货分析图')
        return
    cat_ret = ret.groupby('category')['order_id'].count().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(cat_ret.index, cat_ret.values, color=PALETTE_RED, alpha=0.7)
    ax.set_title('各品类退货订单数', fontsize=14, fontweight='bold')
    ax.set_ylabel('退货订单数')
    ax.tick_params(axis='x', rotation=30)
    _save('07_return_analysis')
