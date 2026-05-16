from src.parser import read_csv_log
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
from src.visualize import (
    plot_time_series,
    plot_cell_quality,
    plot_anomaly_count,
    plot_problem_category_count
)
from src.report import generate_markdown_report
#从 src 文件夹下的不同 Python 文件中导入函数

def main():
    # 1. 读取日志
    file_path = "data/raw_logs/sample_log.csv"
    raw_df = read_csv_log(file_path)

    # 2. 清洗数据
    clean_df = clean_log_data(raw_df)

    # 3. 保存清洗后的数据
    clean_df.to_csv("data/processed/clean_log.csv", index=False, encoding="utf-8-sig")

    # 4. 计算指标
    basic_metrics = calculate_basic_metrics(clean_df)
    cell_metrics = calculate_cell_metrics(clean_df)
    ue_metrics = calculate_ue_metrics(clean_df)
    #计算异常比例
    quality_ratios = calculate_quality_ratios(clean_df)

    # 5. 异常检测
    anomaly_df = detect_anomalies(clean_df)
    anomaly_df.to_csv("data/processed/anomaly_log.csv", index=False, encoding="utf-8-sig")
    #异常类型统计
    anomaly_counter = count_anomaly_types(anomaly_df)
    #问题分类统计
    problem_category_counter = count_problem_categories(anomaly_df)
    #按小区统计异常
    cell_anomaly_stats = calculate_cell_anomaly_counts(anomaly_df)
    cell_anomaly_stats.to_csv("data/processed/cell_anomaly_stats.csv", index=False, encoding="utf-8-sig")
    #按UE统计异常
    ue_anomaly_stats = calculate_ue_anomaly_counts(anomaly_df)
    ue_anomaly_stats.to_csv("data/processed/ue_anomaly_stats.csv", index=False, encoding="utf-8-sig")

    # 6. 画图
    chart_paths = []
    chart_paths.extend(plot_time_series(clean_df))#把另一个列表里的每个元素追加到 chart_paths
    chart_paths.append(plot_cell_quality(clean_df))
    chart_paths.append(plot_anomaly_count(anomaly_counter))
    chart_paths.append(plot_problem_category_count(problem_category_counter))

    # 7. 生成报告
    generate_markdown_report(
        metrics=basic_metrics,
        quality_ratios=quality_ratios,
        cell_metrics=cell_metrics,
        ue_metrics=ue_metrics,
        anomaly_df=anomaly_df,
        cell_anomaly_stats=cell_anomaly_stats,
        ue_anomaly_stats=ue_anomaly_stats,
        problem_category_counter=problem_category_counter,
        chart_paths=chart_paths,
        output_path="reports/report.md"
    )

    print("项目运行完成！")
    print("清洗数据已保存：data/processed/clean_log.csv")
    print("异常数据已保存：data/processed/anomaly_log.csv")
    print("小区异常统计已保存：data/processed/cell_anomaly_stats.csv")
    print("UE异常统计已保存：data/processed/ue_anomaly_stats.csv")
    print("报告已保存：reports/report.md")


if __name__ == "__main__":
    main()
