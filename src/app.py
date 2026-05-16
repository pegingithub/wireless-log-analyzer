#Streamlit 网页界面
import os
import sys

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 解决在 src 目录下运行时导入模块的问题
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


from src.cleaner import clean_log_data
from src.metrics import (
    calculate_basic_metrics,
    calculate_cell_metrics,
    calculate_ue_metrics,
    calculate_quality_ratios
)
from src.anomaly import (
    detect_anomalies,
    count_anomaly_types,
    count_problem_categories,
    calculate_cell_anomaly_counts,
    calculate_ue_anomaly_counts
)


def set_chinese_font():
    """
    设置中文字体，避免中文乱码
    """
    plt.rcParams["font.sans-serif"] = ["SimHei"]
    plt.rcParams["axes.unicode_minus"] = False


def plot_line_chart(df, x_col, y_col, title, ylabel):
    """
    在 Streamlit 中绘制折线图
    """
    set_chinese_font()

    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(df[x_col], df[y_col], linewidth=1)
    ax.set_title(title)
    ax.set_xlabel("时间")
    ax.set_ylabel(ylabel)
    plt.xticks(rotation=30)
    plt.tight_layout()

    return fig


def plot_bar_from_counter(counter, title):
    """
    根据 Counter 绘制柱状图
    """
    set_chinese_font()

    if not counter:
        return None

    df_count = pd.DataFrame({
        "name": list(counter.keys()),
        "count": list(counter.values())
    })

    fig, ax = plt.subplots(figsize=(10, 4))
    sns.barplot(data=df_count, x="name", y="count", ax=ax)
    ax.set_title(title)
    ax.set_xlabel("")
    ax.set_ylabel("数量")
    plt.xticks(rotation=30)
    plt.tight_layout()

    return fig


st.set_page_config(
    page_title="无线网络测试日志分析系统",
    layout="wide"
)

st.title("无线网络测试日志分析与性能可视化系统")

st.markdown("""
本系统用于分析 4G/5G 无线网络测试日志，支持对 RSRP、RSRQ、SINR、吞吐率、时延、丢包率、切换事件等指标进行统计、异常检测和可视化展示。
""")

uploaded_file = st.file_uploader("请上传 CSV 格式测试日志", type=["csv"])

if uploaded_file is not None:
    raw_df = pd.read_csv(uploaded_file)
    clean_df = clean_log_data(raw_df)

    st.success("日志上传并清洗完成！")

    # 侧边栏筛选
    st.sidebar.header("筛选条件")

    ue_options = ["全部"] + sorted(clean_df["ue_id"].unique().tolist())
    cell_options = ["全部"] + sorted(clean_df["cell_id"].unique().tolist())

    selected_ue = st.sidebar.selectbox("选择 UE", ue_options)
    selected_cell = st.sidebar.selectbox("选择小区", cell_options)

    filtered_df = clean_df.copy()

    if selected_ue != "全部":
        filtered_df = filtered_df[filtered_df["ue_id"] == selected_ue]

    if selected_cell != "全部":
        filtered_df = filtered_df[filtered_df["cell_id"] == selected_cell]

    st.sidebar.write(f"筛选后记录数：{len(filtered_df)}")

    if filtered_df.empty:
        st.warning("当前筛选条件下没有数据，请重新选择。")
        st.stop()

    # 数据预览
    st.subheader("1. 数据预览")

    tab1, tab2 = st.tabs(["原始数据", "清洗后数据"])

    with tab1:
        st.dataframe(raw_df.head(50), use_container_width=True)

    with tab2:
        st.dataframe(filtered_df.head(50), use_container_width=True)

    # 指标计算
    basic_metrics = calculate_basic_metrics(filtered_df)
    quality_ratios = calculate_quality_ratios(filtered_df)
    cell_metrics = calculate_cell_metrics(filtered_df)
    ue_metrics = calculate_ue_metrics(filtered_df)

    anomaly_df = detect_anomalies(filtered_df)
    anomaly_counter = count_anomaly_types(anomaly_df)
    problem_category_counter = count_problem_categories(anomaly_df)
    cell_anomaly_stats = calculate_cell_anomaly_counts(anomaly_df)
    ue_anomaly_stats = calculate_ue_anomaly_counts(anomaly_df)

    # 核心指标卡片
    st.subheader("2. 核心性能指标")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("平均 RSRP", f"{basic_metrics['avg_rsrp']} dBm")
    col2.metric("平均 SINR", f"{basic_metrics['avg_sinr']} dB")
    col3.metric("平均下行吞吐率", f"{basic_metrics['avg_dl_throughput']} Mbps")
    col4.metric("平均时延", f"{basic_metrics['avg_latency']} ms")

    col5, col6, col7, col8 = st.columns(4)

    col5.metric("平均丢包率", f"{basic_metrics['avg_packet_loss']} %")
    col6.metric("掉线次数", basic_metrics["disconnect_count"])
    col7.metric("切换失败次数", basic_metrics["handover_failure_count"])
    col8.metric("切换成功率", f"{basic_metrics['handover_success_rate']} %")

    # 异常比例
    st.subheader("3. 异常比例统计")

    ratio_col1, ratio_col2, ratio_col3, ratio_col4 = st.columns(4)

    ratio_col1.metric("弱覆盖比例", f"{quality_ratios['weak_coverage_ratio']} %")
    ratio_col2.metric("低 SINR 比例", f"{quality_ratios['low_sinr_ratio']} %")
    ratio_col3.metric("高时延比例", f"{quality_ratios['high_latency_ratio']} %")
    ratio_col4.metric("高丢包比例", f"{quality_ratios['high_packet_loss_ratio']} %")

    ratio_col5, ratio_col6, ratio_col7, ratio_col8 = st.columns(4)

    ratio_col5.metric("低吞吐比例", f"{quality_ratios['low_throughput_ratio']} %")
    ratio_col6.metric("信号质量差比例", f"{quality_ratios['poor_rsrq_ratio']} %")
    ratio_col7.metric("掉线比例", f"{quality_ratios['disconnect_ratio']} %")
    ratio_col8.metric("切换失败比例", f"{quality_ratios['handover_failure_ratio']} %")

    # 图表分析
    st.subheader("4. 趋势图分析")

    chart_tab1, chart_tab2, chart_tab3, chart_tab4 = st.tabs([
        "RSRP 趋势",
        "SINR 趋势",
        "下行吞吐率趋势",
        "时延趋势"
    ])

    with chart_tab1:
        fig = plot_line_chart(filtered_df, "time", "rsrp", "RSRP 随时间变化", "RSRP dBm")
        st.pyplot(fig)

    with chart_tab2:
        fig = plot_line_chart(filtered_df, "time", "sinr", "SINR 随时间变化", "SINR dB")
        st.pyplot(fig)

    with chart_tab3:
        fig = plot_line_chart(filtered_df, "time", "dl_throughput", "下行吞吐率随时间变化", "Mbps")
        st.pyplot(fig)

    with chart_tab4:
        fig = plot_line_chart(filtered_df, "time", "latency", "时延随时间变化", "ms")
        st.pyplot(fig)

    # 异常统计图
    st.subheader("5. 异常分布统计")

    col_a, col_b = st.columns(2)

    with col_a:
        fig = plot_bar_from_counter(anomaly_counter, "异常类型数量统计")
        if fig:
            st.pyplot(fig)
        else:
            st.info("未检测到异常类型。")

    with col_b:
        fig = plot_bar_from_counter(problem_category_counter, "问题分类数量统计")
        if fig:
            st.pyplot(fig)
        else:
            st.info("未检测到问题分类。")

    # 多维统计表
    st.subheader("6. 多维度统计分析")

    stat_tab1, stat_tab2, stat_tab3, stat_tab4 = st.tabs([
        "按小区性能统计",
        "按 UE 性能统计",
        "按小区异常统计",
        "按 UE 异常统计"
    ])

    with stat_tab1:
        st.dataframe(cell_metrics, use_container_width=True)

    with stat_tab2:
        st.dataframe(ue_metrics, use_container_width=True)

    with stat_tab3:
        st.dataframe(cell_anomaly_stats, use_container_width=True)

    with stat_tab4:
        st.dataframe(ue_anomaly_stats, use_container_width=True)

    # 异常明细
    st.subheader("7. 异常事件明细")

    st.write(f"异常记录数：{len(anomaly_df)}")

    if not anomaly_df.empty:
        st.dataframe(anomaly_df, use_container_width=True)

        anomaly_csv = anomaly_df.to_csv(index=False, encoding="utf-8-sig")
        st.download_button(
            label="下载异常明细 CSV",
            data=anomaly_csv,
            file_name="anomaly_log.csv",
            mime="text/csv"
        )
    else:
        st.success("当前筛选条件下未检测到明显异常。")

else:
    st.info("请先上传 CSV 测试日志文件。")
