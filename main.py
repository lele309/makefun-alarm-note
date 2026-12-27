from pathlib import Path

note_line = "Dear boss: I rang at seven, he negotiated like it was a hostage situation, and snooze won. I am a clock, not a lawyer."
note_target = Path("/output/entry.txt")
note_target.parent.mkdir(parents=True, exist_ok=True)
note_target.write_text(note_line.strip())
