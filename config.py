# --- DIRECTORY CONFIGURATION ---
INPUT_DIR = 'input'
OUTPUT_DIR = 'output'

# --- ANONYMIZATION RULES ---
# This dictionary defines the rules for finding PII.
# - 'regex': Uses regular expressions for specific patterns.
# - 'ner': Uses spaCy's Named Entity Recognition for broader categories.

ANONYMIZATION_RULES = {
    # Regex for precise patterns
    "regex": {
        "EMAIL": r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        "PHONE": r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
        "SSN": r'\d{3}-\d{2}-\d{4}',
        "CREDIT_CARD": r'\b(?:\d[ -]*?){13,16}\b',
        # A simple example for a Medical Record Number (MRN)
        "MRN": r'\bMRN\s*:\s*\d{6,}\b'
    },
    # NER for contextual data (names, places, dates)
    "ner": {
        "PERSON": "PERSON",       # People's names
        "GPE": "LOCATION",        # Geopolitical entities (cities, states)
        "LOC": "LOCATION",        # Non-GPE locations
        "DATE": "DATE",           # Dates
        "ORG": "ORGANIZATION"     # Companies, agencies, etc.
    }
}

