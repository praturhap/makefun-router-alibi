import os

# The entry: a constant, so output is fully deterministic (1-140 chars, one line).
LINE = "I dropped you mid-pitch when you said 'let me share my screen.' I've seen your browser history. I did it out of love."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
