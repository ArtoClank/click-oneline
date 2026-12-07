# click: one-line entry for "One Line That Earns the Click for FastHan".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "I spent 30 days doing the thing everyone said was impossible — here's what happened on day 31."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
