#!/usr/bin/env python3
"""Split data/figures/paced-breathing.csv (transcribed from the research
record) into one table per method with the error (shown minus paced rate)
and a small horizontal offset per method, for the paced-breathing figure.
Prints the largest error per method and recording. Standard library only.
"""
import csv
import pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent.parent / "data" / "figures"
OFFSETS = {"phone": -0.35, "acc": 0.0, "ecg": 0.35}


def main() -> None:
    lines = [line for line in (DATA / "paced-breathing.csv").read_text().splitlines() if not line.startswith("#")]
    rows = list(csv.DictReader(lines))
    largest = {}
    for method, offset in OFFSETS.items():
        with open(DATA / f"paced-{method}.csv", "w") as out:
            out.write("x,error,lying\n")
            for row in rows:
                if row["method"] != method:
                    continue
                error = float(row["value"]) - float(row["truth"])
                out.write(f"{float(row['truth']) + offset:.2f},{error:.2f},{row['posture']}\n")
                key = (method, row["recording"])
                largest[key] = max(largest.get(key, 0.0), abs(error))
    for (method, recording), error in sorted(largest.items()):
        print(f"{method:6s} {recording}: largest |error| {error:.2f} breaths/min")


if __name__ == "__main__":
    main()
