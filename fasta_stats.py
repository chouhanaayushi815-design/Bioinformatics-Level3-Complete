"""Parse nucleotide FASTA and calculate sequence length, GC content and base counts."""
import csv
from collections import Counter
from pathlib import Path

VALID = set("ACGTUNRYSWKMBDHV")

def read_fasta(path):
    records, header, chunks = [], None, []
    with open(path, encoding="utf-8") as handle:
        for line_no, raw in enumerate(handle, 1):
            line = raw.strip()
            if not line or line.startswith(";"):
                continue
            if line.startswith(">"):
                if header is not None:
                    seq = "".join(chunks).upper()
                    if not seq:
                        raise ValueError(f"Empty sequence for {header}")
                    records.append((header, seq))
                header = line[1:].strip()
                if not header:
                    raise ValueError(f"Empty FASTA header at line {line_no}")
                chunks = []
            else:
                if header is None:
                    raise ValueError(f"Sequence before first FASTA header at line {line_no}")
                chunks.append("".join(line.split()))
    if header is not None:
        seq = "".join(chunks).upper()
        if not seq:
            raise ValueError(f"Empty sequence for {header}")
        records.append((header, seq))
    if not records:
        raise ValueError("No FASTA records found")
    return records

def analyse(header, seq):
    invalid = sorted(set(seq) - VALID)
    if invalid:
        raise ValueError(f"Unsupported characters in {header}: {', '.join(invalid)}")
    c = Counter(seq)
    unambiguous = sum(c[b] for b in "ACGTU")
    gc = c["G"] + c["C"]
    gc_pct = (100 * gc / unambiguous) if unambiguous else 0.0
    return {
        "Sequence_ID": header, "Length_nt": len(seq),
        "GC_Content_percent": round(gc_pct, 2),
        **{f"{b}_Count": c[b] for b in "ACGTUN"},
        "Ambiguous_count": len(seq) - unambiguous
    }

def run(input_path, output_path):
    rows = [analyse(h, s) for h, s in read_fasta(input_path)]
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input_fasta")
    p.add_argument("-o", "--output", default="output/sequence_stats.csv")
    a = p.parse_args()
    result = run(a.input_fasta, a.output)
    print(f"Analysed {len(result)} FASTA record(s); saved {a.output}")
