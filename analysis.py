import csv
import hashlib
from datetime import datetime


def hash_file(filepath):
    hash_obj = hashlib.new("sha256")

    with open(filepath, "rb") as f:   # "rb" = read bytes
        file_data = f.read()

    hash_obj.update(file_data)
    return hash_obj.hexdigest()


def load_reference(csv_path):
    reference = {}
    try:
        with open(csv_path, "r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                reference[row["sha256"].strip().lower()] = row["label"].strip()
    except FileNotFoundError:
        print("Alert: reference file not found, all files will be UNKNOWN.")
    except KeyError:
        print("Alert: reference file needs the columns sha256,label.")
    except Exception as e:
        print("Alert: problem reading the reference file:", e)
    return reference


def analyse_folder(folder, reference, skip_names):
    results = []

    for path in sorted(folder.glob("*")):
        if path.is_file() and path.suffix != ".py" and path.name not in skip_names:
            try:
                info = path.stat()
                sha = hash_file(path)

                if sha in reference:
                    status = "REFERENCE MATCH"
                else:
                    status = "UNKNOWN"

                results.append({
                    "filename": path.name,
                    "extension": path.suffix,
                    "size": info.st_size,
                    "modified": datetime.fromtimestamp(info.st_mtime),
                    "sha256": sha,
                    "status": status,
                })
            except OSError:
                print("Alert, could not read", path.name)

    return results


def find_duplicates(results):
    groups = {}
    for r in results:
        sha = r["sha256"]
        if sha in groups:
            groups[sha].append(r["filename"])
        else:
            groups[sha] = [r["filename"]]

    duplicates = {}
    for sha in groups:
        if len(groups[sha]) > 1:
            duplicates[sha] = groups[sha]
    return duplicates
