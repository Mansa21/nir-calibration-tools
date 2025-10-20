
---

# 2 — Example script: `compare_spectra_structure.py`

Copy this into the repo root as a minimal illustrative tool. It focuses on filenames and structure (no spectra content).

```python
#!/usr/bin/env python3
"""
compare_spectra_structure.py
Simple folder structure comparator for reference vs measured datasets.

Usage:
    python compare_spectra_structure.py --ref /path/to/reference --meas /path/to/measured --out report.csv
"""

import argparse
import os
import csv

def collect_files(root):
    files = {}
    for dirpath, _, filenames in os.walk(root):
        for f in filenames:
            rel = os.path.relpath(os.path.join(dirpath, f), root)
            # Normalize simple things: lowercase and replace spaces with _
            norm = rel.strip().lower().replace(' ', '_')
            files[norm] = rel
    return files

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--ref', required=True, help='Reference folder root')
    p.add_argument('--meas', required=True, help='Measured folder root')
    p.add_argument('--out', required=True, help='CSV output path')
    args = p.parse_args()

    ref_files = collect_files(args.ref)
    meas_files = collect_files(args.meas)

    only_in_ref = sorted([ref_files[k] for k in set(ref_files) - set(meas_files)])
    only_in_meas = sorted([meas_files[k] for k in set(meas_files) - set(ref_files)])

    with open(args.out, 'w', newline='', encoding='utf-8') as fh:
        writer = csv.writer(fh)
        writer.writerow(['status','path'])
        for pth in only_in_ref:
            writer.writerow(['missing_in_measured', pth])
        for pth in only_in_meas:
            writer.writerow(['extra_in_measured', pth])

    print(f"Report written to {args.out}. Missing: {len(only_in_ref)}, Extra: {len(only_in_meas)}")

if __name__ == '__main__':
    main()
