import pandas as pd 

file_path = "csv_files/results.csv"
df = pd.read_csv(file_path)
dnf_count = df['TOTAL TIME'].str.contains('DNF')
print(dnf_count)