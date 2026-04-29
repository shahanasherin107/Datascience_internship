from scrap1 import*
with open("countries.csv", "w", encoding="utf-8") as file:
    # Header
    file.write("Country,Capital,Population,Area\n")
    
    # Data
    for country in country_list:
        file.write(f"{country[0]},{country[1]},{country[2]},{country[3]}\n")

print("CSV file created successfully!")