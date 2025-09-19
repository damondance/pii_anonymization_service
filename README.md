# PII Anonymization Service

A Python tool to automatically find and anonymize Personally Identifiable Information (PII) and Protected Health Information (PHI) in text, PDF, and XML files.

## Features

- **Multi-Format Support**: Processes `.txt`, `.pdf`, and `.xml` files.
- **Extensible Rules**: Easily configure what to anonymize through a central `config.py` file.
- **Hybrid Approach**: Uses both regular expressions for specific patterns (like emails, SSNs) and Named Entity Recognition (NER) for contextual data (like names, locations).
- **Structured Output**: Creates anonymized versions of files in a separate `output` directory.

## Setup and Installation

### 1. Prerequisites

- Python 3.8+

### 2. Clone the Repository

```sh
git clone <your-repo-url>
cd <your-repo-name>
```

### 3. Install Dependencies

Install the required Python packages using pip:

```sh
pip install -r requirements.txt
```

### 4. Download NLP Model

The script uses a spaCy model for Named Entity Recognition. Download it with the following command:

```sh
python -m spacy download en_core_web_sm
```

## How to Run

1.  Place the files you want to anonymize into the `input/` directory.
2.  Run the main script from the project's root directory:
    ```sh
    python -m anonymizer.main
    ```
3.  The anonymized files will be created in the `output/` directory. All output files are saved as `.txt`.