import os

text = "My umbrella saw the rain, remembered its childhood trauma, and chose to become a very expensive hat."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
