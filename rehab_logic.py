# Simple Logic to identify merchants needing rehabilitation
import pandas as pd

# Load the data
df = pd.read_csv('merchant_data_sample.csv')

# Define 'At-Risk' as > 14 days inactive OR > 3 support tickets
at_risk = df[(df['Days_Since_Last_Trans'] > 14) | (df['Support_Tickets_Month'] > 3)]

print("Merchants requiring immediate outreach:")
print(at_risk[['Merchant_ID', 'Business_Type', 'Rehab_Status']])
