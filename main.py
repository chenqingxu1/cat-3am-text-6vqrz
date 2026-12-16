import os
LINE = "3:00 a.m. I sat on your face to check for signs of life. You passed. Breakfast is now legally due."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")





