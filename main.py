import os

# One bowl, five minutes, no cooking: cool curds, juicy tomato,
# a spoon of salsa for heat, and crushed crackers on top so
# every bite ends with a crunch.
LINE = (
    "In 5 minutes: stir 1 cup cottage cheese (~24g protein) with "
    "1/2 diced tomato and 1 tbsp salsa; top with a handful of "
    "crushed crackers so every bite crunches."
)

# Keep the recipe a single plain-text line, exactly as briefed.
LINE = " ".join(LINE.split())

# The brief caps the line at 180 characters.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 180, len(LINE)

assert LINE.endswith("."), "recipe ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
