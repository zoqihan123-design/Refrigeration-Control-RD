"""对照 P01 库温比较与制冷许可的八个稳态样本。"""

import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sys


FIELDS = ("sample_s", "room_temp_c", "set_temp_c", "permit", "demand", "command")
EXPECTED_CSV = (
    Path(__file__).resolve().parents[1] / "simulation_data" / "examples" / "p01-expected.csv"
)


def read_samples(path: Path) -> dict[Decimal, tuple[Decimal, ...]]:
    samples = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, strict=True)
        if tuple(next(reader, ())) != FIELDS:
            raise ValueError(f"{path} 表头应为 {','.join(FIELDS)}")

        for row in reader:
            if len(row) != len(FIELDS):
                raise ValueError(f"{path} 第 {reader.line_num} 行应有 {len(FIELDS)} 列")
            try:
                sample_s, *values = [Decimal(value) for value in row]
            except InvalidOperation as error:
                raise ValueError(f"{path} 第 {reader.line_num} 行包含无效数字") from error
            if not sample_s.is_finite() or any(not value.is_finite() for value in values):
                raise ValueError(f"{path} 第 {reader.line_num} 行必须使用有限数字")
            if sample_s in samples:
                raise ValueError(f"{path} 包含重复采样时刻 {sample_s} s")
            samples[sample_s] = tuple(values)
    return samples


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observed_csv", type=Path, help="Amesim 稳态实测 CSV")
    args = parser.parse_args()
    try:
        expected = read_samples(EXPECTED_CSV)
        observed = read_samples(args.observed_csv)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    errors = [
        f"缺少采样时刻 {time} s" for time in sorted(expected.keys() - observed.keys())
    ]
    errors.extend(
        f"多出采样时刻 {time} s" for time in sorted(observed.keys() - expected.keys())
    )
    for time in sorted(expected.keys() & observed.keys()):
        for field, want, got in zip(FIELDS[1:], expected[time], observed[time], strict=True):
            if got != want:
                errors.append(f"{time} s 的 {field} 预期 {want}，实测 {got}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"P01 稳态样本核对通过（{len(expected)} 点）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
