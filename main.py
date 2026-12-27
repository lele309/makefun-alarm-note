from pathlib import Path

note_line = "Dear boss: I rang at seven, he hit snooze like it owed him money, then blamed me. I am a clock, not his lawyer."
note_target = Path("/output/entry.txt")
note_target.parent.mkdir(parents=True, exist_ok=True)
note_target.write_text(note_line.strip())
