"""
main.py - 电商销售数据分析主程序
运行: python main.py
"""
import sys, os, warnings
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
warnings.filterwarnings('ignore')

import pandas as pd
from data_loader import load_raw_data
from preprocessing import preprocess
from visualization import (
    plot_sales_trend, plot_category_sales, plot_region_sales,
    plot_profit_analysis, plot_customer_segmentation,
    plot_payment_preference, plot_return_analysis,
)

REPORT_DIR = os.path.join(os.path.dirname(__file__), 'outputs', 'reports')
os.makedirs(REPORT_DIR, exist_ok=True)


def save_business_report(df, top10):
    path = os.path.join(REPORT_DIR, 'business_report.txt')
    total_sales  = df['sales_amount'].sum()
    total_profit  = df['profit'].sum()
    total_orders  = df['order_id'].nunique()
    total_customers = df['customer_id'].nunique()
    avg_order_val = df.groupby('order_id')['sales_amount'].sum().mean()
    return_rate   = df['is_returned'].mean()

    with open(path, 'w', encoding='utf-8') as f:
        f.write('=' * 50 + '\n')
        f.write('  电商销售数据分析 - 业务报告\n')
        f.write('=' * 50 + '\n\n')
        f.write(f'总销售额:     {total_sales/1e6:.2f} 万元\n')
        f.write(f'总利润:       {total_profit/1e6:.2f} 万元\n')
        f.write(f'平均利润率:   {total_profit/total_sales*100:.1f}%\n')
        f.write(f'总订单数:     {total_orders}\n')
        f.write(f'总客户数:     {total_customers}\n')
        f.write(f'客单价:       {avg_order_val:.2f} 元\n')
        f.write(f'退货率:       {return_rate*100:.1f}%\n\n')
        f.write('--- Top 10 客户 ---\n')
        f.write(top10.to_string(index=False))
        f.write('\n')
    print(f'[report] 业务报告已保存: {path}')


def main():
    print('=' * 50)
    print('  电商销售数据分析 - 完整流程')
    print('=' * 50)

    # Step 1: 加载数据
    print('\n[Step 1] 加载数据...')
    df = load_raw_data()

    # Step 2: 预处理
    print('\n[Step 2] 数据清洗与特征工程...')
    df = preprocess(df)

    # Step 3: 可视化分析
    print('\n[Step 3] 生成可视化图表...')
    plot_sales_trend(df)
    plot_category_sales(df)
    plot_region_sales(df)
    plot_profit_analysis(df)
    top10 = plot_customer_segmentation(df)
    plot_payment_preference(df)
    plot_return_analysis(df)

    # Step 4: 保存业务报告
    print('\n[Step 4] 保存业务报告...')
    save_business_report(df, top10)

    print('\n' + '=' * 50)
    print('  分析完成！')
    print('  图表已保存至 outputs/figures/')
    print('  报告已保存至 outputs/reports/')
    print('=' * 50)


if __name__ == '__main__':
    main()
