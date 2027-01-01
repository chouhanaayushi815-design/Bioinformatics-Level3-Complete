#!/usr/bin/env python3
"""Run the complete reproducible FASTA + saved-BLAST-results pipeline."""
from pathlib import Path
import csv
import json
from scripts.fasta_stats import run as run_fasta
from scripts.blast_summary import run as run_blast

# All user-editable paths/settings are kept together here.
ROOT = Path(__file__).resolve().parent
INPUT_FASTA = ROOT / "input" / "query_sequence.fasta"
BLAST_HITS_CSV = ROOT / "input" / "blast_hits.csv"
BLAST_METADATA_JSON = ROOT / "input" / "blast_search_metadata.json"
OUTPUT_DIR = ROOT / "output"
SEQUENCE_STATS = OUTPUT_DIR / "sequence_stats.csv"
BLAST_SUMMARY = OUTPUT_DIR / "blast_summary.txt"
FINAL_REPORT = OUTPUT_DIR / "pipeline_report.md"

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Step 1: parse FASTA and calculate sequence statistics.
    rows = run_fasta(INPUT_FASTA, SEQUENCE_STATS)

    # Step 2: validate saved BLAST hits and create an interpretation summary.
    hits = run_blast(BLAST_HITS_CSV, BLAST_SUMMARY)

    # Step 3: combine the intermediate outputs into a final report.
    metadata = json.loads(BLAST_METADATA_JSON.read_text(encoding="utf-8"))
    report = [
        "# Integrated Bioinformatics Pipeline Report", "",
        "## Step 1 — FASTA sequence statistics", "",
        f"- FASTA records analysed: {len(rows)}",
        f"- Query sequence length: {rows[0]['Length_nt']} nt",
        f"- GC content: {rows[0]['GC_Content_percent']}%",
        f"- Ambiguous bases: {rows[0]['Ambiguous_count']}", "",
        f"Detailed table: `{SEQUENCE_STATS.relative_to(ROOT)}`", "",
        "## Step 2 — BLAST hit interpretation", "",
        f"- Program: {metadata['program']}",
        f"- Query accession: {metadata['query_accession']}",
        f"- Database: {metadata['database']}",
        f"- BLAST RID: {metadata['RID']}",
        f"- Visible hits summarized: {len(hits)}", "",
        f"Detailed summary: `{BLAST_SUMMARY.relative_to(ROOT)}`", "",
        "## Overall interpretation", "",
        "The FASTA input is the saved 1450-nt 16S rRNA query record. "
        "The saved BLAST table contains the top five visible hits transcribed from the "
        "provided screenshots. The exact self-match is expected; other close matches "
        "indicate strong sequence similarity. Species identification should consider "
        "additional evidence, not 16S similarity alone.", "",
        "## Reproducibility and data notes", "",
        "- Run from a clean checkout using `python run_pipeline.py`.",
        "- Intermediate CSV and text outputs are retained in the `output/` folder.",
        "- The BLAST hit table is a saved result snapshot; this script does not submit a "
        "new live BLAST search.",
        "- Truncated accession numbers remain marked with an ellipsis and are not guessed.",
        "- FASTA GC content excludes ambiguous symbols from its denominator."
    ]
    FINAL_REPORT.write_text("\\n".join(report) + "\\n", encoding="utf-8")
    print("Pipeline completed successfully.")
    print(f"Outputs: {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
