def write_report(results, duplicates, report_file):
    matches = 0
    for r in results:
        if r["status"] == "REFERENCE MATCH":
            matches = matches + 1

    lines = []
    lines.append("File triage report")
    lines.append(f"Files analysed    : {len(results)}")
    lines.append(f"Reference matches : {matches}")
    lines.append(f"Unknown           : {len(results) - matches}")
    lines.append(f"Duplicate groups  : {len(duplicates)}")
    lines.append("")

    for r in results:
        lines.append(f"{r['filename']} ({r['extension']}, {r['size']} bytes)")
        lines.append(f"  Modified : {r['modified']}")
        lines.append(f"  SHA-256  : {r['sha256']}")
        lines.append(f"  Status   : {r['status']}")
        lines.append("")

    lines.append("DUPLICATES (same contents, possibly different names)")
    if len(duplicates) == 0:
        lines.append("  None found.")
    else:
        for sha in duplicates:
            lines.append(f"  {duplicates[sha]}")
    lines.append("")
    lines.append("NOTE: A matching hash confirms that the content is an exact match to a known sample.")
    lines.append("It cannot determine what a file does, and an UNKNOWN status does not confirm that it is harmless.")

    for line in lines:
        print(line)

    try:
        with open(report_file, "w") as f:
            for line in lines:
                f.write(line + "\n")
        print("Report saved to", report_file)
    except OSError:
        print("Could not save the report file.")
