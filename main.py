import os
from config import INPUT_DIR, OUTPUT_DIR, ANONYMIZATION_RULES
from file_processor import read_file, write_file
from anonymizer import Anonymizer

def main():
    """
    Main function to set up directories and process all files in the input folder.
    """
    print("--- PII Anonymization Service ---")

    # Create directories if they don't exist
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Initialize the anonymizer with the defined rules
    try:
        anonymizer = Anonymizer(ANONYMIZATION_RULES)
    except OSError as e:
        print(f"Error loading spaCy model: {e}")
        print("Please run: python -m spacy download en_core_web_sm")
        return

    # Get a list of files to process
    try:
        files_to_process = [
            f for f in os.listdir(INPUT_DIR) 
            if os.path.isfile(os.path.join(INPUT_DIR, f))
        ]
    except FileNotFoundError:
        print(f"Error: Input directory '{INPUT_DIR}' not found.")
        return

    if not files_to_process:
        print(f"The '{INPUT_DIR}' directory is empty. Please add files to anonymize.")
        print("Supported formats: .txt, .pdf, .xml")
        return

    # Process each file
    for filename in files_to_process:
        input_filepath = os.path.join(INPUT_DIR, filename)
        
        # Generate the output filename
        base, ext = os.path.splitext(filename)
        # All output is saved as .txt for consistency
        output_filename = f"{base}_anonymized.txt"
        output_filepath = os.path.join(OUTPUT_DIR, output_filename)

        print(f"\nProcessing '{filename}'...")

        try:
            # 1. Read content from the file
            content = read_file(input_filepath)

            if not content:
                print(f"Warning: No text could be extracted from '{filename}'. Skipping.")
                continue

            # 2. Anonymize the content
            anonymized_content = anonymizer.anonymize(content)

            # 3. Write the anonymized content to the output file
            write_file(output_filepath, anonymized_content)
            
            print(f"Successfully created anonymized file: '{output_filename}'")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

    print("\n--- Processing Complete ---")


if __name__ == "__main__":
    main()

