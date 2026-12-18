import os

LINE = "Grandma, I'm a cloud engineer: I rent invisible shelves in someone else's warehouse so companies can store their photo albums and panic less."

print(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
