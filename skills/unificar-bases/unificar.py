#!/usr/bin/env python3
"""Unifica exportaciones crudas de csv/ en data/papers.csv (UTF-8)."""

import argparse
import csv
import os
import re


PAPERS_COLS = [
    "Duplicate",
    "Duplicate Reason",
    "DOI",
    "PubMed ID",
    "Title",
    "Year",
    "Authors",
    "Source",
    "Document Type",
    "Language of Original Document",
    "Abstract",
    "Link",
    "Database",
]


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
    m = re.search(r"\d+", str(value))
    return m.group(0) if m else ""


def norm_year(value: str) -> str:
    if not value:
        return ""
    m = re.search(r"(19|20)\d{2}", str(value))
    return m.group(0) if m else ""


def base_row() -> dict:
    row = {c: "" for c in PAPERS_COLS}
    row["Duplicate"] = "0"
    return row


def parse_nbib(path: str, db_name: str) -> list:
    recs, cur = [], {}
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if not line.strip():
                if cur:
                    recs.append(cur)
                    cur = {}
                continue
            m = re.match(r"^([A-Z]{2,4})\s*-\s*(.*)$", line)
            if m:
                tag, val = m.group(1), m.group(2).strip()
                cur.setdefault(tag, []).append(val)
            elif cur:
                last_tag = next(reversed(cur))
                cur[last_tag][-1] += " " + line.strip()
    if cur:
        recs.append(cur)

    out = []
    for e in recs:
        row = base_row()
        doi = ""
        for aid in e.get("AID", []) + e.get("LID", []):
            if "[doi]" in aid.lower():
                doi = norm_doi(re.sub(r"\s*\[doi\]\s*", "", aid, flags=re.I))
                break
        row.update({
            "DOI": doi,
            "PubMed ID": norm_pmid(" ".join(e.get("PMID", []))),
            "Title": " ".join(e.get("TI", [])).strip(),
            "Year": norm_year(" ".join(e.get("DP", []))),
            "Authors": "; ".join(e.get("AU", [])).strip(),
            "Source": " ".join(e.get("JT", [])).strip(),
            "Document Type": "; ".join(e.get("PT", [])).strip(),
            "Language of Original Document": " ".join(e.get("LA", [])).strip(),
            "Abstract": " ".join(e.get("AB", [])).strip(),
            "Link": " ".join(e.get("LID", [])).strip() if db_name == "ERIC" else (
                f"https://pubmed.ncbi.nlm.nih.gov/{norm_pmid(' '.join(e.get('PMID', [])))}/"
                if e.get("PMID") else ""
            ),
            "Database": db_name,
        })
        out.append(row)
    return out


def parse_file(path: str) -> tuple:
    name = os.path.basename(path).lower()
    if name.endswith(".nbib"):
        db = "ERIC" if "eric" in name else "PubMed"
        return db, parse_nbib(path, db)

    if name.endswith(".txt") and "wos" in name:
        out = []
        with open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                doi = norm_doi(r.get("DI", ""))
                row = base_row()
                row.update({
                    "DOI": doi,
                    "PubMed ID": norm_pmid(r.get("PM", "")),
                    "Title": (r.get("TI") or "").strip(),
                    "Year": norm_year(r.get("PY", "")),
                    "Authors": (r.get("AU") or "").strip(),
                    "Source": (r.get("SO") or "").strip(),
                    "Document Type": (r.get("DT") or "").strip(),
                    "Language of Original Document": (r.get("LA") or "").strip(),
                    "Abstract": (r.get("AB") or "").strip(),
                    "Link": f"https://doi.org/{doi}" if doi else "",
                    "Database": "WoS",
                })
                out.append(row)
        return "WoS", out

    if not name.endswith(".csv"):
        return None, []

    with open(path, "r", encoding="utf-8-sig", errors="replace", newline="") as f:
        reader = csv.DictReader(f)
        cols = set(reader.fieldnames or [])
        rows = list(reader)

    out = []
    if "PMID" in cols and "Publication Year" in cols:
        db = "PubMed"
        for r in rows:
            pmid = norm_pmid(r.get("PMID", ""))
            row = base_row()
            row.update({
                "DOI": norm_doi(r.get("DOI", "")),
                "PubMed ID": pmid,
                "Title": (r.get("Title") or "").strip(),
                "Year": norm_year(r.get("Publication Year", "")),
                "Authors": (r.get("Authors") or "").strip(),
                "Source": (r.get("Journal/Book") or "").strip(),
                "Link": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
                "Database": db,
            })
            out.append(row)
    elif "GSRank" in cols or "ArticleURL" in cols:
        db = "Google Scholar"
        for r in rows:
            row = base_row()
            row.update({
                "DOI": norm_doi(r.get("DOI", "")),
                "Title": (r.get("Title") or "").strip(),
                "Year": norm_year(r.get("Year", "")),
                "Authors": (r.get("Authors") or "").strip(),
                "Source": (r.get("Source") or "").strip(),
                "Document Type": (r.get("Type") or "").strip(),
                "Abstract": (r.get("Abstract") or "").strip(),
                "Link": (r.get("ArticleURL") or r.get("FullTextURL") or "").strip(),
                "Database": db,
            })
            out.append(row)
    elif "Source title" in cols or "Author full names" in cols or "scopus" in name:
        db = "Scopus"
        for r in rows:
            row = base_row()
            row.update({
                "DOI": norm_doi(r.get("DOI", "")),
                "PubMed ID": norm_pmid(r.get("PubMed ID", "")),
                "Title": (r.get("Title") or "").strip(),
                "Year": norm_year(r.get("Year", "")),
                "Authors": (r.get("Authors") or "").strip(),
                "Source": (r.get("Source title") or "").strip(),
                "Document Type": (r.get("Document Type") or "").strip(),
                "Language of Original Document": (r.get("Language of Original Document") or "").strip(),
                "Abstract": (r.get("Abstract") or "").strip(),
                "Link": (r.get("Link") or "").strip(),
                "Database": db,
            })
            out.append(row)
    else:
        db = os.path.splitext(os.path.basename(path))[0]
        for r in rows:
            row = base_row()
            row.update({
                "DOI": norm_doi(r.get("DOI", "")),
                "PubMed ID": norm_pmid(r.get("PubMed ID", r.get("PMID", ""))),
                "Title": (r.get("Title") or "").strip(),
                "Year": norm_year(r.get("Year", "")),
                "Authors": (r.get("Authors") or "").strip(),
                "Source": (r.get("Source") or r.get("Journal") or "").strip(),
                "Document Type": (r.get("Document Type") or r.get("Type") or "").strip(),
                "Language of Original Document": (r.get("Language") or r.get("Language of Original Document") or "").strip(),
                "Abstract": (r.get("Abstract") or "").strip(),
                "Link": (r.get("Link") or r.get("URL") or "").strip(),
                "Database": db,
            })
            out.append(row)
    return db, out


def main() -> None:
    parser = argparse.ArgumentParser(description="Unifica exportaciones crudas de csv/ en data/papers.csv")
    parser.add_argument("--input-dir", default="csv", help="Carpeta con archivos crudos")
    parser.add_argument("--output", default="data/papers.csv", help="Ruta de salida para papers.csv")
    args = parser.parse_args()

    os.makedirs(args.input_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)

    all_rows = []
    counts = {}
    for entry in sorted(os.listdir(args.input_dir)):
        full = os.path.join(args.input_dir, entry)
        if not os.path.isfile(full):
            continue
        db, parsed = parse_file(full)
        if db and parsed:
            counts[db] = counts.get(db, 0) + len(parsed)
            all_rows.extend(parsed)
            print(f"Importado {entry:20s} → {db:15s}: {len(parsed):4d}")

    with open(args.output, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=PAPERS_COLS)
        writer.writeheader()
        writer.writerows(all_rows)

    print(f"\nTotal unificado en {args.output}: {len(all_rows)}")
    for field in ["DOI", "Year", "Authors", "Source", "Document Type", "Language of Original Document", "Abstract", "Link"]:
        missing = sum(1 for r in all_rows if not r.get(field))
        print(f"  Sin {field:30s}: {missing:4d}")


if __name__ == "__main__":
    main()
