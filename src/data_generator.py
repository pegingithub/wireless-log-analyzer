import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from pathlib import Path
#用于生成模拟无线网络日志

def generate_sample_log(output_path=None, rows=1000):#定义函数（输出文件路径，行数）
    if output_path is None:
        project_root = Path(__file__).resolve().parents[1]#找到项目根目录，即src文件夹的上一级文件夹
        output_path = project_root / "data" / "raw_logs" / "sample_log.csv"#拼出完整路径
    start_time = datetime(2026, 3, 1, 10, 0, 0)#创建起始时间2026-03-01 10:00:00

    ue_list = ["UE001", "UE002", "UE003"]#定义三个用户设备
    cell_list = ["Cell_01", "Cell_02", "Cell_03", "Cell_04", "Cell_05"]#定义5个小区
    rat_list = ["4G", "5G"]#定义无线接入技术的类型

    data = []#创建空列表，用来保存日志

    for i in range(rows):#循环 rows 次
        current_time = start_time + timedelta(seconds=i * 5)#生成当前日志的时间，每条日志相隔5秒

        ue_id = random.choice(ue_list)#从 ue_list 中随机选一个 UE
        cell_id = random.choice(cell_list)#从 cell_list 中随机选一个小区
        rat = random.choice(rat_list)#从 rat_list 中随机选一个网络类型

        # 大部分为正常数据，少部分为异常数据
        if random.random() < 0.8:#生成一个 0 到 1 之间的随机小数，即80% 概率生成正常数据
            rsrp = np.random.normal(-90, 8)
            #表示生成一个正常情况下的RSRP(Reference Signal Received Power,参考信号接收功率)值,简单理解就是手机收到的信号强度
            #一般RSRP是负数,比如-80dBm,数值越接近0,信号越好;
            #np.random.normal(-90, 8)表示生成一个正态分布随机数:平均值是-90,标准差是8
            rsrq = np.random.normal(-10, 2)#RSRQ是信号质量指标
            sinr = np.random.normal(18, 5)#SINR是Signal to Interference plus Noise Ratio,信号与干扰加噪声比
            #一般SINR越高越好,正常情况下平均值是18,说明信号质量较好
            dl_throughput = np.random.normal(250, 60)#下载速率大约 250 Mbps 附近
            ul_throughput = np.random.normal(70, 20)#上行速率
            latency = np.random.normal(30, 10)#网络延迟，30ms左右
            packet_loss = abs(np.random.normal(0.5, 0.3))#丢包率，不能为负，用abs取绝对值
            status = "Connected"#正常数据下，状态设置为Connected
            event = "None"#事件设置为None
        else:#生成异常状态下的数据
            rsrp = np.random.normal(-110, 5)
            rsrq = np.random.normal(-15, 2)
            sinr = np.random.normal(3, 2)
            dl_throughput = np.random.normal(40, 15)
            ul_throughput = np.random.normal(10, 5)
            latency = np.random.normal(100, 25)
            packet_loss = abs(np.random.normal(3, 1))
            status = random.choice(["WeakSignal", "Disconnected", "Connected"])
            #异常情况下，状态从三个里面随机选一个：弱信号，断开连接，仍然连接但信号不好
            event = random.choice(["None", "Handover", "HandoverFailure", "Reconnect"])
            #事件从几个里面随机选：无，发生小区切换，切换失败，重新连接

        row = {                        #创建字典
            "time": current_time.strftime("%Y-%m-%d %H:%M:%S"),##strftime的作用是把时间格式化成字符串
            "ue_id": ue_id,
            "cell_id": cell_id,
            "rat": rat,
            "rsrp": round(rsrp, 2),#表示保留两位小数
            "rsrq": round(rsrq, 2),
            "sinr": round(sinr, 2),
            "dl_throughput": round(max(dl_throughput, 0), 2),#取dl_throughput和0中较大的那个，防止为负，再保留两位小数
            "ul_throughput": round(max(ul_throughput, 0), 2),
            "latency": round(max(latency, 0), 2),
            "packet_loss": round(max(packet_loss, 0), 2),
            "status": status,
            "event": event
        }

        data.append(row)#把刚才生成的一行日志row加入到data列表里
        #循环1000次后，data中有1000个字典

    df = pd.DataFrame(data)#用 pandas把data转换成 DataFrame，类似Excel表格

    output_path.parent.mkdir(parents=True, exist_ok=True)#保证保存文件之前，父目录存在

    df.to_csv(output_path, index=False, encoding="utf-8-sig")#把DataFrame保存成CSV文件，不保留索引，文件编码为utf-8-sig
    print(f"模拟日志已生成：{output_path}")#f表示这是一个f-string，也叫格式化字符串，它可以把变量放进字符串里


if __name__ == "__main__":
    generate_sample_log()
