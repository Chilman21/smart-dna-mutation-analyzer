# 🧬 Smart DNA Mutation Analyzer

A Python-based bioinformatics mini-tool that detects DNA mutations and analyzes their impact at both nucleotide and protein levels.

## 📌 Project Overview

This project compares a reference DNA sequence with a mutated DNA sequence and identifies:

- Substitutions
- Insertions
- Deletions
- Mutation percentage
- Protein-level changes
- Silent vs Missense/Nonsense mutations

It also validates DNA input and translates DNA into protein using the standard genetic code.

##Features

- ✅ DNA sequence validation (A, T, G, C only)
- ✅ Detects nucleotide-level mutations
- ✅ Calculates mutation percentage
- ✅ Translates DNA into amino acids
- ✅ Detects silent vs protein-altering mutations
- ✅ Clean formatted mutation report

##Concepts Used

- Python dictionaries
- Functions
- Loops & conditionals
- String slicing
- Lists & tuples
- Basic bioinformatics logic (Genetic Code translation)

## ▶ How to Run

1. Install Python (3.x)
2. Download the file:
   `smart_dna_mutation_analyzer.py`
3. Run in terminal:

```bash
python smart_dna_mutation_analyzer.py
```


## 🧪 Example Input

Reference DNA:
ATGCTA

Mutated DNA:
ATGATAA

## 📊 Example Output

Substitution at position 4: C → A  
Insertions: 1  
Deletions: 0  
Mutation Percentage: 33.33%  
Protein Changed

##Future Improvements

- FASTA file support
- Graphical interface (GUI)
- Mutation report export to file
- Advanced alignment algorithm

## Author

Developed by a Biotechnology student exploring Bioinformatics using Python.
