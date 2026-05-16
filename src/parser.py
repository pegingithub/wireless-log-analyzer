import pandas as pd
#读取原始日志
#目前只做 CSV 读取，后面可以扩展 TXT 和 Excel

def read_csv_log(file_path):
    """
    读取 CSV 格式的无线网络测试日志
    """
    df = pd.read_csv(file_path)#从指定路径读取 CSV 文件，并转换成 DataFrame
    return df
