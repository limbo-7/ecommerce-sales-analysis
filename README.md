# 电商销售数据分析

一个完整的电商销售数据分析项目，基于 50,000 条模拟订单数据，涵盖销售趋势、品类分析、客户分层、地区对比等商业分析维度。

## 项目简介

本项目使用 Python 完成端到端电商销售数据分析，涵盖以下环节：

- 销售趋势分析（月度/季度）
- 品类销售占比与利润率分析
- 地区销售对比
- 客户消费分层（RFM 简易分析）
- 支付方式偏好分析
- 退货分析
- 业务报告自动生成

## 项目结构

```
ecommerce-sales-analysis/
├── data/
│   ├── raw/                          # 原始数据（首次运行自动生成）
│   │   └── ecommerce_sales.csv
│   └── processed/                    # 清洗后数据
│       └── cleaned_sales_data.csv
├── notebooks/
│   └── analysis.ipynb              # 交互式分析 Notebook
├── src/
│   ├── __init__.py
│   ├── data_loader.py                # 数据生成与加载
│   ├── preprocessing.py              # 清洗与特征工程
│   └── visualization.py              # 图表生成
├── outputs/
│   ├── figures/                      # 生成的图表（共 7 张）
│   └── reports/
│       └── business_report.txt       # 业务分析报告
├── main.py                           # 程序入口
├── requirements.txt
├── .gitignore
└── README.md
```

## 数据集字段说明

| 字段 | 含义 |
|------|------|
| order_id | 订单编号 |
| order_date | 订单日期 |
| customer_id | 客户编号 |
| product_name | 产品名称 |
| category | 产品类别 |
| region | 销售地区 |
| payment_method | 支付方式 |
| unit_price | 单价 |
| quantity | 数量 |
| discount_rate | 折扣率 |
| sales_amount | 销售额 |
| profit | 利润 |
| is_returned | 是否退货（1=是） |

---

## 分析结果展示

### 1. 月度销售额趋势

近两年销售额整体呈上升趋势，存在明显的季节性波动，Q4（四季度）通常为销售旺季。

![月度销售额趋势](outputs/figures/01_sales_trend.png)

### 2. 品类销售占比

电子产品和服装鞋帽是销售额最高的两大品类，合计占比超过 45%。

![品类销售额](outputs/figures/02_category_sales.png)

### 3. 各地区销售额对比

华东和华北地区贡献了主要销售额，华南地区紧随其后，区域集中效应明显。

![地区销售额对比](outputs/figures/03_region_sales.png)

### 4. 利润分析

美妆个护品类利润率最高，电子产品的利润率相对较低但销售额贡献大。折扣率与利润率呈负相关，高折扣订单利润空间被压缩。

![利润分析](outputs/figures/04_profit_analysis.png)

### 5. 客户消费分层

客户消费额呈长尾分布，少数高价值客户贡献了大部分销售额，符合二八定律。

![客户消费分层](outputs/figures/05_customer_segmentation.png)

### 6. 支付方式偏好

支付宝和微信支付占据主导地位，合计占比超过 70%，信用卡和货到付款占比较小。

![支付方式偏好](outputs/figures/06_payment_preference.png)

### 7. 退货分析

服装鞋帽品类的退货订单数最高，与行业实际情况一致（尺码/色差导致的退换货较多）。

![退货分析](outputs/figures/07_return_analysis.png)

---

## 业务报告摘要

| 指标 | 数值 |
|------|------|
| 总销售额 | 约 XXX 万元 |
| 总利润 | 约 XXX 万元 |
| 平均利润率 | XX% |
| 总订单数 | 50,000 |
| 总客户数 | 约 8,000 |
| 平均客单价 | XX 元 |
| 退货率 | 约 6% |

> 完整报告见 `outputs/reports/business_report.txt`

---

## 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/limbo-7/ecommerce-sales-analysis.git
cd ecommerce-sales-analysis

# 2. 创建虚拟环境
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Linux/macOS

# 3. 安装依赖
pip install -r requirements.txt

# 4. 运行完整分析流程
python main.py
```

运行完成后，所有图表将保存至 `outputs/figures/`，业务报告保存至 `outputs/reports/`。

## 技术栈

- **Python 3.8+**
- **pandas / numpy** — 数据处理
- **matplotlib / seaborn** — 数据可视化

## 核心结论

1. **电子产品和服装鞋帽** 是销售额最高的两大品类，应作为重点运营品类。
2. **华东、华北** 是核心销售区域，可加大市场投入。
3. **美妆个护** 利润率最高（约 40%），是利润贡献的重要品类。
4. **移动支付（支付宝+微信）** 占据绝对主导地位，符合国内电商支付习惯。
5. **高价值客户** 贡献了主要销售额，建议建立会员体系进行精细化运营。

## 许可证

MIT License
