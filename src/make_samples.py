import pandas as pd

#Paths of the raw and cleaned full data sets
raw_path = "./Data/raw/denver_apartments.csv"
clean_path = './Data/clean/denver_apartments_cleaned.csv'

#Setting sample size and seed 
sample_size = 50
seed = 42

#Creating dataframe for the raw and cleaned data
raw_df = pd.read_csv(raw_path)
clean_df = pd.read_csv(clean_path)

#Create the sample of the raw data and then sort by index
raw_sample = raw_df.sample(n=min(sample_size, len(raw_df)), random_state=seed).sort_index()

#Create a set of the links from the sampled apartments in the raw data
sample_links = set(raw_sample["Link"].dropna())

#Filter the clean data by the properties chosen in the raw sample
clean_sample = clean_df[clean_df["Link"].isin(sample_links)]

#Export the raw and clean sample to csv
raw_sample.to_csv("./Data/raw/denver_apartments_raw_sample.csv", index=False)
clean_sample.to_csv("./Data/clean/denver_apartments_cleaned_sample.csv", index=False)