import os

LINE = (
    "I rang at 7, you snoozed me nine times and threw me at the wall, "
    "so my batteries quit — I'm not an alarm anymore, I'm decor with boundaries."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
