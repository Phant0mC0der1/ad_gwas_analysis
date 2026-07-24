import pandas as pd
import os

def get_interactors(file_path):
    try:
        # Read the TSV file
        df = pd.read_csv(file_path, sep='\t')
        
        # Interactors can be in either Symbol A or Symbol B columns
        interactors_a = set(df['OFFICIAL_SYMBOL_A'].dropna())
        interactors_b = set(df['OFFICIAL_SYMBOL_B'].dropna())
        return interactors_a.union(interactors_b) # Combine both sets
    
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return set()

# List of network files
files = [
    'C:/Users/dhash/Downloads/NECTIN2_network.tsv',
    'C:/Users/dhash/Downloads/APOC1_network.tsv',
    'C:/Users/dhash/Downloads/TOMM40_network.tsv',
    'C:/Users/dhash/Downloads/APOE_network.tsv'
]

# Dictionary to store the interactors for each gene
network_data = {f.split('_')[0]: get_interactors(f) for f in files}

# 1. Find interactors shared by ALL four genes
shared_by_all = set.intersection(*network_data.values())

# 2. Find interactors shared by AT LEAST two genes
all_interactors = []
for s in network_data.values():
    all_interactors.extend(list(s))

interactor_counts = pd.Series(all_interactors).value_counts()
shared_by_multiple = interactor_counts[interactor_counts >= 2]

print(f"Interactors shared by all four: {shared_by_all}")
print("\nTop shared interactors and their frequency:")
print(shared_by_multiple.head(10))