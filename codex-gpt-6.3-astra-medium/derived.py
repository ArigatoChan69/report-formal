"""Check published worked examples against the underlying input data."""

from atlas import *


def check():
    a, b = 415, 945
    metrics = {
        "Global demand change, per cent": 100 * (b / a - 1),
        "Annualised change, per cent": 100 * ((b / a) ** (1 / 6) - 1),
        "Ideal V3 weights GB": 671 * 4 / 8,
        "Savings MWh": energy[6][-1] - energy[4][-1],
        "Malaysia change, points": regional[2][2] - regional[2][1],
        "Developer MYR": cost(10, 2) * fx,
        "Half cached USD": cost(10, 2, 5),
        "Long tier USD": cost(10, 2, 0, 5),
        "Medium less low USD": runs[2][6] - runs[3][6],
        "High less medium USD": runs[1][6] - runs[2][6],
        "Marginal USD/pass": (runs[1][6] - runs[2][6]) / (runs[1][4] - runs[2][4]),
    }
    for actual, target, digits in zip(
        metrics.values(),
        [128, 14.7, 335.5, 22776, 1.4, 669.12, 122, 280, 7.32, 11.39, 3.80],
        [0, 1, 1, 0, 1, 2, 0, 0, 2, 2, 2],
    ):
        assert round(actual, digits) == target
    assert energy[5][-1] == 76869 and runs[2][4] - runs[3][4] == 12
    save("data/processed/derived.csv", [["Measure", "Value"], *metrics.items()])


if __name__ == "__main__":
    check()
