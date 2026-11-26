import os

ENTRY = "We're Uber for breadcrumbs: I deliver your stale bagels across the park in under a minute, and the best part is, our drivers work for crumbs."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
