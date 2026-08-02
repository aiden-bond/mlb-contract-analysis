from pybaseball import bwar_bat

print("Pulling Baseball-Reference WAR...")
df = bwar_bat()

# Filter for 2024 and view top players
df_2024 = df[df['year_ID'] == 2024].sort_values(by='WAR', ascending=False)
print(df_2024[['name_common', 'team_ID', 'WAR']].head())