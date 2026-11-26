# sensorstat

## Overview

sensorstat is a Python command-line tool for analyzing numerical data obtained from sensors.

It reads numerical data from standard input and calculates the following statistical information:

- Number of data points
- Minimum value
- Maximum value
- Mean
- Median
- Population standard deviation

## Requirements

- Python 3.10 or later

## Installation

Clone the repository from GitHub.

```bash
git clone https://github.com/Gripen-628/sensorstat.git
cd sensorstat
```

Create and activate a virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install sensorstat.

```bash
python -m pip install -e .
```

## Usage

Enter one numerical value per line through standard input.

```bash
printf "10\n20\n30\n40\n50\n" | sensorstat
```

Output:

```text
Count: 5
Min: 10
Max: 50
Mean: 30
Median: 30
StdDev: 14.1421
```

Blank lines are ignored.

If invalid data or empty input is provided, an error message is displayed on standard error.

## Testing

Run the following command to execute the tests.

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the BSD 3-Clause License.

See the LICENSE file for details.

## 概要

sensorstatは、センサーなどから取得した数値データを
分析するPython製のコマンドラインツールです。

標準入力から数値を受け取り、以下の統計情報を
計算して標準出力に表示します。

- データの個数
- 最小値
- 最大値
- 平均値
- 中央値
- 母標準偏差

## 動作環境

- Python 3.10以上

## インストール方法

GitHubからリポジトリを取得します。

```bash
git clone https://github.com/Gripen-628/sensorstat.git
cd sensorstat
```

仮想環境を作成して有効化します。

```bash
python3 -m venv .venv
source .venv/bin/activate
```

sensorstatをインストールします。

```bash
python -m pip install -e .
```

## 使用方法

標準入力から1行につき1つの数値を入力します。

```bash
printf "10\n20\n30\n40\n50\n" | sensorstat
```

実行結果：

```text
Count: 5
Min: 10
Max: 50
Mean: 30
Median: 30
StdDev: 14.1421
```

空行は無視されます。

数値以外のデータや空の入力が与えられた場合は、
標準エラー出力にエラーメッセージを表示します。

## テスト方法

以下のコマンドでテストを実行できます。

```bash
python -m unittest discover -s tests -v
```

## ライセンス

BSD 3-Clause License.