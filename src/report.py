#生成报告
import os
import tabulate

def generate_markdown_report(
        metrics,
        quality_ratios,
        cell_metrics,
        ue_metrics,
        anomaly_df,
        cell_anomaly_stats,
        ue_anomaly_stats,
        problem_category_counter,
        chart_paths,
        output_path="reports/report.md"
):
    """
    生成 Markdown 格式测试分析报告
    """

    os.makedirs(os.path.dirname(output_path), exist_ok=True)#确保报告所在文件夹存在，如果不存在就创建


    #with open(...) as f:写完之后，Python 会自动关闭文件
    with open(output_path, "w", encoding="utf-8") as f:#以写入模式打开 reports/report.md 文件，并使用 UTF-8 编码
        f.write("# 无线网络测试日志分析报告\n\n")## 标题表示一级标题

        f.write("## 1. 测试概况\n\n")### 标题表示二级标题
        f.write(f"- 日志总记录数：{metrics['total_records']}\n")
        f.write(f"- UE 数量：{metrics['ue_count']}\n")
        f.write(f"- 小区数量：{metrics['cell_count']}\n\n")

        f.write("## 2. 核心指标统计\n\n")
        f.write(f"- 平均 RSRP：{metrics['avg_rsrp']} dBm\n")
        f.write(f"- 最小 RSRP：{metrics['min_rsrp']} dBm\n")
        f.write(f"- 最大 RSRP：{metrics['max_rsrp']} dBm\n")
        f.write(f"- 平均 RSRQ：{metrics['avg_rsrq']} dB\n")
        f.write(f"- 平均 SINR：{metrics['avg_sinr']} dB\n")
        f.write(f"- 平均下行吞吐率：{metrics['avg_dl_throughput']} Mbps\n")
        f.write(f"- 平均上行吞吐率：{metrics['avg_ul_throughput']} Mbps\n")
        f.write(f"- 平均时延：{metrics['avg_latency']} ms\n")
        f.write(f"- 平均丢包率：{metrics['avg_packet_loss']} %\n\n")

        f.write("## 3. 异常比例统计\n\n")
        f.write(f"- 弱覆盖比例：{quality_ratios['weak_coverage_ratio']} %\n")
        f.write(f"- 信号质量差比例：{quality_ratios['poor_rsrq_ratio']} %\n")
        f.write(f"- 低 SINR 比例：{quality_ratios['low_sinr_ratio']} %\n")
        f.write(f"- 高时延比例：{quality_ratios['high_latency_ratio']} %\n")
        f.write(f"- 高丢包比例：{quality_ratios['high_packet_loss_ratio']} %\n")
        f.write(f"- 低吞吐比例：{quality_ratios['low_throughput_ratio']} %\n")
        f.write(f"- 掉线比例：{quality_ratios['disconnect_ratio']} %\n")
        f.write(f"- 切换失败比例：{quality_ratios['handover_failure_ratio']} %\n\n")

        f.write("## 4. 稳定性事件统计\n\n")
        f.write(f"- 切换次数：{metrics['handover_count']}\n")
        f.write(f"- 切换失败次数：{metrics['handover_failure_count']}\n")
        f.write(f"- 切换成功率：{metrics['handover_success_rate']} %\n")
        f.write(f"- 掉线次数：{metrics['disconnect_count']}\n")
        f.write(f"- 重连次数：{metrics['reconnect_count']}\n\n")

        f.write("## 5. 问题分类统计\n\n")
        if problem_category_counter:
            for category, count in problem_category_counter.items():
                f.write(f"- {category}：{count} 次\n")
            f.write("\n")
        else:
            f.write("未检测到明显问题分类。\n\n")

        f.write("## 6. 按小区统计\n\n")
        f.write(cell_metrics.to_markdown())#把 cell_metrics 这张 DataFrame 表格转换成 Markdown 表格，并写入报告
        f.write("\n\n")

        f.write("## 7. 按终端统计\n\n")
        f.write(ue_metrics.to_markdown())
        f.write("\n\n")

        f.write("## 8. 按小区统计异常次数\n\n")
        if not cell_anomaly_stats.empty:
            f.write(cell_anomaly_stats.to_markdown(index=False))
            f.write("\n\n")
        else:
            f.write("未检测到小区异常。\n\n")

        f.write("## 9. 按 UE 统计异常次数\n\n")
        if not ue_anomaly_stats.empty:
            f.write(ue_anomaly_stats.to_markdown(index=False))
            f.write("\n\n")
        else:
            f.write("未检测到 UE 异常。\n\n")

        f.write("## 10. 异常事件汇总\n\n")
        f.write(f"- 异常记录数：{len(anomaly_df)}\n\n")#len(anomaly_df) 表示异常表有多少行

        if not anomaly_df.empty:#如果异常表不是空的，就执行下面代码
            f.write(anomaly_df.head(20).to_markdown(index=False))#把异常表的前 20 行写入报告，不写入 DataFrame 的行索引
            f.write("\n\n")
        else:
            f.write("未检测到明显异常。\n\n")

        f.write("## 11. 图表展示\n\n")
        for path in chart_paths:#遍历图表路径列表
            if path:
                f.write(f"![{path}]({path})\n\n")#插入图片，![图片说明](图片路径)

        f.write("## 12. 问题分析与优化建议\n\n")
        suggestion_count = 0
        if metrics["avg_rsrp"] < -100 or quality_ratios["weak_coverage_ratio"] > 10:
            f.write("- 当前存在一定弱覆盖问题，建议检查覆盖较差小区的天线方向角、下倾角和站点覆盖范围。\n")
            suggestion_count += 1
        if metrics["avg_sinr"] < 10 or quality_ratios["low_sinr_ratio"] > 10:
            f.write("- 当前存在 SINR 偏低情况，可能与同频干扰、邻区干扰或弱覆盖有关，建议结合小区维度进一步定位。\n")
            suggestion_count += 1
        if metrics["avg_latency"] > 60 or quality_ratios["high_latency_ratio"] > 10:
            f.write("- 当前存在高时延问题，可能影响游戏、视频通话等实时业务体验，建议检查传输链路和网络负载情况。\n")
            suggestion_count += 1
        if metrics["avg_packet_loss"] > 1 or quality_ratios["high_packet_loss_ratio"] > 10:
            f.write("- 当前丢包情况偏高，可能存在链路不稳定或网络拥塞问题，建议重点关注高丢包小区和时间段。\n")
            suggestion_count += 1
        if quality_ratios["low_throughput_ratio"] > 10:
            f.write("- 当前低吞吐比例较高，可能与覆盖不足、SINR 较低、网络负载过高或调度资源不足有关。\n")
            suggestion_count += 1
        if metrics["handover_failure_count"] > 0:
            f.write("- 测试过程中存在切换失败事件，建议检查邻区关系、切换门限和切换参数配置。\n")
            suggestion_count += 1
        if suggestion_count == 0:
            f.write("- 当前整体网络质量较稳定，暂未发现明显严重问题。\n")

    print(f"报告已生成：{output_path}")
