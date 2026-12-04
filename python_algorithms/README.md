# Python 算法与数据复核

前期用 Python 复核 Amesim 的工况、输入和输出，随后再复现离散算法及生成主机测试向量。可安装的基础包和温度偏差示例见 [项目首页](../README.md)。

## P01 八点复核

从实际曲线填写 CSV，字段和单位见 [第一课记录要求](../amesim_models/P01/01-temperature-permit.md#记录与复核)。在仓库根目录用 Python 3.11 或更新版本执行。

```sh
python3 python_algorithms/check_p01.py /path/to/p01-observed.csv
```

脚本用 [课程预期数据](../simulation_data/examples/p01-expected.csv) 对照实测表。退出码 0 表示八个采样点完全一致，1 表示样本缺失、多出或读数不同，2 表示文件或格式错误。记录值须为有限数值，允许 `1` 与 `1.0` 等等值写法。动态跳变和复现性仍由 [第一课完整验收](../amesim_models/P01/01-temperature-permit.md#验收标准) 检查。
