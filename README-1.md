# Integrated Bioinformatics Pipeline — Level 3

This repository combines the earlier FASTA sequence-analysis work and the
sequence-database-search interpretation work into one reproducible pipeline.

## What it does
1. Reads a nucleotide FASTA file.
2. Calculates sequence length, GC content, and nucleotide counts.
3. Validates and summarizes a saved BLAST top-hit table.
4. Combines both intermediate results into a final Markdown report.

## Project structure
```text
Bioinformatics_Level3_Complete/
├── input/
│   ├── query_sequence.fasta
│   ├── blast_hits.csv
│   └── blast_search_metadata.json
├── scripts/
│   ├── __init__.py
│   ├── fasta_stats.py
│   └── blast_summary.py
├── output/
│   ├── sequence_stats.csv
│   ├── blast_summary.txt
│   └── pipeline_report.md
├── docs/
│   ├── previous_task_1_fasta_analysis.md
│   └── previous_task_2_blast_interpretation.md
├── run_pipeline.py
└── README.md
```

## Requirements
- Python 3.8 or newer
- Python standard library only; no third-party packages

## Run the whole pipeline
Open a terminal in this folder and run:

```bash
python run_pipeline.py
```

The pipeline creates/refreshes the intermediate files in `output/` and keeps
them for inspection. All editable file paths are grouped at the top of
`run_pipeline.py`.

## Run individual earlier tasks
FASTA analysis:
```bash
python scripts/fasta_stats.py input/query_sequence.fasta -o output/sequence_stats.csv
```

BLAST table interpretation:
```bash
python scripts/blast_summary.py input/blast_hits.csv -o output/blast_summary.txt
```

## Data provenance and limitations
- Query accession: `NR_024570.1`, *Escherichia coli* strain U 5/41 16S rRNA.
- The included FASTA is the 600-nt query fragment previously prepared for the
  database-search task, not the full 1450-bp reference record.
- The BLAST top-five table is transcribed from the supplied results screenshots.
  Some accessions are visibly truncated and kept with an ellipsis.
- The script does **not** run a new live BLAST search. It reproducibly analyses
  the saved result table. To refresh BLAST results, run NCBI BLAST separately,
  then update `input/blast_hits.csv` and the metadata file with actual values.
- The previous FASTA exercise also had a separate 239-bp *E. coli* K-12
  genomic-segment example. Its original raw sequence was not present in the
  available saved files, so this combined pipeline uses the preserved 600-nt
  16S query fragment instead. Do not label it as that 239-bp segment.

## References
- NCBI RefSeq query record: https://www.ncbi.nlm.nih.gov/nuccore/NR_024570.1
- NCBI BLAST: https://blast.ncbi.nlm.nih.gov/Blast.cgi
