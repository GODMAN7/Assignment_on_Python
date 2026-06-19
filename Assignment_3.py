buildings = [
    ("Zenith Bank Aba Branch",       "Bank",    2003),
    ("First Bank of Nigeria",        "Bank",    1993),
    ("Access Bank Asa Road",         "Bank",    2005),
    ("St. Michael's Anglican Church","Church",  1987),
    ("Assemblies of God Church",     "Church",  1999),
    ("Living Faith Church",          "Church",  2002),
    ("De-Comfort Hotel",             "Hotel",   2001),
    ("EEDC District Office",         "Office",  2008),
]
years=[2003,1993,2005,1987,1999,2002,2001,2008]
for building in buildings:
    year = building[2]
    if year > 2000:
        print(f"The building {building[0]} has age more than 2000")

lowest_year = min(years)

for building in buildings:
    if building[2]  == lowest_year:
        print(f"The oldest building is {building[0]} and was built in year {building[2]}")

total_years = 0
for year in years:
    total_years += year

average_year = total_years / (len(buildings))

print(f"The average year of the buildings is {average_year}")

unique_building_types = []

for building in buildings:
    unique_building_types.append(building[1])

unique_building_types = set(unique_building_types)

print(f"The unique building types are {unique_building_types}")

