# Refrigeration-Control-RD
制冷系统控制研发、Amesim动态仿真与控制算法学习项目

## 安装

使用 Python 3.11 或更新版本。在仓库根目录执行以下命令。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

## 运行温度偏差示例

示例用测量温度减去设定温度。默认测量温度为 8 °C，设定温度为 4 °C，因此输出 `Temperature deviation: +4.00 °C`。

```sh
python -m refrigeration_control_rd
```

也可以通过命令行指定两个温度。下例应输出 `Temperature deviation: -2.00 °C`。

```sh
refrigeration-control-rd --measured-c 2 --setpoint-c 4
```

源代码位于 `src/refrigeration_control_rd/`，包元数据和命令行入口配置位于 `pyproject.toml`。该示例运行时只使用 Python 标准库。
