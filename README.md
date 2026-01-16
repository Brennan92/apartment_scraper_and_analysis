# Denver Apartment Rental Market Analysis

This project analyzes apartment rental listings across the Denver metropolitan area using data scraped from Apartments.com. The goal is to explore how rental prices vary by number of bedrooms, location, and amenities, as well as uncover other patterns that may influence housing costs. 

### This project includes:
* A web scraping pipeline built with Playwright and BeautifulSoup
* A data cleaning workflow using pandas to normalize prices, bedroom counts, amenities, specials/discounts, and addresses
* An exploratory data analysis Jupyter Notebook with visualizations that examine price distributions, location effects, and amenity pricing differences. 


### Key insights:
* How rental prices scale with bedroom count
* Variation in rent by city
* Impact of popular amenities on average rent
* Price normalization by bedroom 
* Identification of high and low-end market outliers

### Technologies Used
* Python
* Playwright
* Beautiful Soup 
* pandas
* matplotlib
* seaborn
* Jupyter Notebook

## Scraper and Data:
#### Data Pipeline:
1. Scraper (Playwright + BeautifulSoup)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓
2. Raw CSV  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓
3. Data Cleaner (pandas)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓
4. Clean CSV  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;↓
5. Exploratory Data Analysis (matplotlib / seaborn)

#### Data Collection Notes:
Apartment listings were scraped from Apartments.com using Playwright and BeautifulSoup. Listings were limited to studio through 2 bedroom units, as well as limited between $1,000 and $3,000 to maintain project scope. 

Due to rate-limiting and bot-detection measures on the source site, the speed of the scraper was intentionally limited. The resulting dataset represents a snapshot in time and future use of the scraper may be affected by changes to the site's anti-bot mechanisms. 

#### Data File Notes:
In order to keep the repository lightweight and avoid committing large scraped datasets, only 50-row samples of the raw and cleaned datasets are committed. Both samples contain the **same listings** making it easy to track the changes applied when cleaning the data. 
