Shared Interactor Identification
Overview

This repository contains the Shared Interactor Identification pipeline developed as part of my Extended Project Qualification (EPQ):

Can Genome-Wide Association Studies (GWAS) be leveraged to identify promising therapeutic targets for Alzheimer's disease?

The pipeline identifies proteins that interact with multiple Alzheimer's disease-associated genes, allowing shared interaction partners to be prioritised as potential therapeutic targets.

Motivation

Genome-wide association studies identify genetic loci associated with disease, but translating these findings into drug targets remains challenging.

This project investigates whether analysing shared protein interaction networks can reveal biologically important proteins that connect multiple Alzheimer's-associated genes.

Methodology

The workflow consists of:

Importing a list of Alzheimer's-associated genes.
Retrieving known protein-protein interactions.
Identifying proteins shared across multiple gene interaction networks.
Ranking shared interactors by frequency.
Exporting candidate proteins for downstream biological analysis.
Features
Shared interactor detection
Protein interaction network analysis
Candidate target prioritisation
CSV input/output
Modular Python implementation
Easily extendable to other diseases
Technologies
Python
Pandas
Requests
CSV Processing

(Replace or add libraries depending on what you actually used.)

Repository Structure
shared-interactor-identification/
│
├── data/              # Input gene lists
├── output/            # Generated results
├── src/               # Source code
├── requirements.txt
└── README.md
Example Workflow
Input:
APP
APOE
BIN1
TREM2

↓

Retrieve interaction partners

↓

Identify proteins appearing in multiple interaction networks

↓

Rank shared interactors

↓

Output prioritised candidate proteins
Example Output
Protein	Number of Associated Genes
Protein X	4
Protein Y	3
Protein Z	3

(Replace with a real example if possible.)
