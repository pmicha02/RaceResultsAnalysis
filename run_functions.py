import functions as func

# Example usage of the count_rows_in_csv function
file_path = "csv_files/results.csv"
row_count = func.count_rows_in_csv(file_path)
print(f"NUM OF LINES: {row_count}")

# Example usage of the print_first_three function
func.print_first_three(file_path)

# Example usage of the count_dnf_athletes function
dnf_athletes = func.count_dnf_athletes(file_path)
dns_athletes = func.count_dns_athletes(file_path)
print(f"NUM OF DNF ATHLETES: {dnf_athletes}")
print(f"NUM OF DNS ATHLETES: {dns_athletes}")

# plot the time distribution
func.plot_time_distribution(file_path, bins=40)

