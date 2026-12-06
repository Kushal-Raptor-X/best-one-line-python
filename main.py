"""Best One Line of Python — write the one-liner to /output/entry.txt."""
from pathlib import Path

# Final pick: Project Euler #16 density — digital sum of 2**1000 in one expression.
LINE = "print(sum(map(int, str(2**1000))))"

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
