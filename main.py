import os

ENTRY = "Sorry I'm late: the 7:42 bus driver spotted my ex at my stop, announced 'no stopping for heartbreak,' carried me two streets past work, then lent me his umbrella for the walk back past her."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
