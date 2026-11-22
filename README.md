# -File-Triage-Hash-Analysis
COMP_H2702_Project
From: A00033348 Alexandru Cojocaru

This a Python tool that checks files in a folder. It records basic file information, creates a SHA-256 hash and checks it against a reference list. It labels files as REFERENCE MATCH or UNKNOWN and finds duplicate files. The results are saved in triage_report.txt.

The tool only reads files. It does not run or upload them.

**The Script is broken into 3 files:**
triage.py: The main program. Asks which folder to check and runs the other two files.
analysis.py: Checks the files, hash_file() creates the file's SHA-256 hash, load_reference() reads the reference CSV, analyse_folder() checks and labels each file, and find_duplicates() finds files with similar contents.
reporting.py: write_report() creates the report, prints the results and saves it as triage_report.txt.

**How to set it up**
You must have Python 3 installed to make sure you have it do python --version
Download the scripts, making sure the files are all in one folder.

There are 6 files: sample_a.txt, sample_b.txt, sample_c.txt, sample_d.bin, sample_e.bin and the file hashes_reference.csv. The script reads each sample, calculates its SHA-256 hash and compares it with the known hashes in hashes_reference.csv to label it REFERENCE MATCH or UNKNOWN. It also groups files with the same hash to find duplicates.

**How to run it:**
Go into the folder you placed the files and go to its terminal and type:
python triage.py
then press Enter. The program will ask which folder to analyse. Press Enter again to analyse the folder for all the samples.
The results are printed on screen and a report is saved as triage_report.txt in the same folder.
