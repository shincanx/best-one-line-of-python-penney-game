import os

ONE_LINE = "import random;random.seed(42);R=lambda s:R(s+'HT'[random.getrandbits(1)])if s[-3:]not in('HHT','THH')else s[-3:]=='THH';w=sum(R('')for _ in range(999));print(f\"Penney's game: THH {w} — HHT {999-w} in 999 races. Second move beats first, 3 times in 4\")"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ONE_LINE)

# Prove the line runs exactly as written: execute it and show its verdict.
exec(ONE_LINE)
