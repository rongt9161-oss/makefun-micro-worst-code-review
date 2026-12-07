import os

# Entry for make.fun: The Worst Sentence in a Code Review.
# Writes exactly one line — the entry — to /output/entry.txt.
# 89 characters — inside the 280-character gate.
LINE = "This is fine, but my intern wrote the same thing in a weekend, and his version has tests."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
