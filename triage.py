from pathlib import Path

from analysis import load_reference, analyse_folder, find_dups
from reporting import report

REFERENCE_FILE = "hashes_reference.csv"
REPORT_FILE = "triage_report.txt"


def main():
    folder_text = input("Folder to analyse: ")
    if folder_text.strip() == "":
        folder_text = "."
    folder = Path(folder_text.strip())

    if not folder.is_dir():
        print("Error: folder not found:", folder)
    else:
        reference = load_reference(REFERENCE_FILE)
        skip_names = [REFERENCE_FILE, "README.txt", REPORT_FILE]
        results = analyse_folder(folder, reference, skip_names)

        if len(results) == 0:
            print("No files found to analyse.")
        else:
            duplicates = find_dups(results)
            report(results, duplicates, REPORT_FILE)


if __name__ == "__main__":
    main()
