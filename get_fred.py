from fredapi import Fred
import pandas as pd

start_date = '1990-01-01'
end_date = '2026-01-01'
#enter a key for fred
mykey = input("Enter your FRED API key: ")

# Replace 'YOUR_API_KEY' with the key from FRED website
fred = Fred(api_key=mykey)

# Common Bond Series IDs:
# 'DGS10' = U.S. 10-Year Treasury Yield
# 'IUKL' = UK 10-Year Government Bond Yield (Gilt)
fred_data = {}
for mykey in ['DGS10', 'IUKL']:
    fred_data[mykey] = fred.get_series(mykey, observation_start=start_date, )
    fred_data[mykey].to_csv(f"{mykey}_data_{start_date}_{end_date}.csv")



# Convert to DataFrame for easy viewing
bond_df = pd.DataFrame(bond_yield, columns=['Yield'])
#save to csv
breakpoint()
bond_df.to_csv("us_10yr_bond_yield.csv")
#print(bond_df.tail())