import pandas as pd
import matplotlib.pyplot as plt

# count the rows in the .csv file 
def count_rows_in_csv(file_path):
    df = pd.read_csv(file_path)
    return len(df)

# print the full names of the first 3 athletes 
def print_first_three(file_path):
    df = pd.read_csv(file_path)
    first_three_names = df.head(3)
    for i, row in first_three_names.iterrows():
        first_name = row['NAME']
        last_name = row['SURNAME']
        time = row['TOTAL TIME']
        print(f"{i}. {first_name} {last_name} with time: {time}")

# count DNF athletes 
def count_dnf_athletes(file_path):
    df = pd.read_csv(file_path)
    dnf_count = df['TOTAL TIME'].str.contains('DNF').sum() #.str gives access to vectorized string functions
    return dnf_count

# count DNS athletes
def count_dns_athletes(file_path):
    df = pd.read_csv(file_path)
    dns_count = df['TOTAL TIME'].str.contains('DNS').sum()
    return dns_count

def plot_time_distribution(file_path, bins=20):
    df = pd.read_csv(file_path)

    # Remove DNF and DNS safely
    df = df[~df['TOTAL TIME'].str.contains('DNF|DNS', na=False)]

    # Clean possible whitespace
    df['TOTAL TIME'] = df['TOTAL TIME'].astype(str).str.strip()

    # Convert times to seconds properly
    df['TIME_SEC'] = pd.to_timedelta(df['TOTAL TIME'], errors='coerce').dt.total_seconds()

    # Drop rows where conversion failed
    df = df.dropna(subset=['TIME_SEC'])

    # Convert to minutes and hours
    df['TIME_MIN'] = df['TIME_SEC'] / 60
    df['TIME_HRS'] = df['TIME_SEC'] / 3600

    # Plot histogram
    plt.hist(df['TIME_HRS'], bins=bins)
    plt.xlabel("Finish Time (hours)")
    plt.ylabel("Number of Athletes")
    plt.title("Distribution of Athlete Finish Times")
    plt.show()
