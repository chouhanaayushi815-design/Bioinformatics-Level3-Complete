"""Validate the saved BLAST hit table and create a short interpretation report."""
import csv
from pathlib import Path

def run(input_csv, output_txt):
    with open(input_csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("BLAST hit table is empty")
    required = {"Rank", "Organism", "Query_cover", "Percent_identity", "E_value", "Accession_visible_portion"}
    missing = required - set(rows[0])
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    lines = [
        "BLAST HIT SUMMARY",
        "=================",
        f"Visible hits summarized: {len(rows)}",
        "",
        "Top visible matches:"
    ]
    for row in rows:
        lines.append(
            f'{row["Rank"]}. {row["Organism"]} | query cover {row["Query_cover"]} | '
            f'identity {row["Percent_identity"]} | E-value {row["E_value"]} | '
            f'accession {row["Accession_visible_portion"]}'
        )
    lines += [
        "",
        "Interpretation:",
        "The first displayed hit is the query reference itself (an exact self-match).",
        "The other visible hits show high query coverage and high 16S rRNA identity.",
        "These results support close sequence similarity, but 16S rRNA similarity alone",
        "should not be treated as definitive species identification.",
        "",
        "Data limitation:",
        "Some accession numbers were truncated in the supplied screenshots and are",
        "shown with an ellipsis. Values have not been guessed or expanded."
    ]
    Path(output_txt).parent.mkdir(parents=True, exist_ok=True)
    Path(output_txt).write_text("\\n".join(lines) + "\\n", encoding="utf-8")
    return rows

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input_csv")
    p.add_argument("-o", "--output", default="output/blast_summary.txt")
    a = p.parse_args()
    run(a.input_csv, a.output)
    print(f"BLAST summary saved to {a.output}")
