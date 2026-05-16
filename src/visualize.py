#画图
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os


def set_chinese_font():
    """
    设置中文字体，防止图表中文乱码
    """
    plt.rcParams["font.sans-serif"] = ["SimHei"]#设置 matplotlib 默认字体为黑体
    plt.rcParams["axes.unicode_minus"] = False  #让坐标轴上的负号正常显示


def plot_time_series(df, output_dir="charts"):#保存到项目下的charts文件夹
    """
    绘制关键指标随时间变化折线图
    """
    set_chinese_font()
    os.makedirs(output_dir, exist_ok=True)#如果charts文件夹不存在，就创建它；exist_ok=True如果这个文件夹已经存在，不要报错

    metrics = [       #定义要画的指标列表，里面每一项都是一个元组，每个元组包含 4 个信息
        ("rsrp", "RSRP随时间变化", "RSRP dBm", "rsrp_time.png"),
        #从 df 中取 rsrp 这一列，图表标题是 RSRP随时间变化，y 轴名称是 RSRP dBm，保存文件名是 rsrp_time.png
        ("sinr", "SINR随时间变化", "SINR dB", "sinr_time.png"),
        ("dl_throughput", "下行吞吐率随时间变化", "Mbps", "dl_throughput_time.png"),
        ("latency", "时延随时间变化", "ms", "latency_time.png"),
        ("packet_loss", "丢包率随时间变化", "%", "packet_loss_time.png")
    ]

    chart_paths = []#保存每张图的文件路径

    for col, title, ylabel, filename in metrics:#遍历 metrics 列表，每次从里面取出一个元组，并拆成 4 个变量
        plt.figure(figsize=(12, 5))#创建一个新的图表画布，宽 12、高 5
        plt.plot(df["time"], df[col], linewidth=1)#画折线图，df["time"]为 x 轴，df[col]为 y 轴，线条宽度是 1
        plt.title(title)#设置图表标题
        plt.xlabel("时间")#设置 x 轴名称
        plt.ylabel(ylabel)#设置 y 轴名称
        plt.xticks(rotation=30)#让 x 轴上的时间文字旋转 30 度
        plt.tight_layout()#让 matplotlib 自动调整图表布局，避免标题、坐标轴文字被遮挡或挤出去

        path = os.path.join(output_dir, filename)#把文件夹和文件名拼成完整路径
        plt.savefig(path, dpi=150)#把当前图表保存成图片，分辨率150
        plt.close()#关闭当前图表

        chart_paths.append(path)#把刚刚保存的图片路径加入chart_paths列表

    return chart_paths


def plot_cell_quality(df, output_dir="charts"):#计算每个小区的平均 RSRP，然后画柱状图
    """
    绘制各小区平均RSRP柱状图
    """
    set_chinese_font()
    os.makedirs(output_dir, exist_ok=True)#创建输出文件夹

    cell_rsrp = df.groupby("cell_id")["rsrp"].mean().reset_index()#按小区分组，计算平均 RSRP
    #df.groupby("cell_id")为按照 cell_id 分组；["rsrp"]表示分组后，只关注 rsrp 这一列；
    # .mean()计算每组的平均值；.reset_index()把结果重新变成普通表格

    plt.figure(figsize=(8, 5))#创建一个 8×5 的图表画布
    sns.barplot(data=cell_rsrp, x="cell_id", y="rsrp")#画柱状图
    #使用 cell_rsrp 这张表作为数据源，x 轴是小区 ID，y 轴是平均 RSRP
    plt.title("各小区平均RSRP对比")#设置图表标题
    plt.xlabel("小区")#设置 x 轴名称
    plt.ylabel("平均RSRP dBm")#设置 y 轴名称
    plt.tight_layout()#自动调整布局

    path = os.path.join(output_dir, "cell_avg_rsrp.png")#拼接图片保存路径
    plt.savefig(path, dpi=150)#保存图片，清晰度 150 DPI
    plt.close()

    return path


def plot_anomaly_count(anomaly_counter, output_dir="charts"):#把异常类型统计结果画成柱状图
    """
    绘制异常类型数量统计图
    """
    set_chinese_font()
    os.makedirs(output_dir, exist_ok=True)

    if not anomaly_counter:#如果没有异常，则不画图
        return None

    df_count = pd.DataFrame({     #把异常统计结果转换成表格
        "anomaly_type": list(anomaly_counter.keys()),#anomaly_counter.keys()获取所有异常类型名称，然后转成列表
        "count": list(anomaly_counter.values())#anomaly_counter.values()获取每种异常对应的数量
    })

    plt.figure(figsize=(10, 5))
    sns.barplot(data=df_count, x="anomaly_type", y="count")#用 df_count 这张表作为数据源
    plt.title("异常类型数量统计")
    plt.xlabel("异常类型")
    plt.ylabel("数量")
    plt.xticks(rotation=30)
    plt.tight_layout()

    path = os.path.join(output_dir, "anomaly_count.png")
    plt.savefig(path, dpi=150)
    plt.close()

    return path


def plot_problem_category_count(problem_category_counter, output_dir="charts"):
    """
    绘制问题分类数量统计图
    """
    set_chinese_font()
    os.makedirs(output_dir, exist_ok=True)

    if not problem_category_counter:
        return None

    df_count = pd.DataFrame({
        "problem_category": list(problem_category_counter.keys()),
        "count": list(problem_category_counter.values())
    })

    plt.figure(figsize=(10, 5))
    sns.barplot(data=df_count, x="problem_category", y="count")
    plt.title("问题分类数量统计")
    plt.xlabel("问题分类")
    plt.ylabel("数量")
    plt.xticks(rotation=30)
    plt.tight_layout()

    path = os.path.join(output_dir, "problem_category_count.png")
    plt.savefig(path, dpi=150)
    plt.close()

    return path

