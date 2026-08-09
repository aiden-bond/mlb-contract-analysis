import pybaseball
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

def build_age_curve_model(start_year: int = 2015, end_year: int = 2024):
    print("Fetching multi-year bWAR data for age-curve modeling...")
    # Passing return_all=True includes 'age' and all underlying columns
    df_raw = pd.DataFrame(pybaseball.bwar_bat(return_all=True))

    # Convert year_ID to numeric to prevent comparison errors
    df_raw['year_ID'] = pd.to_numeric(df_raw['year_ID'], errors='coerce')

    #filter years and clean columns
    df = df_raw[(df_raw['year_ID'] >= start_year) & (df_raw['year_ID'] <= end_year)].copy()
    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    df['WAR'] = pd.to_numeric(df['WAR'], errors='coerce')
    df['PA'] = pd.to_numeric(df['PA'], errors='coerce')

    #require qualifying players (semi-regular playtime) to isolate accurate skill aging
    df_clean = df[(df['PA'] >= 200) & (df['age'].notna()) & (df['WAR'].notna())].copy()

    x = df_clean[['age']].values
    y = df_clean['WAR'].values

    #fit quadratic polynomial features (age + age^2)
    poly = PolynomialFeatures(degree=2)
    x_poly = poly.fit_transform(x)

    model = LinearRegression()
    model.fit(x_poly, y)

    return model, poly

def project_contract(player_age_at_signing: int, contract_years: int, baseline_war: float, model, poly):
    """
    Projects expected WAR over a multi-year contract based on age decay relative to peak
    """
    ages = np.array([[player_age_at_signing + i] for i in range(contract_years)])

    #calculate relative multiplier against model baseline
    base_pred = model.predict(poly.transform([[player_age_at_signing]]))[0]
    future_preds = model.predict(poly.transform(ages))

    #apply relative aging factor to player's baseline WAR
    projected_wars = [max(0, baseline_war * (pred / base_pred)) for pred in future_preds]

    return list(zip(range(1, contract_years + 1), ages.flatten(), np.round(projected_wars, 2)))

if __name__ == "__main__":
    model, poly = build_age_curve_model()
    #example: 30 yo signing a 7-year deal after a 5.0 WAR season
    projections = project_contract(player_age_at_signing=30, contract_years=7, baseline_war=5.0, model=model, poly=poly)

    print("\n--- 7-YEAR CONTRACT WAR PROJECTION ---")
    for year, age, war in projections:
        print(f"Year {year} (Age {age}): {war} Projected WAR")