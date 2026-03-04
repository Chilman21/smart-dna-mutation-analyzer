# Genetic Code Dictionary
genetic_code = {
    "ATA":"I", "ATC":"I", "ATT":"I", "ATG":"M",
    "ACA":"T", "ACC":"T", "ACG":"T", "ACT":"T",
    "AAC":"N", "AAT":"N", "AAA":"K", "AAG":"K",
    "AGC":"S", "AGT":"S", "AGA":"R", "AGG":"R",
    "CTA":"L", "CTC":"L", "CTG":"L", "CTT":"L",
    "CCA":"P", "CCC":"P", "CCG":"P", "CCT":"P",
    "CAC":"H", "CAT":"H", "CAA":"Q", "CAG":"Q",
    "CGA":"R", "CGC":"R", "CGG":"R", "CGT":"R",
    "GTA":"V", "GTC":"V", "GTG":"V", "GTT":"V",
    "GCA":"A", "GCC":"A", "GCG":"A", "GCT":"A",
    "GAC":"D", "GAT":"D", "GAA":"E", "GAG":"E",
    "GGA":"G", "GGC":"G", "GGG":"G", "GGT":"G",
    "TCA":"S", "TCC":"S", "TCG":"S", "TCT":"S",
    "TTC":"F", "TTT":"F", "TTA":"L", "TTG":"L",
    "TAC":"Y", "TAT":"Y", "TAA":"_", "TAG":"_",
    "TGC":"C", "TGT":"C", "TGA":"_", "TGG":"W"
}

# Function to validate DNA sequence
def is_valid_dna(sequence):
    valid_bases = {"A", "T", "G", "C"}
    return all(base in valid_bases for base in sequence)

# Function to translate DNA to protein
def translate_dna(sequence):
    protein = ""

    if len(sequence) % 3 != 0:
        print("⚠ Warning: Sequence length is not multiple of 3. Extra bases will be ignored.")

    for i in range(0, len(sequence)-2, 3):
        codon = sequence[i:i+3]
        protein += genetic_code.get(codon, "X")

    return protein

# Main mutation detection function
def detect_mutations(reference, mutated):

    reference = reference.upper()
    mutated = mutated.upper()

    if not is_valid_dna(reference) or not is_valid_dna(mutated):
        print("❌ Error: Invalid DNA sequence. Use only A, T, G, C.")
        return

    print("\n--- 🧬 DNA Mutation Analysis Report ---\n")

    substitutions = []
    min_length = min(len(reference), len(mutated))

    # Substitution check
    for i in range(min_length):
        if reference[i] != mutated[i]:
            substitutions.append((i+1, reference[i], mutated[i]))

    # Insertion and deletion count
    insertion_count = max(0, len(mutated) - len(reference))
    deletion_count = max(0, len(reference) - len(mutated))

    total_mutations = len(substitutions) + insertion_count + deletion_count

    mutation_percentage = (total_mutations / len(reference)) * 100

    # Translate sequences
    ref_protein = translate_dna(reference)
    mut_protein = translate_dna(mutated)

    # Print Report
    if substitutions:
        print("Substitutions Found:")
        for pos, r, m in substitutions:
            print(f" Position {pos}: {r} → {m}")
    else:
        print("No Substitutions Found.")

    print(f"\nInsertions: {insertion_count}")
    print(f"Deletions: {deletion_count}")

    print(f"\nTotal Mutations: {total_mutations}")
    print(f"Mutation Percentage: {mutation_percentage:.2f}%")

    print("\nReference Protein :", ref_protein)
    print("Mutated Protein   :", mut_protein)

    if ref_protein == mut_protein:
        print("\n🟢 Amino Acid Level: Silent Mutation")
    else:
        print("\n🔴 Amino Acid Level: Protein Changed (Missense/Nonsense)")

# ----------- Main Program -----------
print("🧬 Smart DNA Mutation Analyzer (Final Version)\n")

ref_seq = input("Enter Reference DNA Sequence: ")
mut_seq = input("Enter Mutated DNA Sequence: ")

detect_mutations(ref_seq, mut_seq)
