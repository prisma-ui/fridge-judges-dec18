import os

LINE = (
    "Fourth visit at 2 AM and the lasagna still hasn't changed—"
    "at this point I'm not a fridge, I'm your accomplice with a light."
)

assert 1 <= len(LINE) <= 180, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
