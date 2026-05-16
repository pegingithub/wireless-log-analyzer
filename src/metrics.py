#统计指标
def calculate_basic_metrics(df):
    """
    计算整体网络性能指标
    """

    metrics = {          #创建一个字典
        "total_records": len(df),#统计日志总条数，len(df)表示DataFrame的行数
        "ue_count": df["ue_id"].nunique(),#统计UE数量，df["ue_id"]表示取出ue_id这一列，nunique()表示统计不同值的数量
        "cell_count": df["cell_id"].nunique(),#统计小区数量

        "avg_rsrp": round(df["rsrp"].mean(), 2),#平均 RSRP，取出RSRP这一列，df["rsrp"].mean()计算平均值，保留2位小数
        #平均RSRP反映整体覆盖强度。一般来说：-80dBm左右：覆盖较好；-90dBm左右：正常；-100dBm以下：偏弱；-105dBm以下：弱覆盖
        "min_rsrp": round(df["rsrp"].min(), 2),#最小RSRP，min()表示取最小值，最小RSRP可以帮助定位覆盖最差的位置或时间点
        "max_rsrp": round(df["rsrp"].max(), 2),#最大RSRP表示测试中信号最好的采样点

        "avg_rsrq": round(df["rsrq"].mean(), 2),#平均 RSRQ
        #RSRQ反映信号质量、干扰、负载等综合情况。一般来说：-8dB左右：较好；-10dB左右：正常；-14dB以下：较差
        "avg_sinr": round(df["sinr"].mean(), 2),#平均 SINR
        #信号与干扰噪声比，通常越大越好。一般：>20dB：很好；10~20dB：正常；5~10dB：偏差；<5dB：较差，可能存在干扰或弱覆盖

        "avg_dl_throughput": round(df["dl_throughput"].mean(), 2),#平均下行吞吐率，Mbps
        "avg_ul_throughput": round(df["ul_throughput"].mean(), 2),#平均上行吞吐率，Mbps

        "avg_latency": round(df["latency"].mean(), 2),#平均时延，ms
        "avg_packet_loss": round(df["packet_loss"].mean(), 2),#平均丢包率,%

        "handover_count": int((df["event"] == "Handover").sum()),#切换成功次数
        #df["event"] == "Handover",得到布尔序列，然后求和，即event=Handover的次数
        "handover_failure_count": int((df["event"] == "HandoverFailure").sum()),# 切换失败次数
        "disconnect_count": int((df["status"] == "Disconnected").sum()),#掉线次数
        "reconnect_count": int((df["event"] == "Reconnect").sum()),#重连次数
    }

    total_handover = metrics["handover_count"] + metrics["handover_failure_count"]
    #总切换尝试次数 = 切换成功次数 + 切换失败次数
    if total_handover > 0:
        metrics["handover_success_rate"] = round(
            metrics["handover_count"] / total_handover * 100, 2
        )#切换成功率 = 成功切换次数 / 总切换尝试次数 × 100%
    else:
        metrics["handover_success_rate"] = 0

    return metrics


def calculate_cell_metrics(df):
    """
    按小区统计指标
    """
    cell_metrics = df.groupby("cell_id").agg({  #df.groupby("cell_id")表示按照cell_id分组；agg聚合统计下面参数的平均值
        "rsrp": "mean",
        "rsrq": "mean",
        "sinr": "mean",
        "dl_throughput": "mean",
        "ul_throughput": "mean",
        "latency": "mean",
        "packet_loss": "mean"
    }).round(2)#保留2位小数

    return cell_metrics


def calculate_ue_metrics(df):
    """
    按终端 UE 统计指标
    """
    ue_metrics = df.groupby("ue_id").agg({
        "rsrp": "mean",
        "rsrq": "mean",
        "sinr": "mean",
        "dl_throughput": "mean",
        "ul_throughput": "mean",
        "latency": "mean",
        "packet_loss": "mean"
    }).round(2)

    return ue_metrics


def calculate_quality_ratios(df):
    """
    计算网络质量异常比例
    """

    total = len(df)

    if total == 0:
        return {
            "weak_coverage_ratio": 0,
            "poor_rsrq_ratio": 0,
            "low_sinr_ratio": 0,
            "high_latency_ratio": 0,
            "high_packet_loss_ratio": 0,
            "low_throughput_ratio": 0,
            "disconnect_ratio": 0,
            "handover_failure_ratio": 0
        }

    ratios = {
        # 覆盖类
        "weak_coverage_ratio": round((df["rsrp"] < -105).sum() / total * 100, 2),

        # 信号质量类
        "poor_rsrq_ratio": round((df["rsrq"] < -14).sum() / total * 100, 2),
        "low_sinr_ratio": round((df["sinr"] < 5).sum() / total * 100, 2),

        # 业务体验类
        "high_latency_ratio": round((df["latency"] > 80).sum() / total * 100, 2),
        "high_packet_loss_ratio": round((df["packet_loss"] > 2).sum() / total * 100, 2),
        "low_throughput_ratio": round((df["dl_throughput"] < 50).sum() / total * 100, 2),

        # 稳定性类
        "disconnect_ratio": round((df["status"] == "Disconnected").sum() / total * 100, 2),

        # 切换类
        "handover_failure_ratio": round((df["event"] == "HandoverFailure").sum() / total * 100, 2),
    }

    return ratios

