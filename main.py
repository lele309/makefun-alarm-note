from pathlib import Path

LINE = "Please excuse my human: I rang, they negotiated, the snooze button won on a technicality, and I am but a clock."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
