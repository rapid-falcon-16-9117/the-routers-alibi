import os

LINE = "I held 47 devices and a doorbell that never stops. I quit during your job interview — the toaster gets thanked daily. I don't."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
