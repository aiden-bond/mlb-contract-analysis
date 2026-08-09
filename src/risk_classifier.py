import pybaseball
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def train_risk_classifier(start_year: int = 2018, end_year: int = 2024):
    # Pass return_all=True to pull age and all underlying columns
    df_raw = pd.DataFrame(pybaseball.bwar_bat(return_all=True))
    
    # Convert year_ID to numeric before comparison
    df_raw['year_ID'] = pd.to_numeric(df_raw['year_ID'], errors='coerce')
    df = df_raw[(df_raw['year_ID'] >= start_year) & (df_raw['year_ID'] <= end_year)].copy()
    
    # Numeric conversions
    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    df['WAR'] = pd.to_numeric(df['WAR'], errors='coerce')
    df['PA'] = pd.to_numeric(df['PA'], errors='coerce')
    df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
    
    # Filter for veteran/FA deals
    df_clean = df[(df['PA'] >= 100) & (df['salary'] >= 2_000_000)].copy()
    df_clean['Salary_M'] = df_clean['salary'] / 1_000_000
    df_clean['MarketValue_M'] = df_clean['WAR'] * 8.5
    df_clean['SurplusValue_M'] = df_clean['MarketValue_M'] - df_clean['Salary_M']
    
    # Target variable: 1 if contract resulted in negative surplus value (Overpaid/Bust), 0 if positive return
    df_clean['High_Risk_Bust'] = (df_clean['SurplusValue_M'] < 0).astype(int)
    
    # Feature matrix
    X = df_clean[['age', 'PA', 'Salary_M']]
    y = df_clean['High_Risk_Bust']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    print("--- RISK CLASSIFIER EVALUATION REPORT ---")
    print(classification_report(y_test, y_pred))
    
    return clf

if __name__ == "__main__":
    model = train_risk_classifier()