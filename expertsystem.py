class Dendral:
    def __init__(self):
        self.knowledge_base = {}  # stores known masses and structures

    def add_knowledge(self, mass, structure):
        self.knowledge_base[mass] = structure  # add knowledge to the base

    def analyze_mass_spectrum(self, mass_spectrum):
        possible_structures = []
        for mass in mass_spectrum:
            if mass in self.knowledge_base:
                possible_structures.append(self.knowledge_base[mass])
        return possible_structures

    def generate_candidates(self, molecular_weight):
        candidates = []
        return candidates

    def test_candidates(self, candidates):
        valid_structures = []
        for candidate in candidates:
            if self.is_valid_structure(candidate):
                valid_structures.append(candidate)
        return valid_structures

    def is_valid_structure(self, candidate):
        return True


# Create the DENDRAL system
dendral_system = Dendral()

# Add multiple known masses and their structures
dendral_system.add_knowledge(18, "H2O")       # Water
dendral_system.add_knowledge(44, "CO2")       # Carbon Dioxide
dendral_system.add_knowledge(28, "N2")        # Nitrogen gas
dendral_system.add_knowledge(32, "O2")        # Oxygen gas

# Example input mass spectrum
mass_spectrum = [18, 28, 32, 44]

# Analyze the spectrum
results = dendral_system.analyze_mass_spectrum(mass_spectrum)

# Display results
print("Possible structures:", results)
