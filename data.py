import csv
import random

rows = 10000000  # nombre de lignes, ajuste selon tes besoins
columns = ["id", "nom", "email", "date_creation"]

with open("data_lourde.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(columns)  # en-tête
    for i in range(1, rows+1):
        writer.writerow([
            i,
            f"Nom{i}",
            f"user{i}@exemple.com",
            f"2026-03-{random.randint(1,28):02d}"
        ])
