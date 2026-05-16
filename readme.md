# 基于 Python 的无线网络测试日志分析与性能可视化系统

## 一、项目简介

本项目面向 4G/5G 无线网络测试场景，基于 Python 实现了一个无线网络测试日志自动分析与可视化系统。

在无线网络测试过程中，通常会产生大量测试日志，例如 RSRP、RSRQ、SINR、上下行吞吐率、时延、丢包率、连接状态、切换事件、掉线事件等。如果依靠人工方式查看日志、统计指标、筛选异常、绘制图表和编写测试报告，效率较低且容易遗漏问题。

本项目通过 Python 对无线网络测试日志进行自动读取、清洗、统计、异常检测、可视化展示和报告生成，帮助测试人员快速了解网络质量情况，并定位弱覆盖、低 SINR、高时延、高丢包、低吞吐、掉线、切换失败等网络问题。

---

## 二、项目功能

本项目主要实现以下功能：

- 支持模拟 4G/5G 无线网络测试日志生成
- 支持 CSV 格式测试日志导入
- 支持日志字段清洗、时间格式转换、数值类型转换
- 支持整体网络性能指标统计
- 支持按小区维度统计网络性能
- 支持按 UE 终端维度统计网络性能
- 支持异常比例统计
- 支持弱覆盖、信号质量差、低 SINR、高时延、高丢包、低吞吐、掉线、切换失败等异常检测
- 支持问题分类统计，例如覆盖问题、信号质量问题、干扰问题、业务体验问题、稳定性问题、切换问题
- 支持按小区统计异常次数
- 支持按 UE 统计异常次数
- 支持生成 RSRP、SINR、吞吐率、时延、丢包率趋势图
- 支持生成小区平均信号质量对比图
- 支持生成异常类型统计图
- 支持生成问题分类统计图
- 支持自动生成 Markdown 分析报告
- 支持 Streamlit Web 可视化页面
- 支持日志上传、UE 筛选、小区筛选、异常明细查看和结果下载

---

## 三、技术栈

- Python
- pandas
- numpy
- matplotlib
- seaborn
- Streamlit
- tabulate
- Markdown 报告生成
- 无线网络性能指标分析
- 规则化异常检测

---

## 四、项目结构

```text
wireless-log-analyzer/
├── data/
│   ├── raw_logs/
│   │   └── sample_log.csv
│   └── processed/
│       ├── clean_log.csv
│       ├── anomaly_log.csv
│       ├── cell_anomaly_stats.csv
│       └── ue_anomaly_stats.csv
├── src/
│   ├── data_generator.py
│   ├── parser.py
│   ├── cleaner.py
│   ├── metrics.py
│   ├── anomaly.py
│   ├── visualize.py
│   ├── report.py
│   └── app.py
├── charts/
│   ├── rsrp_time.png
│   ├── sinr_time.png
│   ├── dl_throughput_time.png
│   ├── latency_time.png
│   ├── packet_loss_time.png
│   ├── cell_avg_rsrp.png
│   ├── anomaly_count.png
│   └── problem_category_count.png
├── reports/
│   └── report.md
├── screenshots/
│   ├── streamlit_home.png
│   ├── metrics_cards.png
│   ├── anomaly_chart.png
│   └── report_preview.png
├── requirements.txt
├── README.md
├── .gitignore
└── main.py
```

---

## 五、核心模块说明

| 文件 | 作用 |
|---|---|
| `data_generator.py` | 生成模拟 4G/5G 无线网络测试日志 |
| `parser.py` | 读取 CSV 测试日志 |
| `cleaner.py` | 清洗日志数据，包括时间格式转换、数值字段转换、缺失值处理 |
| `metrics.py` | 统计整体、小区、UE 维度的网络性能指标和异常比例 |
| `anomaly.py` | 基于规则进行异常检测、问题分类、小区/UE 异常统计 |
| `visualize.py` | 生成趋势图、柱状图等可视化图表 |
| `report.py` | 自动生成 Markdown 测试分析报告 |
| `app.py` | Streamlit Web 可视化页面 |
| `main.py` | 串联日志读取、清洗、统计、检测、绘图和报告生成流程 |

---

## 六、数据字段说明

测试日志包含以下字段：

| 字段名 | 含义 | 示例 |
|---|---|---|
| `time` | 时间戳 | `2026-03-01 10:00:01` |
| `ue_id` | 终端编号 | `UE001` |
| `cell_id` | 小区编号 | `Cell_01` |
| `rat` | 网络制式 | `4G` / `5G` |
| `rsrp` | 参考信号接收功率 | `-85` |
| `rsrq` | 参考信号接收质量 | `-9` |
| `sinr` | 信号与干扰噪声比 | `22` |
| `dl_throughput` | 下行吞吐率 | `320` |
| `ul_throughput` | 上行吞吐率 | `85` |
| `latency` | 时延 | `18` |
| `packet_loss` | 丢包率 | `0.1` |
| `status` | 连接状态 | `Connected` |
| `event` | 事件类型 | `Handover` |

---

## 七、异常检测规则

本项目采用规则阈值法进行异常检测。

| 异常类型 | 判定条件 | 问题分类 |
|---|---|---|
| 弱覆盖 | `RSRP < -105 dBm` | 覆盖问题 |
| 信号质量差 | `RSRQ < -14 dB` | 信号质量问题 |
| 低 SINR / 干扰 | `SINR < 5 dB` | 干扰问题 |
| 高时延 | `latency > 80 ms` | 业务体验问题 |
| 高丢包 | `packet_loss > 2%` | 业务体验问题 |
| 低吞吐 | `dl_throughput < 50 Mbps` | 业务体验问题 |
| 掉线 | `status = Disconnected` | 稳定性问题 |
| 切换失败 | `event = HandoverFailure` | 切换问题 |

---

## 八、环境要求

建议使用：

```text
Python 3.8 或以上版本，推荐 Python 3.11
```

本项目主要在 Windows 环境下开发和测试。

---

## 九、安装与运行指南

### 1. 创建虚拟环境

Windows：

```bash
python -m venv wireless-log-env
```

激活虚拟环境：

```bash
wireless-log-env\Scripts\activate
```

---

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

如果安装速度较慢，可以使用国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

---

### 4. 生成模拟日志数据

运行：

```bash
python src/data_generator.py
```

运行后会生成：

```text
data/raw_logs/sample_log.csv
```

该文件是一份模拟 4G/5G 无线网络测试日志，包含正常场景和异常场景。

---

### 5. 运行命令行分析流程

运行：

```bash
python main.py
```

程序会自动完成以下流程：

```text
读取 CSV 日志
清洗数据
统计关键指标
检测异常事件
统计异常比例
按小区统计异常
按 UE 统计异常
生成图表
生成 Markdown 报告
```

运行成功后，会生成以下文件：

```text
data/processed/clean_log.csv
data/processed/anomaly_log.csv
data/processed/cell_anomaly_stats.csv
data/processed/ue_anomaly_stats.csv
charts/
reports/report.md
```

---

### 6. 运行 Streamlit Web 页面

```bash
streamlit run src/app.py
```

如果 `streamlit` 命令不可用，可以使用：

```bash
python -m streamlit run src/app.py
```

运行后浏览器会自动打开：

```text
http://localhost:8501
```

如果没有自动打开，也可以手动访问该地址。

进入页面后，上传：

```text
data/raw_logs/sample_log.csv
```

即可查看分析结果。

---

## 十、输出结果说明

### 1. 清洗后数据

```text
data/processed/clean_log.csv
```

该文件保存清洗后的结构化日志数据。

---

### 2. 异常明细数据

```text
data/processed/anomaly_log.csv
```

该文件保存检测出的异常记录，包括：

- 异常时间
- UE 编号
- 小区编号
- RSRP
- RSRQ
- SINR
- 吞吐率
- 时延
- 丢包率
- 连接状态
- 事件类型
- 异常类型
- 问题分类

---

### 3. 按小区异常统计

```text
data/processed/cell_anomaly_stats.csv
```

用于查看每个小区的异常次数、受影响 UE 数量和主要问题类型。

---

### 4. 按 UE 异常统计

```text
data/processed/ue_anomaly_stats.csv
```

用于查看每个终端的异常次数、涉及小区数量和主要问题类型。

---

### 5. 图表输出

图表保存在：

```text
charts/
```

包括：

- RSRP 随时间变化图
- SINR 随时间变化图
- 下行吞吐率随时间变化图
- 时延随时间变化图
- 丢包率随时间变化图
- 各小区平均 RSRP 对比图
- 异常类型数量统计图
- 问题分类数量统计图

---

### 6. 分析报告

报告保存在：

```text
reports/report.md
```

报告内容包括：

- 测试概况
- 核心指标统计
- 异常比例统计
- 稳定性事件统计
- 问题分类统计
- 按小区统计结果
- 按 UE 统计结果
- 异常事件明细
- 图表展示
- 问题分析与优化建议

---

## 十一、Web 页面功能说明

Streamlit 页面支持：

- 上传 CSV 测试日志
- 查看原始数据和清洗后数据
- 展示核心指标卡片
- 展示异常比例统计
- 展示 RSRP、SINR、吞吐率、时延趋势图
- 展示异常类型和问题分类统计图
- 按小区维度查看网络性能
- 按 UE 维度查看网络性能
- 按小区统计异常次数
- 按 UE 统计异常次数
- 按小区和 UE 进行筛选分析
- 查看异常事件明细
- 下载异常明细 CSV 文件

---

## 十二、项目截图

![Streamlit 首页](screenshots/streamlit_home.png)

![核心指标展示](screenshots/metrics_cards.png)

![异常统计图](screenshots/anomaly_chart.png)

![分析报告预览](screenshots/report_preview.png)

---

## 十三、后续优化方向

后续可以继续扩展以下功能：

- 支持 TXT 非结构化日志解析
- 支持 Excel 日志导入
- 支持多文件批量分析
- 支持按时间窗口统计指标变化
- 支持 HTML / PDF 报告导出
- 支持地图轨迹和弱覆盖点展示
- 引入 Isolation Forest 等机器学习方法进行异常检测
- 增加更细粒度的切换事件分析
- 增加真实测试日志格式适配能力

---

## 十四、作者说明

本项目为无线网络测试日志分析方向的 Python 数据分析项目，适用于通信测试、网络优化、Python 数据分析、测试开发和智能运维相关学习与展示。
