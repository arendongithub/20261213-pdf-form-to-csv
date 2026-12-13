import csv
import os
from pathlib import Path

from PyPDF2 import PdfReader


def get_timestamp():
    from datetime import datetime
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def pdf2csv_with_pypdf2(filepath, output_file):
    #***
    #Use PyPDF2 to extract form fields from a fillable PDF and write them to a CSV file
    #***
    reader = PdfReader(filepath)
    fields = reader.get_form_text_fields() # extract the form fields from the fillable PDF
    name = "" # placeholder for the Name field
    date = "" # placeholder for the Date field
    
    output_exists = os.path.exists(output_file)  # Check if the output file already exists
    with open(output_file, "a", newline="") as f:
        writer = csv.writer(f)
        if not output_exists:
            writer.writerow(["Name", "Date", "Elective component"])  # Write header row if the file doesn't exist
        for fieldname, fieldvalue in fields.items():
            if fieldname == "Name": # Fieldname in the pdf document
                name = fieldvalue
            elif fieldname == "Name 1": # Fieldname in the pdf document
                date = fieldvalue
            elif fieldname.startswith("Elective components") and fieldvalue is not None and len(fieldvalue) > 3:
                writer.writerow([name, date, fieldvalue])
    
if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parent.parent
    data_dir = project_dir / "data"
    output_dir = project_dir / "out"

    if not data_dir.is_dir():
        raise FileNotFoundError(f"Input directory not found: {data_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{get_timestamp()}-output.csv"
    for root, _, files in data_dir.walk():
        for filename in files:
            if Path(filename).suffix.lower() == ".pdf":
                pdf2csv_with_pypdf2(root / filename, output_file)