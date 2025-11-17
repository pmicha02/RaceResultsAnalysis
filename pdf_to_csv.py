import camelot

PDF_PATH = "OlympusMan2025Overall.pdf"

# Choose "stream" for no grid lines, "lattice" for bordered tables
tables = camelot.read_pdf(
    PDF_PATH,
    pages="all",
    flavor="stream",
    strip_text="\n"
)

print(f"Total tables found: {tables.n}\n")

for i, table in enumerate(tables):
    csv_name = f"table_{i}.csv"
    table.df.to_csv("csv_files/" + csv_name, index=False, encoding="utf-8-sig")
    print(f"Saved: {csv_name}")