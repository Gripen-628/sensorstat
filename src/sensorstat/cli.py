# Copyright (c) 2026 Gripen-628
# SPDX-License-Identifier: BSD-3-Clause

import sys
import math
import statistics


def main():
    values = []

    # 標準入力から数値を読み込む
    for line_number, line in enumerate(sys.stdin, start=1):
        line = line.strip()

        # 空行は無視する
        if not line:
            continue

        try:
            value = float(line)

            # NaNや無限大は受け付けない
            if not math.isfinite(value):
                raise ValueError

            values.append(value)

        except ValueError:
            print(
                f"sensorstat: line {line_number}: "
                f"invalid number: {line}",
                file=sys.stderr
            )
            return 2

    # データが空の場合
    if not values:
        print(
            "sensorstat: no numeric data provided",
            file=sys.stderr
        )
        return 1

    # 統計情報を計算する
    count = len(values)
    minimum = min(values)
    maximum = max(values)
    mean = statistics.mean(values)
    median = statistics.median(values)
    stddev = statistics.pstdev(values)

    # 標準出力に結果を表示する
    print(f"Count: {count}")
    print(f"Min: {minimum:g}")
    print(f"Max: {maximum:g}")
    print(f"Mean: {mean:g}")
    print(f"Median: {median:g}")
    print(f"StdDev: {stddev:.6g}")

    return 0
