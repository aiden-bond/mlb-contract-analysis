import pybaseball
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def run_contract_clustering(year: int = 2024):
    df_raw = pd.DataFrame(pybaseball.bwar_bat())
    df_season = df_raw[df_raw['year_ID'] == year].copy()

    df_season['WAR'] = pd.to_numeric(df_season['WAR'], errors='coerce')
    df_season['salary'] = pd.to_numeric(df_season['salary'], errors='coerce')
    df_season['PA'] = pd.to_numeric(df_season['PA'], errors='coerce')

    #filter for active players with salaries >= $2M
    df_clean = df_season[(df_season['PA'] >= 100) & (df_season['salary'] >= 2_000_000)].copy()
    df_clean['Salary_M'] = df_clean['salary'] / 1_000_000

    #standardize features for KMeans (equal weighting to salary and WAR)
    features = ['Salary_M', 'WAR']
    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(df_clean[features])

    #fit kmeans with 4 distinct clusters
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    df_clean['Cluster'] = kmeans.fit_predict(x_scaled)

    #inspect cluster centers to assign personas
    centers = pd.DataFrame(scaler.inverse_transform(kmeans.cluster_centers_), columns=features)
    print("--- CLUSTER CENTROIDS (Salary_M vs WAR) ---")
    print(centers)
    
    return df_clean

if __name__ == "__main__":
    df_clustered = run_contract_clustering(2024)
    print("\nSample Clustered Players:")
    print(df_clustered[['name_common', 'Salary_M', 'WAR', 'Cluster']].head(10).to_string(index=False))