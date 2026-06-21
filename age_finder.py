from datetime import date

# Input DOB
year = int(input("Enter Birth Year: "))
month = int(input("Enter Birth Month: "))
day = int(input("Enter Birth Day: "))

birth_date = date(year, month, day)
today = date.today()

# Calculate age in years
years = today.year - birth_date.year

if (today.month, today.day) < (birth_date.month, birth_date.day):
    years -= 1

print("\n----- Age Details -----")
print("Date of Birth:", birth_date)
print("Current Age:", years, "years")