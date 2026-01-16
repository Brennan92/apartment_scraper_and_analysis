import os
import pandas as pd
import re

#Get location of the raw data file and load into a pandas dataframe
base_dir = os.path.dirname(__file__)
data_path = os.path.join(base_dir, "../Data/raw/denver_apartments.csv")
df = pd.read_csv(data_path)

#Remove fully empty rows
before = len(df)
df.dropna(how="all", inplace=True)

#Checks if the most important data is missing, if so drop those rows
important_columns = ["Name", "Address", "Price", "Beds"]
df.dropna(subset=important_columns, inplace=True)

df.reset_index(drop=True, inplace=True)
after = len(df)
removed_blank_rows = before - after
if removed_blank_rows == 0:
    print("No empty rows found")
else:
    print(f"Removed {removed_blank_rows} empty rows")

#Remove duplicate Names and Addresses from the csv
before = len(df)
df.drop_duplicates(subset=["Name", "Address"], inplace=True)
after = len(df)
removed = before - after
if removed == 0:
    print("No duplicates found")
else:
    print(f"Removed {removed} duplicates")


#Parse price column and create a new min_price and max_price as integers
def parse_price(price_range):
    price_string = price_range.replace("$", "").replace(",", "").strip()

    if "-" in price_string:
        parts = price_string.split("-")

        min_price = int(parts[0].strip())
        max_price = int(parts[1].strip())

        return min_price, max_price

    else:
        price = int(price_string)
        return price, price

prices_parsed = df["Price"].apply(parse_price)
df["min_price"] = prices_parsed.apply(lambda x: x[0])
df["max_price"] = prices_parsed.apply(lambda x: x[1])


#Parse the beds column and create a new min_beds and max_beds as integers
def parse_beds(bed_range):
    beds_string = bed_range.replace("Studio", "0").replace("Beds", "").replace("Bed", "").strip()

    if "," in beds_string:
        parts = beds_string.split(",")

        beds_string = parts[0]
    
    if "-" in beds_string:
        parts = beds_string.split("-")

        min_beds = int(parts[0].strip())
        max_beds = int(parts[1].strip())

        return min_beds, max_beds

    else:
        beds = int(beds_string)

        return beds, beds
    
beds_parsed = df["Beds"].apply(parse_beds)
df["min_beds"] = beds_parsed.apply(lambda x: x[0])
df["max_beds"] = beds_parsed.apply(lambda x: x[1])


#Parse the amenities into a list instead of comma seperated values
def parse_amenities(amenities_string):
    if isinstance(amenities_string, str) and amenities_string.strip():
        amenities = [a.strip() for a in amenities_string.split(",") if a.strip()]
        return amenities
    
    else:
        return []

df["Amenities"] = df["Amenities"].apply(parse_amenities)

#Parse the specials into more consitent formats
def parse_specials(specials_string):
    if isinstance(specials_string, str) and specials_string.strip():
        cleaned_specials = specials_string.strip()
        lower = cleaned_specials.lower()

        for prefix in ["move-in special:", "move in special:", "special:", "limited time offer:"]:
            if lower.startswith(prefix):
                cleaned_specials = cleaned_specials[len(prefix):].strip()
                break

        return cleaned_specials

    else:
        return ""
    
df["Specials"] = df["Specials"].apply(parse_specials)

#Parse address into street, city, state, and zip code
def parse_address(address_string):
    if isinstance(address_string, str) and address_string.strip():
        parts = [p.strip() for p in address_string.split(",")]

        if len(parts) == 3:
            street = parts[0].title()
            city = parts[1].title()
            state_zip = parts[2]

            state_match = re.search(r"[A-Z]{2}", state_zip)
            zip_match = re.search(r"\d{5}", state_zip)

            state = state_match.group() if state_match else None
            zipcode = zip_match.group() if zip_match else None

            return street, city, state, zipcode
            
    return None, None, None, None

df[["Street", "City", "State", "Zipcode"]] = df["Address"].apply(lambda x: pd.Series(parse_address(x)))

#Add a column for location for possible future use
df["Location"] = df["City"] + ", " + df["State"]

#Output dataframe to csv file 
output_path = os.path.join(base_dir, "../Data/clean/denver_apartments_cleaned.csv")
os.makedirs(os.path.dirname(output_path), exist_ok=True)
df.to_csv(output_path, index=False)