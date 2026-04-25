# ==========================================
# Pokemon Statistical Analysis Project
# ==========================================

import pandas as pd
import random

# Lists used for report storage
attack_speed_list = []
battle_results = []
manual_stats_report = []
group_stats = {}

# ==========================================
# 1. FILE HANDLING WITH EXCEPTION
# ==========================================
try:
    df = pd.read_csv("Pokemon.csv")   # change to pokemon.csv only if your file name is lowercase
    print("✅ File loaded successfully!\n")
except FileNotFoundError:
    print("❌ File not found. Check the file path.")
    exit()
except PermissionError:
    print("❌ Permission denied while opening the file.")
    exit()
except Exception as e:
    print("❌ Error:", e)
    exit()


# ==========================================
# 2. DATA EXPLORATION
# ==========================================
print("🔹 First 10 rows:\n")
print(df.head(10))

print("\n🔹 Last 5 rows:\n")
print(df.tail(5))

print("\n🔹 Data Info:\n")
df.info()

print("\n🔹 Pokemon with Attack > 100 OR Speed > 90:\n")
for index, row in df.iterrows():
    if row['Attack'] > 100 or row['Speed'] > 90:
        result = f"{row['Name']} - Attack: {row['Attack']} Speed: {row['Speed']}"
        print(result)
        attack_speed_list.append(result)


# ==========================================
# 3. HANDLE MISSING VALUES
# ==========================================
missing_before = df['Type 2'].isna().sum()

for i in range(len(df)):
    if pd.isna(df.loc[i, 'Type 2']):
        df.loc[i, 'Type 2'] = "None"

missing_after = df['Type 2'].isna().sum()

print("\n✅ Missing values handled!")
print("Missing Type 2 before:", missing_before)
print("Missing Type 2 after:", missing_after)


# ==========================================
# 4. CREATE NEW COLUMNS
# ==========================================

# TotalPower
df['TotalPower'] = (
    df['HP'] + df['Attack'] + df['Defense'] +
    df['Sp. Atk'] + df['Sp. Def'] + df['Speed']
)

# Attack_Defense_Ratio
ratio_list = []
for i in range(len(df)):
    try:
        ratio = df.loc[i, 'Attack'] / df.loc[i, 'Defense']
    except ZeroDivisionError:
        ratio = 0
    ratio_list.append(ratio)

df['Attack_Defense_Ratio'] = ratio_list

# PowerCategory
categories = []
for power in df['TotalPower']:
    if power < 300:
        categories.append("Weak")
    elif power < 450:
        categories.append("Average")
    elif power < 580:
        categories.append("Strong")
    else:
        categories.append("Legendary-level")

df['PowerCategory'] = categories

print("\n✅ New columns created!")


# ==========================================
# 5. UNIQUE TYPE COMBINATIONS
# ==========================================
type_set = set()

for i in range(len(df)):
    combo = (df.loc[i, 'Type 1'], df.loc[i, 'Type 2'])
    type_set.add(combo)

sample_combos = random.sample(list(type_set), min(5, len(type_set)))

print("\n🔹 Total unique type combinations:", len(type_set))
print("🔹 Sample combinations:", sample_combos)


# ==========================================
# 6. LEGENDARY FLAG OPERATIONS
# ==========================================
df['LegendaryFlag'] = df['Legendary'].astype(int)
df['HighAttackFlag'] = (df['Attack'] > 100).astype(int)
df['HighSpeedFlag'] = (df['Speed'] > 100).astype(int)

df['Legendary_AND_HighAttack'] = df['LegendaryFlag'] & df['HighAttackFlag']
df['Legendary_OR_HighSpeed'] = df['LegendaryFlag'] | df['HighSpeedFlag']
df['Legendary_XOR_HighSpeed'] = df['LegendaryFlag'] ^ df['HighSpeedFlag']

legendary_and_count = int(df['Legendary_AND_HighAttack'].sum())
legendary_or_count = int(df['Legendary_OR_HighSpeed'].sum())
legendary_xor_count = int(df['Legendary_XOR_HighSpeed'].sum())

print("\n🔹 Legendary AND High Attack count:", legendary_and_count)
print("🔹 Legendary OR High Speed count:", legendary_or_count)
print("🔹 Legendary XOR High Speed count:", legendary_xor_count)


# ==========================================
# 7. BATTLE SIMULATION
# ==========================================
print("\n⚔️ Battle Simulation ⚔️")

sample = df.sample(20).reset_index(drop=True)

for i in range(0, 20, 2):
    p1 = sample.iloc[i]
    p2 = sample.iloc[i + 1]

    if i % 4 == 0:
        if p1['Attack'] > p2['Defense']:
            winner = p1['Name']
        elif p1['Attack'] < p2['Defense']:
            winner = p2['Name']
        else:
            winner = "Draw"

        result = f"{p1['Name']} vs {p2['Name']} -> Winner: {winner} (Attack vs Defense)"
    else:
        if p1['Speed'] > p2['TotalPower']:
            winner = p1['Name']
        elif p1['Speed'] < p2['TotalPower']:
            winner = p2['Name']
        else:
            winner = "Draw"

        result = f"{p1['Name']} vs {p2['Name']} -> Winner: {winner} (Speed vs TotalPower)"

    print(result)
    battle_results.append(result)


# ==========================================
# 8. STATISTICS CALCULATION
# ==========================================

# Recursive sum
def recursive_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + recursive_sum(lst[1:])

# Manual mode
def manual_mode(data):
    freq = {}
    for value in data:
        if value in freq:
            freq[value] += 1
        else:
            freq[value] = 1

    max_count = max(freq.values())
    modes = []

    for key, value in freq.items():
        if value == max_count:
            modes.append(key)

    return modes

cols = ['HP', 'Attack', 'Defense', 'Speed', 'TotalPower']

for col in cols:
    data = list(df[col])

    total = recursive_sum(data)
    mean = total / len(data)

    sorted_data = sorted(data)
    mid = len(data) // 2

    if len(data) % 2 == 0:
        median = (sorted_data[mid] + sorted_data[mid - 1]) / 2
    else:
        median = sorted_data[mid]

    mode = manual_mode(data)
    minimum = min(data)
    maximum = max(data)

    print(f"\n🔹 {col} Stats (Manual):")
    print("Mean:", mean)
    print("Median:", median)
    print("Mode:", mode)
    print("Min:", minimum)
    print("Max:", maximum)

    manual_stats_report.append(f"{col} Statistics:")
    manual_stats_report.append(f"Mean: {mean}")
    manual_stats_report.append(f"Median: {median}")
    manual_stats_report.append(f"Mode: {mode}")
    manual_stats_report.append(f"Min: {minimum}")
    manual_stats_report.append(f"Max: {maximum}")
    manual_stats_report.append("")

print("\n🔹 Pandas Statistics:\n")
pandas_stats = df[['HP', 'Attack', 'Defense', 'Speed', 'TotalPower']].describe()
print(pandas_stats)


# Group statistics by Type 1
type1_stats = {}
for t in df['Type 1'].unique():
    subset = df[df['Type 1'] == t]
    type1_stats[t] = {
        'Average HP': subset['HP'].mean(),
        'Average Attack': subset['Attack'].mean(),
        'Average Defense': subset['Defense'].mean(),
        'Average Speed': subset['Speed'].mean(),
        'Average TotalPower': subset['TotalPower'].mean()
    }

# Group statistics by Generation
generation_stats = {}
for g in df['Generation'].unique():
    subset = df[df['Generation'] == g]
    generation_stats[g] = {
        'Average HP': subset['HP'].mean(),
        'Average Attack': subset['Attack'].mean(),
        'Average Defense': subset['Defense'].mean(),
        'Average Speed': subset['Speed'].mean(),
        'Average TotalPower': subset['TotalPower'].mean()
    }

# Group statistics by Legendary
legendary_stats = {}
for l in df['Legendary'].unique():
    subset = df[df['Legendary'] == l]
    legendary_stats[str(l)] = {
        'Average HP': subset['HP'].mean(),
        'Average Attack': subset['Attack'].mean(),
        'Average Defense': subset['Defense'].mean(),
        'Average Speed': subset['Speed'].mean(),
        'Average TotalPower': subset['TotalPower'].mean()
    }

group_stats['Type 1'] = type1_stats
group_stats['Generation'] = generation_stats
group_stats['Legendary'] = legendary_stats


# ==========================================
# 9. FINAL REPORT GENERATION
# ==========================================
try:
    with open("pokemon_analysis_report.txt", "w", encoding="utf-8") as file:
        file.write("Pokemon Statistical Analysis Report\n")
        file.write("=" * 50 + "\n")

        # Basic information
        file.write(f"\nTotal Pokemon: {len(df)}")
        file.write(f"\nTotal Rows: {df.shape[0]}")
        file.write(f"\nTotal Columns: {df.shape[1]}")
        file.write(f"\nColumn Names: {list(df.columns)}\n")

        # Data exploration summary
        file.write("\nFirst 10 Rows:\n")
        file.write(df.head(10).to_string())
        file.write("\n\nLast 5 Rows:\n")
        file.write(df.tail(5).to_string())

        file.write("\n\nPokemon with Attack > 100 OR Speed > 90:\n")
        for item in attack_speed_list[:50]:
            file.write(item + "\n")
        file.write(f"\nTotal count: {len(attack_speed_list)}\n")

        # Missing values
        file.write("\nMissing Value Handling:\n")
        file.write(f"Missing Type 2 before handling: {missing_before}\n")
        file.write(f"Missing Type 2 after handling: {missing_after}\n")
        file.write("Missing Type 2 values replaced with 'None'\n")

        # New columns
        file.write("\nNew Columns Created:\n")
        file.write("1. TotalPower = HP + Attack + Defense + Sp. Atk + Sp. Def + Speed\n")
        file.write("2. Attack_Defense_Ratio = Attack / Defense\n")
        file.write("3. PowerCategory = Weak / Average / Strong / Legendary-level\n")

        # Unique combinations
        file.write(f"\nUnique Type 1 and Type 2 combinations: {len(type_set)}\n")
        file.write("Sample combinations:\n")
        for combo in sample_combos:
            file.write(str(combo) + "\n")

        # Legendary analysis
        file.write("\nLegendary Flag Analysis:\n")
        file.write(f"Legendary AND High Attack count: {legendary_and_count}\n")
        file.write(f"Legendary OR High Speed count: {legendary_or_count}\n")
        file.write(f"Legendary XOR High Speed count: {legendary_xor_count}\n")

        # Battle simulation
        file.write("\nBattle Simulation Results:\n")
        for battle in battle_results:
            file.write(battle + "\n")

        # Manual statistics
        file.write("\nManual Statistics:\n")
        for line in manual_stats_report:
            file.write(line + "\n")

        # Pandas statistics
        file.write("\nPandas Statistics:\n")
        file.write(pandas_stats.to_string())
        file.write("\n")

        # Top 5 strongest
        file.write("\nTop 5 Strongest Pokemon:\n")
        top = df.sort_values(by='TotalPower', ascending=False).head(5)
        for name in top['Name']:
            file.write(name + "\n")

        # Grouped statistics
        file.write("\nGrouped Statistics by Type 1:\n")
        for key, value in group_stats['Type 1'].items():
            file.write(f"{key}: {value}\n")

        file.write("\nGrouped Statistics by Generation:\n")
        for key, value in group_stats['Generation'].items():
            file.write(f"{key}: {value}\n")

        file.write("\nGrouped Statistics by Legendary:\n")
        for key, value in group_stats['Legendary'].items():
            file.write(f"{key}: {value}\n")

    print("\n✅ Report generated successfully!")

except Exception as e:
    print("❌ Error writing report:", e)


# ==========================================
# 10. SAVE PROCESSED DATASET
# ==========================================
try:
    df.to_csv("Pokemon_processed.csv", index=False)
    print("✅ Processed dataset saved successfully!")
except Exception as e:
    print("❌ Error saving processed dataset:", e)