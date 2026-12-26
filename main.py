import os

ENTRY = "Five more minutes and I'll become a person who meal-preps, answers emails, and has never met the snooze button."

assert "\n" not in ENTRY
assert len(ENTRY) <= 240

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
