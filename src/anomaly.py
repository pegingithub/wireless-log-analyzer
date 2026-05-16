#异常检测
import pandas as pd
from collections import Counter


def detect_anomalies(df):
    """
    基于规则检测无线网络异常
    """

    df = df.copy()
    anomalies = []#创建空列表，用来保存异常数据

    for index, row in df.iterrows():#一行一行地遍历 DataFrame；index是这一行的索引，row表示当前这一行的数据
        anomaly_types = []#用来保存当前这一行有哪些异常
        problem_categories = []

        if row["rsrp"] < -105:
            anomaly_types.append("弱覆盖")
            problem_categories.append("覆盖问题")

        if row["rsrq"] < -14:
            anomaly_types.append("信号质量差")
            problem_categories.append("信号质量问题")

        if row["sinr"] < 5:
            anomaly_types.append("低SINR/干扰")
            problem_categories.append("干扰问题")

        if row["latency"] > 80:
            anomaly_types.append("高时延")
            problem_categories.append("业务体验问题")

        if row["packet_loss"] > 2:
            anomaly_types.append("高丢包")
            problem_categories.append("业务体验问题")

        if row["dl_throughput"] < 50:
            anomaly_types.append("低吞吐")
            problem_categories.append("业务体验问题")

        if row["status"] == "Disconnected":
            anomaly_types.append("掉线")
            problem_categories.append("稳定性问题")

        if row["event"] == "HandoverFailure":
            anomaly_types.append("切换失败")
            problem_categories.append("切换问题")

        if anomaly_types:#如果anomaly_types这个列表不是空的，就执行下面的代码
            anomalies.append({            #往anomalies列表里添加一条异常记录
                "time": row["time"],
                "ue_id": row["ue_id"],
                "cell_id": row["cell_id"],
                "rsrp": row["rsrp"],
                "rsrq": row["rsrq"],
                "sinr": row["sinr"],
                "dl_throughput": row["dl_throughput"],
                "latency": row["latency"],
                "packet_loss": row["packet_loss"],
                "status": row["status"],
                "event": row["event"],
                "anomaly_type": ",".join(anomaly_types),
                #anomaly_types是一个列表，",".join(anomaly_types)会把这个列表合并成一个字符串，中间用逗号隔开
                "problem_category": ",".join(sorted(set(problem_categories)))
                #set()把列表转换成集合,自动去重,sorted()对去重后的问题类别进行排序
            })

    anomaly_df = pd.DataFrame(anomalies)#把异常列表转换成 pandas DataFrame

    return anomaly_df


def count_anomaly_types(anomaly_df):
    """
    统计不同异常类型数量
    """

    counter = Counter()#Counter是专门用来计数的工具，创建一个空的计数器

    if anomaly_df.empty:#如果异常表是空的，就直接返回空计数器
        return counter

    for item in anomaly_df["anomaly_type"]:#遍历 anomaly_type 列
        types = item.split(",")#把一个字符串按照英文逗号拆开，变成列表
        for t in types:#遍历当前这条异常记录中的每一个异常类型
            counter[t] += 1#当前异常类型出现次数加 1

    return counter #返回的是一个Counter对象


def count_problem_categories(anomaly_df):
    """
    统计不同问题分类数量
    """
    counter = Counter()

    if anomaly_df.empty:
        return counter

    for item in anomaly_df["problem_category"]:
        categories = item.split(",")
        for c in categories:
            counter[c] += 1
    return counter


def calculate_cell_anomaly_counts(anomaly_df):
    """
    按小区统计异常次数
    """
    if anomaly_df.empty:
        return pd.DataFrame(columns=[
            "cell_id",
            "anomaly_count",
            "affected_ue_count",
            "main_problem_categories"
        ])
    cell_stats = anomaly_df.groupby("cell_id").agg(
        anomaly_count=("anomaly_type", "count"),
        affected_ue_count=("ue_id", "nunique"),
        main_problem_categories=("problem_category", lambda x: ",".join(sorted(set(",".join(x).split(",")))))
    ).reset_index()
    cell_stats = cell_stats.sort_values("anomaly_count", ascending=False)
    return cell_stats
def calculate_ue_anomaly_counts(anomaly_df):
    """
    按 UE 统计异常次数
    """
    if anomaly_df.empty:
        return pd.DataFrame(columns=[
            "ue_id",
            "anomaly_count",
            "affected_cell_count",
            "main_problem_categories"
        ])
    ue_stats = anomaly_df.groupby("ue_id").agg(
        anomaly_count=("anomaly_type", "count"),
        affected_cell_count=("cell_id", "nunique"),
        main_problem_categories=("problem_category", lambda x: ",".join(sorted(set(",".join(x).split(",")))))
    ).reset_index()
    ue_stats = ue_stats.sort_values("anomaly_count", ascending=False)
    return ue_stats