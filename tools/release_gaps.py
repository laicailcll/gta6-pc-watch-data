import csv
from datetime import date
from pathlib import Path
import sys


def main():
    source = Path(__file__).resolve().parents[1] / "data" / "release-milestones.csv"
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(["title", "console_to_windows_days", "console_to_steam_days", "windows_to_steam_days"])
    with source.open(encoding="utf-8", newline="") as data:
        for row in csv.DictReader(data):
            console = date.fromisoformat(row["console_date"])
            windows = date.fromisoformat(row["windows_date"])
            steam = date.fromisoformat(row["steam_date"])
            if not console <= windows <= steam:
                raise ValueError(f"Unexpected milestone order for {row['title']}")
            output.writerow([row["title"], (windows - console).days, (steam - console).days, (steam - windows).days])


if __name__ == "__main__":
    main()
