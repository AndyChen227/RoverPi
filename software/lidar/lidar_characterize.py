#!/usr/bin/env python3
"""lidar_characterize.py — 记录一次带标注的激光测距试验，并把证据存成 CSV。

lidar_live.py 是给眼睛看的：数字在屏幕上滚，看完就没了。8 月 21 日那轮边界
测试之所以四项里有三项没触到边界，正是因为结论来自"当时看着挺稳"，而不是
来自可以事后复查的记录。

这个脚本做的是另一件事：**一次试验 = 一行证据**。每次运行都要求一个标注
（这次在测什么），采集固定时长，把统计量追加到 CSV，同时把原始字节存到
data/raw/ 以便事后重新分析。跑完一轮测试后，CSV 本身就是可以写进 devlog
的数据表。

本脚本**只读串口，不控制电机**，可以在小车通电但电机电源断开的状态下运行。

用法::

    python3 software/lidar/lidar_characterize.py --label 卷尺-300mm --truth 300
    python3 software/lidar/lidar_characterize.py --label 无回波-窗外 --seconds 15
    python3 software/lidar/lidar_characterize.py --list-ports

完整的试验清单和每一项的操作方法见 docs/sensors/stp23l-test-plan.md。
"""

import argparse
import csv
import datetime as dt
import os
import sys
import time

import serial

import rover_lidar as lidar


DEFAULT_CSV = "data/lidar/characterization.csv"
DEFAULT_RAW_DIR = "data/raw"
DEFAULT_SECONDS = 8.0

CSV_FIELDS = [
    "timestamp", "label", "truth_mm", "seconds", "frames", "hz", "points",
    "dist_median_mm", "dist_min_mm", "dist_max_mm", "spread_mm",
    "frame_median_min_mm", "frame_median_max_mm",
    "error_mm", "error_pct",
    "zero_pct", "below_min_pct",
    "conf_min", "conf_max", "conf_values",
    "intg_min", "intg_max", "intg_sat_pct",
    "noise_median", "peak_median", "reftof_median",
    "dropped_bytes", "false_syncs",
    "raw_file", "note",
]


def parse_args():
    p = argparse.ArgumentParser(
        description="记录一次带标注的 STP-23L 试验",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--label", help="这次试验在测什么，例如 卷尺-300mm、无回波-窗外")
    p.add_argument("--truth", type=float, default=None,
                   help="卷尺实测的参考距离（毫米）。只有对照试验才需要")
    p.add_argument("--seconds", type=float, default=DEFAULT_SECONDS,
                   help=f"采集时长，默认 {DEFAULT_SECONDS} 秒")
    p.add_argument("--port", default=None,
                   help="串口路径。不给就按 USB VID/PID 自动查找")
    p.add_argument("--csv", default=DEFAULT_CSV, help=f"结果 CSV，默认 {DEFAULT_CSV}")
    p.add_argument("--raw-dir", default=DEFAULT_RAW_DIR,
                   help=f"原始帧保存目录，默认 {DEFAULT_RAW_DIR}（已在 .gitignore 中）")
    p.add_argument("--no-raw", action="store_true", help="不保存原始字节")
    p.add_argument("--note", default="", help="附加备注，会原样写进 CSV")
    p.add_argument("--list-ports", action="store_true", help="只列出当前串口然后退出")
    return p.parse_args()


def slug(text):
    """把标注变成能安全用作文件名的形式（保留中文，替换掉路径字符）。"""
    bad = '/\\:*?"<>| \t'
    return "".join("-" if c in bad else c for c in text).strip("-") or "trial"


def pct(count, total):
    return 100.0 * count / total if total else 0.0


def main():
    args = parse_args()

    if args.list_ports:
        print("当前串口：")
        print("\n".join(lidar.describe_ports()))
        return 0

    if not args.label:
        print("必须给出 --label：一次试验没有标注，事后就没人知道它测的是什么。")
        print("例如： --label 卷尺-300mm --truth 300")
        return 2

    # --- 打开串口 ---------------------------------------------------------
    try:
        ser = lidar.open_port(args.port)
    except serial.SerialException as exc:
        print(f"打不开串口：{exc}\n")
        print("当前串口：")
        print("\n".join(lidar.describe_ports()))
        print("\n如果设备在列表里但打不开，多半是权限问题：确认当前用户在 dialout 组。")
        return 1

    print(f"端口 {ser.port} @ {lidar.BAUD}")
    print(f"标注 {args.label}"
          + (f"    参考距离 {args.truth:.0f} mm" if args.truth else ""))
    print(f"采集 {args.seconds:.0f} 秒 —— 保持目标不动，Ctrl+C 可提前结束\n")

    # --- 采集 -------------------------------------------------------------
    reader = lidar.FrameReader(ser)
    all_points = []
    frame_medians = []
    raw = bytearray()

    t0 = time.monotonic()
    last_print = 0.0
    interrupted = False

    try:
        for frame in reader.iter_frames(args.seconds):
            points = lidar.parse_points(frame)
            all_points.extend(points)
            raw.extend(frame)

            valid = [p.dist for p in points if p.dist > 0]
            if valid:
                valid.sort()
                frame_medians.append(valid[len(valid) // 2])

            now = time.monotonic()
            if now - last_print >= 0.3:
                last_print = now
                s = lidar.summarize(points)
                print(f"\r  {now - t0:5.1f}s  "
                      f"距离 {s['dist_median']:5d} mm  "
                      f"零值 {s['zeros']:2d}/12  "
                      f"置信 {s['conf_min']:3d}  "
                      f"积分 {s['intg_max']:6d}   ",
                      end="", flush=True)
    except KeyboardInterrupt:
        interrupted = True
    finally:
        ser.close()

    elapsed = time.monotonic() - t0
    print("\r" + " " * 70 + "\r", end="")

    if not all_points:
        print("一帧都没有收到。检查模组供电、USB 连接和线缆是否在安装时被压断。")
        return 3

    # --- 统计 -------------------------------------------------------------
    s = lidar.summarize(all_points)
    n = s["n_points"]
    hz = reader.frames / elapsed if elapsed else 0.0

    error_mm = error_pct = None
    if args.truth:
        error_mm = s["dist_median"] - args.truth
        error_pct = 100.0 * error_mm / args.truth

    # --- 保存原始字节 ------------------------------------------------------
    raw_file = ""
    if not args.no_raw:
        os.makedirs(args.raw_dir, exist_ok=True)
        stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        raw_file = os.path.join(args.raw_dir, f"lidar-{stamp}-{slug(args.label)}.bin")
        with open(raw_file, "wb") as f:
            f.write(raw)

    # --- 屏幕报告 ---------------------------------------------------------
    print("=" * 66)
    print(f"  {args.label}" + ("   （被 Ctrl+C 提前结束）" if interrupted else ""))
    print("=" * 66)
    print(f"  采集        {reader.frames} 帧 / {elapsed:.1f}s = {hz:.2f} Hz"
          f"   （标称 {lidar.NOMINAL_HZ:.0f} Hz）")
    print(f"  样本        {n} 个点")
    print()
    print(f"  距离中位数  {s['dist_median']} mm")
    print(f"  距离范围    {s['dist_min']} .. {s['dist_max']} mm   极差 {s['spread']} mm")
    if frame_medians:
        print(f"  帧中位数    {min(frame_medians)} .. {max(frame_medians)} mm"
              f"   ← 驱动层真正会看到的抖动")
    if error_mm is not None:
        print(f"  对照卷尺    {args.truth:.0f} mm   误差 {error_mm:+.0f} mm ({error_pct:+.1f}%)")
    print()
    print(f"  零值        {s['zeros']}/{n}  ({pct(s['zeros'], n):.1f}%)")
    print(f"  低于下限    {s['below_min']}/{n}  ({pct(s['below_min'], n):.1f}%)"
          f"   （< {lidar.MIN_RANGE_MM} mm，超出规格）")
    print()
    conf_summary = "  ".join(f"{v}×{c}" for v, c in
                             sorted(s["conf_hist"].items(), reverse=True))
    print(f"  置信度      {s['conf_min']} .. {s['conf_max']}      取值分布： {conf_summary}")
    if s["conf_min"] < 100:
        print("              ⚠ 置信度离开了 100 —— 这是一次有价值的观察，务必记进 devlog")
    print(f"  积分次数    {s['intg_min']} .. {s['intg_max']}"
          f"   顶格 {s['intg_saturated']}/{n} ({pct(s['intg_saturated'], n):.1f}%)"
          f"   （上限假说 {lidar.INTG_CEILING}）")
    print(f"  噪声/峰值   {s['noise_median']} / {s['peak_median']}")
    print(f"  参考通道    {s['reftof_median']}   （应恒定在 435 附近；若明显偏移说明温漂或故障）")
    print()
    print(f"  丢弃字节    {reader.dropped_bytes}   假帧头 {reader.false_syncs}")
    if reader.dropped_bytes > lidar.FRAME_LEN:
        print("              ⚠ 丢弃量超过一整帧 —— 串口在丢数据，先查线缆和供电")
    if raw_file:
        print(f"  原始数据    {raw_file}")
    print("=" * 66)

    # --- 追加 CSV ---------------------------------------------------------
    os.makedirs(os.path.dirname(args.csv) or ".", exist_ok=True)
    is_new = not os.path.exists(args.csv)
    with open(args.csv, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({
            "timestamp": dt.datetime.now().isoformat(timespec="seconds"),
            "label": args.label,
            "truth_mm": f"{args.truth:.0f}" if args.truth else "",
            "seconds": f"{elapsed:.1f}",
            "frames": reader.frames,
            "hz": f"{hz:.2f}",
            "points": n,
            "dist_median_mm": s["dist_median"],
            "dist_min_mm": s["dist_min"],
            "dist_max_mm": s["dist_max"],
            "spread_mm": s["spread"],
            "frame_median_min_mm": min(frame_medians) if frame_medians else "",
            "frame_median_max_mm": max(frame_medians) if frame_medians else "",
            "error_mm": f"{error_mm:+.0f}" if error_mm is not None else "",
            "error_pct": f"{error_pct:+.2f}" if error_pct is not None else "",
            "zero_pct": f"{pct(s['zeros'], n):.2f}",
            "below_min_pct": f"{pct(s['below_min'], n):.2f}",
            "conf_min": s["conf_min"],
            "conf_max": s["conf_max"],
            "conf_values": " ".join(f"{v}x{c}" for v, c in
                                    sorted(s["conf_hist"].items(), reverse=True)),
            "intg_min": s["intg_min"],
            "intg_max": s["intg_max"],
            "intg_sat_pct": f"{pct(s['intg_saturated'], n):.2f}",
            "noise_median": s["noise_median"],
            "peak_median": s["peak_median"],
            "reftof_median": s["reftof_median"],
            "dropped_bytes": reader.dropped_bytes,
            "false_syncs": reader.false_syncs,
            "raw_file": raw_file,
            "note": args.note + ("（提前结束）" if interrupted else ""),
        })

    print(f"已追加到 {args.csv}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
