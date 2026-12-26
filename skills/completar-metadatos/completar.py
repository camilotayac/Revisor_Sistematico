#!/usr/bin/env python3
"""Completa metadatos faltantes en data/papers.csv (cruce interno + APIs públicas opcionales)."""

import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

META_FIELDS = [
    "DOI",
    "PubMed ID",
    "Year",
    "Authors",
    "Source",
    "Document Type",
    "Language of Original Document",
    "Abstract",
    "Link",
]

UA = "RevisorSistematico/1.0 (https://github.com/camilotayac/Revisor_Sistematico)"
LANG3 = {
    "eng": "English", "spa": "Spanish", "por": "Portuguese", "fre": "French",
    "ger": "German", "chi": "Chinese", "jpn": "Japanese", "kor": "Korean",
    "tur": "Turkish", "ita": "Italian", "rus": "Russian",
}
LANG2 = {
    "en": "English", "es": "Spanish", "pt": "Portuguese", "fr": "French",
    "de": "German", "zh": "Chinese", "ja": "Japanese", "ko": "Korean",
    "tr": "Turkish", "it": "Italian", "ru": "Russian", "id": "Indonesian",
    "ar": "Arabic", "fa": "Persian", "nl": "Dutch", "pl": "Polish", "sv": "Swedish",
}


def norm_title(value: str) -> str:
    if not value:
        return ""
    s = value.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def reconstruct_abstract(inv_idx) -> str:
    if not inv_idx or not isinstance(inv_idx, dict):
        return ""
    pos_word = [(pos, word) for word, positions in inv_idx.items() for pos in positions]
    pos_word.sort(key=lambda x: x[0])
    return " ".join(w for _, w in pos_word).strip()


def count_missing(rows: list) -> dict:
    return {k: sum(1 for r in rows if not r.get(k)) for k in META_FIELDS}


def internal_cross_match(rows: list) -> Counter:
    by_doi, by_pmid, by_title = {}, {}, {}
    for i, r in enumerate(rows):
        d = (r.get("DOI") or "").strip().lower()
        p = (r.get("PubMed ID") or "").strip()
        nt = norm_title(r.get("Title", ""))
        if d:
            by_doi.setdefault(d, []).append(i)
        if p:
            by_pmid.setdefault(p, []).append(i)
        if nt:
            by_title.setdefault(nt, []).append(i)

    filled = Counter()
    for i, r in enumerate(rows):
        matches = set()
        d = (r.get("DOI") or "").strip().lower()
        p = (r.get("PubMed ID") or "").strip()
        nt = norm_title(r.get("Title", ""))
        if d:
            matches.update(by_doi.get(d, []))
        if p:
            matches.update(by_pmid.get(p, []))
        if nt:
            matches.update(by_title.get(nt, []))
        matches.discard(i)
        if not matches:
            continue
        for k in META_FIELDS:
            if not r.get(k):
                candidates = [rows[m][k] for m in matches if rows[m].get(k)]
                if candidates:
                    r[k] = max(candidates, key=len) if k == "Abstract" else candidates[0]
                    filled[k] += 1
    return filled


def fill_from_pubmed(rows: list) -> Counter:
    pmids = sorted({
        r["PubMed ID"].strip()
        for r in rows
        if r.get("PubMed ID", "").strip()
        and (not r.get("Abstract") or not r.get("Language of Original Document") or not r.get("DOI") or not r.get("Source"))
    })
    if not pmids:
        return Counter()
    pubmed_data = {}
    for i in range(0, len(pmids), 50):
        batch = pmids[i : i + 50]
        url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id={','.join(batch)}&retmode=xml"
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            root = ET.fromstring(resp.read())
        for art in root.findall(".//PubmedArticle"):
            pmid_el = art.find(".//PMID")
            if pmid_el is None or not pmid_el.text:
                continue
            pid = pmid_el.text.strip()
            abs_parts = ["".join(a.itertext()).strip() for a in art.findall(".//Abstract/AbstractText")]
            lang_el = art.find(".//Language")
            lang = LANG3.get((lang_el.text or "").strip().lower(), (lang_el.text or "").strip()) if lang_el is not None else ""
            doi = ""
            for aid in art.findall(".//ArticleIdList/ArticleId"):
                if aid.get("IdType") == "doi" and aid.text:
                    doi = aid.text.strip().lower()
                    break
            j_el = art.find(".//Journal/Title")
            pt_els = [p.text.strip() for p in art.findall(".//PublicationTypeList/PublicationType") if p.text]
            pubmed_data[pid] = {
                "Abstract": " ".join(p for p in abs_parts if p),
                "Language of Original Document": lang,
                "DOI": doi,
                "Source": j_el.text.strip() if j_el is not None and j_el.text else "",
                "Document Type": "; ".join(pt_els[:2]),
            }
        time.sleep(0.35)

    filled = Counter()
    for r in rows:
        info = pubmed_data.get(r.get("PubMed ID", "").strip())
        if not info:
            continue
        for k, v in info.items():
            if not r.get(k) and v:
                r[k] = v
                filled[k] += 1
    return filled


def fill_from_openalex(rows: list) -> Counter:
    dois = sorted({
        r["DOI"].strip().lower()
        for r in rows
        if r.get("DOI", "").strip()
        and (not r.get("Abstract") or not r.get("Language of Original Document") or not r.get("Document Type") or not r.get("Source") or not r.get("Year"))
    })
    if not dois:
        return Counter()
    oa_data = {}
    for i in range(0, len(dois), 40):
        batch = dois[i : i + 40]
        params = urllib.parse.urlencode({
            "filter": "doi:" + "|".join(batch),
            "per-page": 50,
            "select": "doi,publication_year,language,type,primary_location,abstract_inverted_index",
        })
        req = urllib.request.Request(f"https://api.openalex.org/works?{params}", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for w in data.get("results", []):
            d = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", (w.get("doi") or "").lower()).strip()
            if not d:
                continue
            loc = w.get("primary_location") or {}
            src = (loc.get("source") or {}).get("display_name") or ""
            oa_data[d] = {
                "Abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
                "Language of Original Document": LANG2.get((w.get("language") or "").lower(), (w.get("language") or "")),
                "Document Type": (w.get("type") or "").replace("-", " ").title(),
                "Source": src,
                "Year": str(w.get("publication_year") or ""),
                "Link": f"https://doi.org/{d}",
            }
        time.sleep(0.25)

    filled = Counter()
    for r in rows:
        info = oa_data.get(r.get("DOI", "").strip().lower())
        if not info:
            continue
        for k, v in info.items():
            if not r.get(k) and v:
                r[k] = v
                filled[k] += 1
    return filled


def main() -> None:
    parser = argparse.ArgumentParser(description="Completa metadatos faltantes en data/papers.csv")
    parser.add_argument("--papers", default="data/papers.csv", help="Ruta a papers.csv")
    parser.add_argument("--apis", action="store_true", help="Consultar también APIs públicas (PubMed y OpenAlex)")
    args = parser.parse_args()

    with open(args.papers, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    before = count_missing(rows)
    f_int = internal_cross_match(rows)
    print("Cruce interno completado:", dict(f_int))

    if args.apis:
        f_pm = fill_from_pubmed(rows)
        print("PubMed E-utilities completado:", dict(f_pm))
        f_oa = fill_from_openalex(rows)
        print("OpenAlex completado:", dict(f_oa))

    after = count_missing(rows)
    print("\nFaltantes (antes → después):")
    for k in META_FIELDS:
        print(f"  {k:30s}: {before[k]:4d} → {after[k]:4d}")

    with open(args.papers, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nGuardado: {args.papers}")


if __name__ == "__main__":
    main()
