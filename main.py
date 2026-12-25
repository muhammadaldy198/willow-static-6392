"""Write one last line from a phone at one percent battery."""

import os

LINE = "At 1%, tell Marco his wife just got his 'five minutes away'—with my location still at the bar."


def main():
    assert 1 <= len(LINE) <= 159 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
