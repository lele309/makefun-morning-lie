import os

TEXT = "Today I'll get up on the first alarm, make my bed, and become a person whose laundry chair is just a chair."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
