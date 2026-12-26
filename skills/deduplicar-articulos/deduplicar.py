#!/usr/bin/env python3
"""Detecta y marca duplicados en data/papers.csv y genera data/selected.csv."""

import argparse
import csv
import os
import re
from collections import Counter
from difflib import SequenceMatcher


def norm_doi(value: str) -> str:
    if not value:
        return ""
    s = value.strip().lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    return s.strip().rstrip(".")


def norm_pmid(value: str) -> str:
    if not value:
        return ""
    match = re.search(r"\d+", str(value))
    return match.group(0) if match else ""


def norm_title(value: str) -> str:
    if not value:
        return ""
    s = value.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_year(value: str):
    if not value:
        return None
    match = re.search(r"(19|20)\d{2}", str(value))
    return int(match.group(0)) if match else None


def deduplicate(papers_path: str, selected_path: str, fuzzy_threshold: float = 0.88, dry_run: bool = False) -> None:
    with open(papers_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    if "Duplicate" not in fieldnames:
        fieldnames.insert(0, "Duplicate")
    if "Duplicate Reason" not in fieldnames:
        idx = fieldnames.index("Duplicate") + 1
        fieldnames.insert(idx, "Duplicate Reason")

    seen_doi = {}
    seen_pmid = {}
    seen_title = {}
    reason_counts = Counter()

    for i, rec in enumerate(rows):
        dup = 0
        reason = ""
        d = norm_doi(rec.get("DOI", ""))
        p = norm_pmid(rec.get("PubMed ID", ""))
        nt = norm_title(rec.get("Title", ""))
        yr = norm_year(rec.get("Year", ""))

        if d and d in seen_doi:
            dup, reason = 1, "DOI"
        elif p and p in seen_pmid:
            dup, reason = 1, "PMID"
        elif nt and nt in seen_title:
            for prev_yr in seen_title[nt]:
                if yr is None or prev_yr is None or abs(yr - prev_yr) <= 1:
                    dup, reason = 1, "Title"
                    break

        rec["Duplicate"] = str(dup)
        rec["Duplicate Reason"] = reason
        if dup:
            reason_counts[reason] += 1
        else:
            if d:
                seen_doi[d] = i
            if p:
                seen_pmid[p] = i
            if nt:
                seen_title.setdefault(nt, []).append(yr)

    uniques = [
        (r, norm_title(r.get("Title", "")))
        for r in rows
        if r["Duplicate"] == "0" and norm_title(r.get("Title", ""))
    ]

    fuzzy = []
    for a in range(len(uniques)):
        ra, ta = uniques[a]
        if len(ta) < 25:
            continue
        for b in range(a + 1, len(uniques)):
            rb, tb = uniques[b]
            if len(tb) < 25 or abs(len(ta) - len(tb)) > 15 or ta[:8] != tb[:8]:
                continue
            ratio = SequenceMatcher(None, ta, tb).ratio()
            if ratio >= fuzzy_threshold:
                fuzzy.append((ratio, ra, rb))

    total_dup = sum(reason_counts.values())
    print(f"Total registros : {len(rows)}")
    print(f"  Dup por DOI   : {reason_counts['DOI']}")
    print(f"  Dup por PMID  : {reason_counts['PMID']}")
    print(f"  Dup por Title : {reason_counts['Title']}")
    print(f"Total duplicados: {total_dup}")
    print(f"Únicos (Select) : {len(rows) - total_dup}")
    print(f"Casos dudosos   : {len(fuzzy)} (umbral >= {fuzzy_threshold})")

    for ratio, ra, rb in fuzzy[:20]:
        print(
            f"  [{ratio:.2f}] ({ra.get('Database','')}, {ra.get('Year','')}) "
            f"{ra.get('Title','')[:60]} <==> "
            f"({rb.get('Database','')}, {rb.get('Year','')}) {rb.get('Title','')[:60]}"
        )

    if dry_run:
        print("\n[dry-run] No se modificó ningún archivo.")
        return

    with open(papers_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    sel_prefix = ["#", "Accepted based on title and abstract", "Recovery", "Reason for rejection"]
    sel_cols = sel_prefix + [c for c in fieldnames if c not in sel_prefix]
    os.makedirs(os.path.dirname(os.path.abspath(selected_path)), exist_ok=True)
    with open(selected_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=sel_cols, extrasaction="ignore")
        writer.writeheader()
        n = 0
        for r in rows:
            if r["Duplicate"] == "0":
                n += 1
                out_row = {
                    "#": n,
                    "Accepted based on title and abstract": "",
                    "Recovery": "",
                    "Reason for rejection": "",
                }
                out_row.update(r)
                writer.writerow(out_row)

    print(f"\nGuardado: {papers_path} y {selected_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Deduplica data/papers.csv y genera data/selected.csv")
    parser.add_argument("--papers", default="data/papers.csv", help="Ruta a papers.csv")
    parser.add_argument("--selected", default="data/selected.csv", help="Ruta de salida para selected.csv")
    parser.add_argument("--threshold", type=float, default=0.88, help="Umbral de similitud para casos dudosos")
    parser.add_argument("--dry-run", action="store_true", help="Solo mostrar conteos sin sobrescribir archivos")
    args = parser.parse_args()
    deduplicate(args.papers, args.selected, fuzzy_threshold=args.threshold, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
