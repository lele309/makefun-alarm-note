import os

TEXT = "Please excuse my human: I rang, they negotiated, the snooze button won on a technicality, and I am but a clock."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
