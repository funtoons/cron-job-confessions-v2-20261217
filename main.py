import os

LINE = (
    "I set 0 0 1 * *, then 'helpfully' filled the blanks: "
    "* * * * *. The blanks were load-bearing. So was your inbox."
)

assert 1 <= len(LINE) <= 140, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
