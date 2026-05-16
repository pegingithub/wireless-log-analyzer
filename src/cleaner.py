#清洗数据
import pandas as pd


def clean_log_data(df):
    """
    清洗无线网络日志数据
    """

    # 复制一份，避免修改原始数据
    df = df.copy()

    # 统一时间格式
    df["time"] = pd.to_datetime(df["time"], errors="coerce")
    #把time这一列转换成真正的时间格式，pd.to_datetime()把字符串转换成时间类型，如果遇到无法转换的内容，不报错，而是转换成空值 NaT

    # 数值字段转换
    numeric_columns = [            #定义一个列表
        "rsrp",
        "rsrq",
        "sinr",
        "dl_throughput",
        "ul_throughput",
        "latency",
        "packet_loss"
    ]

    for col in numeric_columns:         #依次取出 numeric_columns 里的每一个列名给col
        df[col] = pd.to_numeric(df[col], errors="coerce")
        #把数据转换成数字，防止某些数据被读为字符串；如果遇到不能转换成数字的内容，就变成空值NaN

    # 删除关键字段为空的数据
    df = df.dropna(subset=["time", "ue_id", "cell_id", "rsrp", "sinr"])
    #删除某些关键列为空的行，dropna()是pandas用来删除缺失值的函数，只检查subset这些列，如果这些列里有空值，就删除这一整行

    # 填充事件和状态字段
    df["status"] = df["status"].fillna("Unknown")#如果status列有空值，就填成Unknown；fillna()是pandas用来填充空值的方法
    df["event"] = df["event"].fillna("None")

    # 按时间排序
    df = df.sort_values("time")#根据time这一列的值进行排序,默认是升序

    return df
