"""Best One Line of Python — write the one-liner to /output/entry.txt."""
from pathlib import Path

# Final: digital sum of 2**1000 (Project Euler #16 density).
LINE = "print(sum(map(int, str(2**1000))))"

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
