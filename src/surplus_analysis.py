import pybaseball
import pandas as pd

def calculate_bref_surplus_value(year: int = 2024, dollars_per_war: float = 8.5) -> pd.DataFrame:
    """
    Pulls Baseball-Reference WAR data, filters by season,
    and calculates Market Value & Surplus Value.
    """
    print("Downloading Baseball-Reference daily WAR database...")
    
    #call function from pybaseball
    df_raw = pybaseball.bwar_bat()
    
    #make sure we're using a pandas df
    df_season = pd.DataFrame(df_raw)
    
    #filter for season
    df_season = df_season[df_season['year_ID'] == year].copy()
    
    #clean columns
    df_season['WAR'] = pd.to_numeric(df_season['WAR'], errors='coerce')
    df_season['PA'] = pd.to_numeric(df_season['PA'], errors='coerce')
    df_season['salary'] = pd.to_numeric(df_season['salary'], errors='coerce')
    
    #filter out low plate appearances (min 100)
    df_clean = df_season[df_season['PA'] >= 100].copy()
    
    #calculate market value based on bWAR
    df_clean['MarketValue_M'] = df_clean['WAR'] * dollars_per_war
    
    #convert salary from raw dollars to millions
    df_clean['Salary_M'] = df_clean['salary'] / 1_000_000
    
    #calculate surplus value
    df_clean['SurplusValue_M'] = df_clean['MarketValue_M'] - df_clean['Salary_M']
    
    #choose which cols to display
    cols = ['name_common', 'team_ID', 'year_ID', 'PA', 'WAR', 'Salary_M', 'MarketValue_M', 'SurplusValue_M']
    
    return df_clean[cols]

if __name__ == "__main__":
    df_2024 = calculate_bref_surplus_value(2024)
    
    print("\n--- TOP 10 HIGHEST SURPLUS VALUE PLAYERS (2024) ---")
    print(df_2024.sort_values(by='SurplusValue_M', ascending=False).head(10).to_string(index=False))