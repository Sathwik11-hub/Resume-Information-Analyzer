import argparse
import json
from pathlib import Path

from extractor import extract_resume_data
from utils import extract_text_from_file_path


def run() -> None:
    parser = argparse.ArgumentParser(description="Extract structured information from a resume file.")
    parser.add_argument(
        "--input-file",
        type=str,
        required=True,
        help="Path to a resume file (.txt, .pdf, .docx).",
    )
    args = parser.parse_args()

    input_path = Path(args.input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    resume_text = extract_text_from_file_path(str(input_path))
    if not resume_text:
        raise ValueError("Could not extract readable text from the provided file.")

    result = extract_resume_data(resume_text)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
