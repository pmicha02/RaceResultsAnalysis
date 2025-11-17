import pandas as pd 

df1 = pd.read_csv("csv_files/table_0.csv", header=3) # skip the first 3 lines, treat line 4 as header
column_names = df1.columns.tolist()
#print(column_names)
df2 = pd.read_csv("csv_files/table_2.csv", skiprows=1) # skip the first line 
df2.columns = column_names

df = pd.concat([df1, df2], ignore_index=True)

df.to_csv("csv_files/results.csv", index=False, encoding="utf-8-sig")