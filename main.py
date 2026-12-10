#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — one line, the way she actually says it."""

LINE = (
    "Udah makan belum, nak? Jangan begadang, jangan lupa sholat, "
    "pulang jangan kemaleman \u2014 nanti kalau Ibu sudah nggak ada, "
    "baru kamu tahu rasanya."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
