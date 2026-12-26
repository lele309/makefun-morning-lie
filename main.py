import os

TEXT = "Today I'll go to bed early, answer every message, and become the sort of person whose clean laundry never lives on a chair for a week."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
