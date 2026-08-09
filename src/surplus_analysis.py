import pybaseball
import pandas as pd
import numpy as np

def calculate_bref_contract_metrics(year: int = 2024, dollars_per_war: float = 8.5, min_salary_m: float = 2.0) -> pd.DataFrame:
    """
    Pulls Baseball-Reference WAR data, filters by season,
    and calculates Surplus Value, Cost Per War, and Efficiency Index.
    """
    print(f"Downloading Baseball-Reference daily WAR database for {year}...")
    
    #call function from pybaseball
    df_raw = pybaseball.bwar_bat()
    
    #make sure we're using a pandas df
    df_season = pd.DataFrame(df_raw)
    
    #filter for season
    df_season = df_season[df_season['year_ID'] == year].copy()
    
    #clean columns
    df_season['WAR'] = pd.to_numeric(df_season['WAR'], errors='coerce').fillna(0)
    df_season['PA'] = pd.to_numeric(df_season['PA'], errors='coerce').fillna(0)
    df_season['salary'] = pd.to_numeric(df_season['salary'], errors='coerce')
    
    #filter out low plate appearances (min 100)
    df_clean = df_season[(df_season['PA'] >= 100) & (df_season['salary'].notna())].copy()

    #convert salary from raw dollars to millions
    df_clean['Salary_M'] = df_clean['salary'] / 1_000_000

    #filter for team-control
    if min_salary_m > 0:
        df_clean = df_clean[df_clean['Salary_M'] >= min_salary_m].copy()
    
    #market value = bWAR * $/WAR
    df_clean['MarketValue_M'] = df_clean['WAR'] * dollars_per_war
    
    #surplus value = market value - salary
    df_clean['SurplusValue_M'] = df_clean['MarketValue_M'] - df_clean['Salary_M']

    #cost per WAR = salary / WAR
    df_clean['Cost_Per_WAR_M'] = np.where(
        df_clean['WAR'] > 0,
        df_clean['Salary_M'] / df_clean['WAR'],
        np.nan
    )

    #efficiency index = market value / salary
    df_clean['Efficiency_Index'] = np.where(
        df_clean['Salary_M'] >0,
        df_clean['MarketValue_M'] / df_clean['Salary_M'],
        np.nan
    )
    
    #choose which cols to display
    display_cols = [
        'name_common', 'team_ID', 'WAR', 'Salary_M', 
        'MarketValue_M', 'SurplusValue_M', 'Cost_Per_WAR_M', 'Efficiency_Index'
    ]

    res = df_clean[display_cols].copy()
    res[['Salary_M', 'MarketValue_M', 'SurplusValue_M', 'Cost_Per_WAR_M', 'Efficiency_Index']] = \
        res[['Salary_M', 'MarketValue_M', 'SurplusValue_M', 'Cost_Per_WAR_M', 'Efficiency_Index']].round(2)
        
    return res

if __name__ == "__main__":
    df_metrics = calculate_bref_contract_metrics(2024, dollars_per_war=8.5, min_salary_m=2.0)
    
    print("\n--- TOP 10 PLAYERS BY EFFICIENCY INDEX (MIN $2M SALARY, 2024) ---")
    print(df_metrics.sort_values(by='Efficiency_Index', ascending=False).head(10).to_string(index=False))

    print("\n--- TOP 10 PLAYERS BY SURPLUS VALUE (MIN $2M SALARY, 2024) ---")
    print(df_metrics.sort_values(by='SurplusValue_M', ascending=False).head(10).to_string(index=False))