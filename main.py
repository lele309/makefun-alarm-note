from pathlib import Path

clock_note_z9 = "Dear boss: I rang at seven, he hit snooze like it owed him money, then blamed me. I am a clock, not his lawyer."
clock_dest_z9 = Path("/output/entry.txt")
clock_dest_z9.parent.mkdir(parents=True, exist_ok=True)
clock_dest_z9.write_text(clock_note_z9.strip(), encoding="utf-8")
