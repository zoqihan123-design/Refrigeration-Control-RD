"""Run the temperature deviation example."""

import argparse
import math


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate measured temperature minus setpoint.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--measured-c", type=float, default=8.0, help="measured temperature in °C"
    )
    parser.add_argument(
        "--setpoint-c", type=float, default=4.0, help="setpoint in °C"
    )
    args = parser.parse_args()

    deviation = args.measured_c - args.setpoint_c
    if not math.isfinite(deviation):
        parser.error("the temperature deviation must be finite")

    print(f"Temperature deviation: {deviation:+.2f} °C")


if __name__ == "__main__":
    main()
