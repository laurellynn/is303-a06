'''
Laurel Lynn 
IS 303 = A06

Weather Analysis
Analyzes daily weather from weather with date, temperature, precipitation, and city
Finds Avg temp by city, monthly preciptiation trends, and hottest/coldest days

Inputs:
weather_analysis.csv: 36 rows, 7 columns: city, month, avg_high_f, avg_low_f, precipitation_in, snowfall_in, avg_humidity_pct

Processes: 
- load_data(): reads CSV into DataFrame
- clean_data(): drop row with missing cities, standardizes cities and months to titlte case
- validate_data(): asserts missing temperatures
- analyze_data(): groupby city
for temperature
- create_chart(): bar chart of temperature by city

Outputs: 
- avg Temperature by city (printed table)
- monthly precipitation trends (printed table)
= hottest/coldest days in each city
'''

import pandas as pd
import matplotlib.pyplot as plt 

def load_data(filepath):
    """Load CSV and return DataFrame"""
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} rows from {filepath}")
    return df

def clean_data(df): 
    #drop rows with no city
    df = df.dropna(subset=["snowfall_in"]) 
    df = df.dropna(subset=["avg_humidity_pct"])
    df = df.dropna(subset=["precipitation_in"])
    df = df.dropna(subset=["avg_low_f"])
    df = df.dropna(subset=["avg_high_f"]) 
    df = df.dropna(subset=["month"])
    df = df.dropna(subset=["city"])
    
   
    #strip whitespace and standardize to title case
    df["city"] = df["city"].str.strip().str.title()
    df["month"] = df["month"].str.strip().str.title()


    # #Extract only numbers from the rest of the data
    num_cols = ["avg_high_f", "avg_low_f", "precipitation_in", "snowfall_in", "avg_humidity_pct"]
    for col in num_cols:
        df[col] = df[col].astype(str).str.extract(r'([\d.]+)').astype(float)
    return df


def validate_data(df):
    assert df["city"].isnull().sum() == 0, "Missing city names"
    assert df["month"].isnull().sum() == 0, "Missing month values"
    assert df["avg_high_f"].isnull().sum() == 0, "Missing avg_high_f values"
    assert df["avg_low_f"].isnull().sum() == 0, "Missing avg_low_f values"
    assert df["precipitation_in"].isnull().sum() == 0, "Missing precipitation_in values"
    assert df["snowfall_in"].isnull().sum() == 0, "Missing snowfall_in values"
    assert df["avg_humidity_pct"].isnull().sum() == 0, "Missing avg_humidity_pct values"
    print("Data validation passed: No missing values in key columns")

def analyze_data(df):
    '''analyze temperature by city'''
    temp_by_city = df.groupby("city")[["avg_high_f", "avg_low_f"]].mean().sort_values(
        by = "avg_high_f", ascending=False
    )
    print("\n=== Temperature by City ===")
    print(temp_by_city)


    #monthly precipitation trends
    monthly_precip = df.groupby("month")["precipitation_in"].mean()
    print("\n=== Average Precipitation per Month ===")
    print(monthly_precip.to_frame())

    return monthly_precip, temp_by_city

def create_temp_chart(temp_by_city):
    ''' Create and save a bar chart of temp by month'''
    temp_by_city.plot(kind="bar", color="red")
    plt.title("Average Temperature by City")
    plt.xlabel("City")
    plt.ylabel("Temperature")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("temp_by_city.png")
    plt.close()
    print("\nChart saved as temp_by_city.png")
    

def create_precip_chart(monthly_precip):
    ''' Create and save a line chart of temp by month'''
    monthly_precip.plot(kind="line", color="blue")
    plt.title("Average Precipitation per Month")
    plt.xlabel("Month")
    plt.ylabel("Precipitation in Inches")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("monthly_precip.png")
    plt.close()
    print("\nChart saved as monthly_precip.png")

# --- Main Pipeline ---

df = load_data("weather_data.csv")
df = clean_data(df)
validate_data(df)
monthly_precip, temp_by_city = analyze_data(df)
create_temp_chart(temp_by_city)
create_precip_chart(monthly_precip)
