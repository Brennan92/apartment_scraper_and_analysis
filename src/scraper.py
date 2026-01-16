from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time
import csv 
import os

def main():
    with sync_playwright() as p:
        #Open chrome browser in a window to monitor progress
        browser = p.chromium.launch(channel="chrome", headless=False)
        page = browser.new_page()

        #Create list to store apartment data dictionaries
        apartments_data = []
        print("Opening Apartments.com...")

        #Can change the URL for different cities or different filters
        base_url = "https://www.apartments.com/denver-co/max-2-bedrooms-1000-to-3000/" #Set to search in Denver for apartments between studio and 2 bedrooms between $1,000 and $3,000
        page_number = 1

        #Apartments.com loops back to the first page after hitting page 18, this is used to detect if a page if being repeated 
        seen_first_listings = set()

        #Start to loop through the pages on Apartments.com and scrape the data
        while True:
            #Start at base_url and add what page number it is on
            page_url = base_url if page_number == 1 else f"{base_url}{page_number}/"
            print(f"Scraping page {page_number}...")

            page.goto(page_url, timeout=60000)
            html = page.content()
            soup = BeautifulSoup(html, "html.parser")
            listings = soup.find_all("li", class_="mortar-wrapper")

            #Check to make sure listings are on the page
            if not listings:
                print("No more listings. Stopping")
                break

            #Grab first listing on the page and check if it has been seen before
            first_listing_tag = listings[0].find("span", class_="js-placardTitle title")
            first_listing_name = first_listing_tag.get_text(strip=True) if first_listing_tag else None

            if first_listing_name in seen_first_listings:
                print("Duplicate page detected, stopping.")
                break

            seen_first_listings.add(first_listing_name)

            #Loop through each listing on the page
            for listing in listings:

                #After about 6 pages Apartments.com changes the formatting of listings
                #Checks to see if the format has changed and still pulls the necessary data
                if "silverpropres" in listing.get("class", []):
                    name_tag = listing.select_one(".js-placardTitle")
                    price_tag = listing.select_one(".price-range")
                    beds_tag = listing.select_one(".bed-range")

                    name = name_tag.get_text(strip=True) if name_tag else None
                    address = name
                    price = price_tag.get_text(strip=True) if price_tag else None
                    beds = beds_tag.get_text(strip=True) if beds_tag else None
                    link = listing.get("data-url", None)

                #If the page is normal, pulls all of the aparment data from the property card
                else:
                    name_tag = listing.select_one(".js-placardTitle")
                    address_tag = listing.select_one(".property-address.js-url")
                    price_tag = listing.select_one(".property-pricing, .price-range, .property-rents")
                    beds_tag = listing.select_one(".property-beds, .bed-range")
                    amenities_tag = listing.select(".property-amenities span, .property-amenities li")
                    specials_tag = listing.select_one(".property-specials")
                    link_tag = listing.select_one("a.property-link")

                    name = name_tag.get_text(strip=True) if name_tag else None
                    address = address_tag.get_text(strip=True) if address_tag else None
                    price = price_tag.get_text(strip=True) if price_tag else None
                    beds = beds_tag.get_text(strip=True) if beds_tag else None
                    amenities = ", ".join(a.get_text(strip=True) for a in amenities_tag) if amenities_tag else None
                    specials = specials_tag.get_text(strip=True) if specials_tag else None
                    link = link_tag["href"] if link_tag and link_tag.has_attr("href") else None

                    #Some specials on the property card contain more information on the property page, opens new window and pulls the specials information from there
                    if specials == "Specials" or specials == "Discounts" and link:
                        detail_page = browser.new_page()
                        detail_page.goto(link, timeout=60000)
                        time.sleep(4)
                        detail_soup = BeautifulSoup(detail_page.content(), "html.parser")
                        specials_div = detail_soup.find("div", class_="system-message message-neutral has-icon message-dashed")

                        if specials_div:
                            special_type = specials_div.find("p", class_="header4").get_text(strip=True) if specials_div.find("p", class_="header4") else None
                            special_text = specials_div.find("p", class_="copy").get_text(strip=True) if specials_div.find("p", class_="copy") else None

                            specials = f"{special_type}: {special_text}" if special_type and special_text else special_text
                        else:
                            specials = None

                        detail_page.close()

                #Adds dictionary of the apartments data to the apartments data list
                apartments_data.append({
                    "Name": name,
                    "Address": address,
                    "Price": price,
                    "Beds": beds,
                    "Amenities": amenities,
                    "Specials": specials,
                    "Link": link
                })


            print(f"Scraped {len(apartments_data)} apartments after {page_number} pages")

            #Stop momentarily to bypass bot detection
            time.sleep(1.5)
            page_number += 1

        browser.close()

        #Save the data to a csv file in Data/raw
        output_dir = os.path.join(os.path.dirname(__file__), "../Data/raw")
        os.makedirs(os.path.join(output_dir), exist_ok=True)

        output_path = os.path.join(output_dir, "denver_apartments.csv")

        with open(output_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["Name", "Address", "Price", "Beds", "Amenities", "Specials", "Link"])
            writer.writeheader()
            writer.writerows(apartments_data)

        print(f"Saved {len(apartments_data)} listings to {output_path}")


if __name__ == "__main__":
    main()