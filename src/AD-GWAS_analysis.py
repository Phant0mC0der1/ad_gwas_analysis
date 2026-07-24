import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

#Load GWAS data into dataframe

file_path = "C:/Users/dhash/Downloads/AD_GWAS.tsv"

df = pd.read_csv(file_path, sep = "\t")
df = df[['CHR_ID', 'CHR_POS', 'MAPPED_GENE', 'SNP_ID_CURRENT','RISK ALLELE FREQUENCY', 'STRONGEST SNP-RISK ALLELE','P-VALUE', 'OR or BETA', 'MAPPED_TRAIT']]

# Filter for Alzheimer's disease related traits
df = df[df['MAPPED_TRAIT'].str.contains('Alzheimer', case=False, na=False)]

# Rename columns for easier access
df = df.rename(columns={
    'CHR_ID':'CHR',
    'CHR_POS':'BP',
    'SNP_ID_CURRENT':'SNP',
    'RISK ALLELE FREQUENCY':'MAF',
    'STRONGEST SNP-RISK ALLELE':'ALLELE',
    'P-VALUE':'P',
    'OR or BETA':'EFFECT'
})


# Quality control: remove rows with missing values in key columns and filter by minor allele frequency
df = df.dropna(subset=['CHR','BP','SNP','P','MAF'])
df = df[df['MAF'] != 'NR']
df["MAF"] = df["MAF"].astype(float)

# Filter by minor allele frequency >= 0.01
df = df[df['MAF'] >= 0.01]

print("Number of SNPs after QC:", len(df))
print("Most significant SNPs:")
print(df.nsmallest(10, 'P')[['SNP','MAPPED_GENE','P','EFFECT']])


# Manhattan Plot
df['-log10P'] = -np.log10(df['P'])
df['CHR'] = df['CHR'].replace({'X':23, 'Y':24})
df['CHR'] = pd.to_numeric(df['CHR'], errors='coerce')
df['CHR'] = df['CHR'].astype(int)


colors = ['#4E79A7', '#F28E2B'] * 12
fig, ax = plt.subplots(figsize=(12,6))

current_pos = 0
x_labels = []
x_ticks = []

for chrom in sorted(df['CHR'].unique()):
    chr_data = df[df['CHR'] == chrom]
    ax.scatter(current_pos + np.arange(len(chr_data)), chr_data['-log10P'],
               c=colors[chrom % len(colors)], s=10)
    x_labels.append(chrom)
    x_ticks.append(current_pos + len(chr_data)/2)
    current_pos += len(chr_data)

ax.axhline(-np.log10(5e-8), color='red', linestyle='--')
ax.set_xticks(x_ticks)
ax.set_xticklabels(x_labels)
ax.set_xlabel("Chromosome")
ax.set_ylabel("-log10(p-value)")
ax.set_title("Manhattan Plot: AD GWAS")
plt.show()

# QQ Plot
pvals = np.sort(df['P'])
expected = np.arange(1, len(pvals)+1) / (len(pvals)+1)

plt.figure(figsize=(6,6))
plt.scatter(-np.log10(expected), -np.log10(pvals), s=10)
plt.plot([0, -np.log10(min(expected))], [0, -np.log10(min(expected))], color='red')
plt.xlabel("Expected -log10(p)")
plt.ylabel("Observed -log10(p)")
plt.title("QQ Plot: AD GWAS")
plt.show()


