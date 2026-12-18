import os

# Day three. Morale is high; the task itself remains untouched.
# Forty-seven subtasks done, and the original five minutes still waiting.
ENTRY = """Status: the five-minute task is entering day three. I have completed 47 subtasks, none of which were the task."""
LIMIT = 160

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
