# Refrigeration-Control-RD
制冷系统控制研发、Amesim动态仿真与控制算法学习项目

这是面向制冷工程的长期实操项目。用熟悉的制冷循环、传热和设备测试经验，把控制需求转成可运行的 Amesim 模型、可判读的曲线和可复现的工程报告。目标是在 2027 年 5–6 月求职前，能讲清控制逻辑、闭环设计、动态响应和算法落地过程。

## 从这里开始

1. 打开 [第一课 P01 库温比较与制冷许可](amesim_models/P01/01-temperature-permit.md)，搭建信号逻辑并完成八个测试工况。
2. 在 [每周任务](Weekly_Tasks.md) 查看工时和交付物，用 [学习记录](Learning_Log.md) 保存模型、曲线和结论。
3. 按 [学习路线图](Roadmap.md) 推进十个阶段，在 [学习进度](Progress.md) 更新验收结果，将待解决的问题登记到 [技术问题追踪](Issue_Tracker.md)。

每周暂定 6–8 小时，从仿真和实验现象出发。比较、偏差、采样、积分和限幅等知识随工程问题补充。Python 用于交叉验证，C 语言与单片机知识在控制逻辑清楚后随移植任务学习。[长期教学与研发协作规则](AGENTS.md)

## 研发资料

| 目录 | 用途 |
| --- | --- |
| [Amesim 仿真模型](amesim_models/README.md) | 模型、搭建说明、版本和运行证据 |
| [控制策略](control_strategies/README.md) | 测点、控制目标、逻辑、工况和验收 |
| [工程数学](math_notes/README.md) | 由工程问题引出的公式、量纲和直觉 |
| [仿真数据](simulation_data/README.md) | 预期值、原始导出、统一字段和结果 |
| [Python 算法](python_algorithms/README.md) | 数据核对、离线算法和工具用法 |
| [C 语言程序](c_programs/README.md) | 主机验证、控制算法移植和板端证据 |
| [技术报告](reports/README.md) | 试验分析、工程决策和可展示案例 |

## Python 辅助工具

使用 Python 3.11 或更新版本。在仓库根目录执行以下命令。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
```

运行已有的温度偏差示例。偏差表示测量温度减去设定温度，两项以 °C 输入，温差在该示例中显示为 °C。

```sh
python -m refrigeration_control_rd
```

也可以通过命令行指定两个温度。下例应输出 `Temperature deviation: -2.00 °C`。

```sh
refrigeration-control-rd --measured-c 2 --setpoint-c 4
```

默认测量温度为 8 °C，设定温度为 4 °C，输出 `Temperature deviation: +4.00 °C`。源代码位于 [Python 包](src/refrigeration_control_rd/)，包配置位于 [pyproject.toml](pyproject.toml)。该示例和 [P01 数据复核工具](python_algorithms/README.md) 均使用 Python 标准库。
