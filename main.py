import os

TEXT = "Excuse my human: I rang twice, the snooze button negotiated a hostage deal, and somehow I'm the one writing this note."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
