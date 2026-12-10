# Funniest error message for a real-life problem.
import os

LINE = "Error 0x00000409: Your fridge light has stopped working, so your leftovers are now officially unidentified objects in a cold, dark void."

os.makedirs("/output", exist_ok=True)
out_path = os.path.join("/output", "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
