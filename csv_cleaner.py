import csv

# otevírání a čištění csv souboru
with open(
    "data.csv",
    "r",
) as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=";")
    fields = next(csv_reader)
    rows = list(csv_reader)

    for num_of_row, row in enumerate(rows):
        for i, single_value in enumerate(row):
            if i == 0:
                row[i] = (single_value.strip()).title()
            elif i == 1:
                row[i] = (single_value.strip()).capitalize()
        if "" in row:
            print(
                f"Řádek číslo {num_of_row + 2} obsahuje nevyplněné pole. Počet nevyplněných polí: {row.count('')}"  # +2 protože první řádek je hlavička
            )

    cleaned_rows = []
    for num_of_row, row in enumerate(rows):
        if len(fields) == row.count(""):
            print(
                f"Řádek číslo {num_of_row + 2} byl odstraněn, protože měl jen prázdná pole."
            )  # +2 protože první řádek je hlavička
            continue
        cleaned_rows.append(row)

    rows = cleaned_rows


# tvorba nového souboru, pravidlo - pokud je celý řádek nevyplněn, respektive má 3 '', tak nebude pou6it pro nový čistý csv soubor
rows.insert(0, fields)

csv_file_path = "csv_cleaned.csv"

with open(csv_file_path, mode="w", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerows(rows)

print("Vyčištěný soubor csv_cleaned.csv byl vytvořen.")
