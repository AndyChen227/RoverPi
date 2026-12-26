#!/usr/bin/env python3
"""rover_lidar.py — STP-23L 单点激光测距模组的共享模块。

这个文件是激光模组在代码里的**单一事实来源**：端口发现、帧切分、点解析、
以及一帧内 12 个点的统计都只写在这里一次。lidar_live.py 里那份解析代码是
手抄的，再抄第三份就一定会出现两份不一致的解析——这和当初把引脚定义收拢
进 rover_pins.py 是同一个理由。

本模块**只读串口**，不碰 GPIO，不控制电机。

帧结构来自 2026-08-21 的实测反推，完整推导见 docs/sensors/stp23l-protocol.md。

## 这里故意没有什么

没有"障碍判定"、没有阈值、没有 usable/unsafe 这类布尔值。

那一层需要三个还不存在的数字：真正无回波时模组返回什么、confidence 会不会
离开 100、30% PWM 下的制动距离。在拿到它们之前写一个 is_blocked() 出来，
写进去的只能是猜测，而猜测一旦有了函数名就会被当成结论。所以本模块只提供
事实（读到了什么），判定层等 docs/sensors/stp23l-test-plan.md 的测试跑完再写。
"""

import glob
import statistics
import struct
import time
from collections import Counter, namedtuple

import serial
from serial.tools import list_ports


# ---------------------------------------------------------------------------
# 链路层参数（已验证）
# ---------------------------------------------------------------------------
BAUD = 230400                    # 实测确定，不是手册抄来的
DEFAULT_PORT = "/dev/ttyACM0"    # 转接板是标准 CDC 设备，所以是 ACM 不是 USB

# 已验证的 USB 转串口适配器身份。端口号会随插拔顺序变，VID/PID 不会。
ADAPTER_VID = 0x1A86            # QinHeng Electronics（沁恒）
ADAPTER_PID = 0x55D4            # USB Single Serial


# ---------------------------------------------------------------------------
# 帧结构（已验证，见 docs/sensors/stp23l-protocol.md 第 2 节）
# ---------------------------------------------------------------------------
SYNC = b"\xAA\xAA\xAA\xAA"
FRAME_LEN = 195
POINT_OFF = 10                   # 点数据从偏移 10 开始，不是 8
POINT_LEN = 15
POINTS_PER_FRAME = 12
POINT_FMT = "<HHIBIH"            # 距离 噪声 峰值 置信 积分 参考 = 15 字节
NOMINAL_HZ = 10.0                # 实测 9.97 帧/秒

# 帧头之后固定不变的 6 个字节：包类型 00 02、未知 00 00、负载长度 B8 00 = 184。
# 把它们一起当作校验条件，等于把同步头从 4 字节加长到 10 字节。数据里凑巧出现
# AA AA AA AA 的概率不低（距离字段 0xAAAA = 43690 不可能，但噪声/峰值/积分
# 字段完全可能连出四个 AA），再多比对 6 个字节可以基本排除假帧头。
PACKET_HEADER = b"\x00\x02\x00\x00\xB8\x00"

# 观察到的 intg 上限 0xA000。**这是假说不是结论**：1000 mm 时 12 个点全部
# 精确等于这个数，看起来是天花板，但还没有在受控条件下确认过。
INTG_CEILING = 40960

# 手册标称量程下限 30 mm。低于它的读数不是"很近"，而是"超出规格"，
# 必须和正常近距读数分开统计。
MIN_RANGE_MM = 30
MAX_RANGE_MM = 7500


Point = namedtuple("Point", "dist noise peak conf intg reftof")


# ---------------------------------------------------------------------------
# 端口发现
# ---------------------------------------------------------------------------
def discover_port(preferred=None):
    """找出激光模组所在的串口，找不到返回 None。

    按可靠性从高到低尝试三种办法：

    1. 调用方指定的端口（比如命令行参数），直接用；
    2. 按 USB VID/PID 匹配已验证的那块转接板 —— 这是唯一在多个串口设备
       同时存在时还能选对的办法；
    3. 退回到扫描 /dev/ttyACM*，取序号最小的一个。

    第 2 步就是"手柄自动发现"要解决的同一个问题：设备节点号是内核按插入
    顺序分配的，写死在代码里的 /dev/ttyACM0 或 /dev/input/event11 只在
    当次开机有效。
    """
    if preferred:
        return preferred

    for port in list_ports.comports():
        if port.vid == ADAPTER_VID and port.pid == ADAPTER_PID:
            return port.device

    candidates = sorted(glob.glob("/dev/ttyACM*"))
    return candidates[0] if candidates else None


def describe_ports():
    """返回系统当前所有串口的可读描述，用于打不开端口时给出线索。"""
    ports = list(list_ports.comports())
    if not ports:
        return ["  （系统里一个串口都没有 —— 检查 USB 是否插好）"]
    lines = []
    for p in ports:
        ident = f"{p.vid:04x}:{p.pid:04x}" if p.vid is not None else "????:????"
        mark = "  ← 已验证的激光转接板" if (p.vid, p.pid) == (ADAPTER_VID, ADAPTER_PID) else ""
        lines.append(f"  {p.device}  |  {ident}  |  {p.description}{mark}")
    return lines


def open_port(port=None, timeout=0.05):
    """打开激光模组串口。失败时抛 serial.SerialException，由调用方决定怎么报错。"""
    resolved = discover_port(port)
    if resolved is None:
        raise serial.SerialException("没有找到任何 /dev/ttyACM* 串口设备")
    ser = serial.Serial(resolved, BAUD, timeout=timeout)
    ser.reset_input_buffer()
    return ser


# ---------------------------------------------------------------------------
# 帧读取
# ---------------------------------------------------------------------------
def header_ok(frame):
    """帧头 10 字节是否全部符合已验证的固定模式。"""
    return frame[:4] == SYNC and frame[4:10] == PACKET_HEADER


class FrameReader:
    """从串口连续切出完整帧，并统计切帧过程本身的健康度。

    统计量不是装饰。dropped_bytes 持续增长意味着串口在丢数据（线缆、供电或
    USB 带宽问题），而这在只看距离读数时完全看不出来——距离照样刷新，只是
    刷新得比应该的慢。装到会动的车上以后，这类问题只会更常见。
    """

    def __init__(self, ser):
        self.ser = ser
        self.buf = bytearray()
        self.frames = 0            # 成功切出的完整帧数
        self.dropped_bytes = 0     # 因为对不上帧头而丢弃的字节数
        self.false_syncs = 0       # 找到 AA AA AA AA 但后 6 字节对不上的次数

    def iter_frames(self, seconds=None):
        """产出完整帧的 bytes。seconds 为 None 时无限运行，靠 Ctrl+C 或 break 停止。"""
        t_end = None if seconds is None else time.monotonic() + seconds

        while t_end is None or time.monotonic() < t_end:
            chunk = self.ser.read(4096)
            if chunk:
                self.buf.extend(chunk)

            while True:
                i = self.buf.find(SYNC)

                if i == -1:
                    # 缓冲区里没有帧头。末尾最多 3 个字节可能是被切断的帧头，
                    # 必须留下，其余全是垃圾。
                    if len(self.buf) > 3:
                        self.dropped_bytes += len(self.buf) - 3
                        del self.buf[:-3]
                    break

                if i:
                    self.dropped_bytes += i
                    del self.buf[:i]

                if len(self.buf) < FRAME_LEN:
                    break          # 帧还没收全，等下一批字节

                frame = bytes(self.buf[:FRAME_LEN])
                if header_ok(frame):
                    del self.buf[:FRAME_LEN]
                    self.frames += 1
                    yield frame
                else:
                    # 假帧头：只丢掉这 4 个字节继续往后找，不能丢整帧，
                    # 因为真帧头可能就在这 4 个字节后面。
                    self.false_syncs += 1
                    self.dropped_bytes += 4
                    del self.buf[:4]


# ---------------------------------------------------------------------------
# 解析与统计
# ---------------------------------------------------------------------------
def parse_points(frame):
    """把一帧的 12 个点解析成 Point 列表。"""
    points = []
    for k in range(POINTS_PER_FRAME):
        off = POINT_OFF + k * POINT_LEN
        points.append(Point(*struct.unpack(POINT_FMT, frame[off:off + POINT_LEN])))
    return points


def frame_timestamp(frame):
    """模组自己的时间戳（uint32）。用来判断帧是否真的是新的。"""
    return struct.unpack("<I", frame[190:194])[0]


def frame_checksum(frame):
    """帧尾的校验字节。**算法尚未确定**，本模块不据此丢弃任何帧。"""
    return frame[194]


def summarize(points):
    """把一批点（一帧或多帧）压成一组统计量。

    距离的中位数只对**有效点**（dist > 0）计算，但零值本身单独计数——把零
    混进中位数会让"一半读数失效"看起来像"距离变近了一点"，这正是最危险的
    误读方向。
    """
    dists = [p.dist for p in points]
    valid = [d for d in dists if d > 0]
    below_min = [d for d in valid if d < MIN_RANGE_MM]
    confs = [p.conf for p in points]
    intgs = [p.intg for p in points]

    return {
        "n_points": len(points),
        "dist_median": int(statistics.median(valid)) if valid else 0,
        "dist_min": min(valid) if valid else 0,
        "dist_max": max(valid) if valid else 0,
        "spread": (max(valid) - min(valid)) if valid else 0,
        "zeros": len(dists) - len(valid),
        "below_min": len(below_min),
        "conf_min": min(confs) if confs else 0,
        "conf_max": max(confs) if confs else 0,
        "conf_hist": Counter(confs),
        "intg_min": min(intgs) if intgs else 0,
        "intg_max": max(intgs) if intgs else 0,
        "intg_saturated": sum(1 for v in intgs if v >= INTG_CEILING),
        "noise_median": int(statistics.median([p.noise for p in points])) if points else 0,
        "peak_median": int(statistics.median([p.peak for p in points])) if points else 0,
        "reftof_median": int(statistics.median([p.reftof for p in points])) if points else 0,
    }
