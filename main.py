from pathlib import Path

LINE = "Today I'll get up on the first alarm, make my bed, and become a person whose laundry chair is just a chair."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
