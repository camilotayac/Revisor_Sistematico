#!/usr/bin/env python3
"""Asigna IDs numéricos a artículos aceptados, crea PDF/, valida concordancia y lista faltantes."""

import argparse
import csv
import json
import os
import re
import subprocess
import time
import urllib.parse
import urllib.request

UA = "RevisorSistematico/1.0 (https://github.com/camilotayac/Revisor_Sistematico)"
EXTRA_COLS = ["ID", "PDF_File", "PDF_Validation", "PDF_Note"]


def norm_text(value: str) -> str:
    if not value:
        return ""
    s = value.lower()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_doi(value: str) -> str:
    if not value:
        return ""
    s = value.strip().lower()
    s = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", s)
    s = re.sub(r"^doi:\s*", "", s)
    return s.strip().rstrip(".")


def extract_pdf_text(pdf_path: str, max_pages: int = 2) -> str:
    """Extrae texto de las primeras páginas usando pdftotext, pypdf o fitz si están disponibles."""
    try:
        res = subprocess.run(
            ["pdftotext", "-f", "1", "-l", str(max_pages), pdf_path, "-"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout
    except (FileNotFoundError, subprocess.SubprocessError):
        pass

    try:
        from pypdf import PdfReader
        reader = PdfReader(pdf_path)
        return "\n".join((reader.pages[i].extract_text() or "") for i in range(min(max_pages, len(reader.pages))))
    except Exception:
        pass

    try:
        import fitz
        doc = fitz.open(pdf_path)
        return "\n".join(doc[i].get_text() for i in range(min(max_pages, len(doc))))
    except Exception:
        pass

    return ""


def init_accepted(selected_path: str, output_path: str, pdf_dir: str) -> None:
    os.makedirs(pdf_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    with open(selected_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        sel_cols = list(reader.fieldnames or [])
        sel_rows = list(reader)

    accepted = [
        r for r in sel_rows
        if (r.get("Accepted based on title and abstract") or "").strip().lower() == "yes"
    ]

    # Preservar IDs y estados previos si output_path ya existe
    existing_by_num = {}
    max_id = 0
    if os.path.exists(output_path):
        with open(output_path, "r", encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                rid = r.get("ID", "").strip()
                if rid.isdigit():
                    max_id = max(max_id, int(rid))
                key = (r.get("#") or "").strip()
                if key:
                    existing_by_num[key] = r

    out_cols = EXTRA_COLS + [c for c in sel_cols if c not in EXTRA_COLS]
    out_rows = []
    for r in accepted:
        key = (r.get("#") or "").strip()
        prev = existing_by_num.get(key)
        if prev and prev.get("ID", "").strip().isdigit():
            rid = prev["ID"].strip()
            pdf_file = prev.get("PDF_File") or f"{rid}.pdf"
            pdf_val = prev.get("PDF_Validation") or ""
            pdf_note = prev.get("PDF_Note") or ""
            recovery = r.get("Recovery") or prev.get("Recovery") or ""
        else:
            max_id += 1
            rid = str(max_id)
            pdf_file = f"{rid}.pdf"
            pdf_val = ""
            pdf_note = ""
            recovery = r.get("Recovery") or ""

        row = dict(r)
        row.update({
            "ID": rid,
            "PDF_File": pdf_file,
            "PDF_Validation": pdf_val,
            "PDF_Note": pdf_note,
            "Recovery": recovery,
        })
        out_rows.append(row)

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out_cols, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Carpeta PDF lista : {pdf_dir}/")
    print(f"Aceptados (Yes)   : {len(out_rows)}")
    print(f"IDs asignados     : 1..{max_id}")
    print(f"Guardado en       : {output_path}")


def validate_pdfs(accepted_path: str, pdf_dir: str) -> None:
    with open(accepted_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        cols = list(reader.fieldnames or [])
        rows = list(reader)

    stats = {"OK": 0, "REVISAR": 0, "NO_COINCIDE": 0, "INVALIDO": 0, "FALTA": 0}
    for r in rows:
        rid = (r.get("ID") or "").strip()
        pdf_name = (r.get("PDF_File") or f"{rid}.pdf").strip()
        pdf_path = os.path.join(pdf_dir, pdf_name)

        if not os.path.isfile(pdf_path):
            r["PDF_Validation"] = "FALTA"
            r["PDF_Note"] = "Archivo no encontrado en PDF/"
            stats["FALTA"] += 1
            continue

        with open(pdf_path, "rb") as pf:
            header = pf.read(5)
        if header != b"%PDF-":
            r["PDF_Validation"] = "INVALIDO"
            r["PDF_Note"] = "No es un archivo PDF válido (cabecera incorrecta)"
            stats["INVALIDO"] += 1
            continue

        text = extract_pdf_text(pdf_path, max_pages=2)
        if not text.strip():
            r["PDF_Validation"] = "REVISAR"
            r["PDF_Note"] = "PDF válido sin texto extraíble (posible escaneo); verificar manualmente"
            r["Recovery"] = r.get("Recovery") or "Yes"
            stats["REVISAR"] += 1
            continue

        text_l = text.lower()
        text_n = norm_text(text)
        doi = norm_doi(r.get("DOI", ""))
        if doi and doi in text_l:
            r["PDF_Validation"] = "OK"
            r["PDF_Note"] = f"Coincide DOI ({doi})"
            r["Recovery"] = "Yes"
            stats["OK"] += 1
            continue

        title_words = [w for w in norm_text(r.get("Title", "")).split() if len(w) >= 4]
        if title_words:
            hits = sum(1 for w in title_words if w in text_n)
            ratio = hits / len(title_words)
            if ratio >= 0.70:
                r["PDF_Validation"] = "OK"
                r["PDF_Note"] = f"Coincide título ({hits}/{len(title_words)} palabras clave)"
                r["Recovery"] = "Yes"
                stats["OK"] += 1
            elif ratio >= 0.40:
                r["PDF_Validation"] = "REVISAR"
                r["PDF_Note"] = f"Coincidencia parcial de título ({hits}/{len(title_words)} palabras)"
                stats["REVISAR"] += 1
            else:
                r["PDF_Validation"] = "NO_COINCIDE"
                r["PDF_Note"] = f"Baja coincidencia de título ({hits}/{len(title_words)} palabras)"
                stats["NO_COINCIDE"] += 1
        else:
            r["PDF_Validation"] = "REVISAR"
            r["PDF_Note"] = "Sin DOI ni título suficiente para validar automáticamente"
            stats["REVISAR"] += 1

    with open(accepted_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)

    print("Resumen de validación de PDFs:")
    for k, v in stats.items():
        print(f"  {k:12s}: {v:4d}")


def show_pending(accepted_path: str, pdf_dir: str, limit: int = 30) -> None:
    with open(accepted_path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    missing = [
        r for r in rows
        if not os.path.isfile(os.path.join(pdf_dir, (r.get("PDF_File") or f"{r.get('ID','')}.pdf").strip()))
        and (r.get("Recovery") or "").strip().lower() != "no"
    ]
    print(f"Pendientes por recuperar: {len(missing)} / {len(rows)}")
    for r in missing[:limit]:
        print(f"  ID {r['ID']:>3s} | {r.get('Year',''):4s} | DOI: {r.get('DOI') or '—'} | {r.get('Title','')[:70]}")
        if r.get("Link"):
            print(f"         Link: {r['Link']}")
    if len(missing) > limit:
        print(f"  ... y {len(missing) - limit} más (ver {accepted_path})")


def try_download_pdf(url: str, dest_path: str, timeout: int = 20) -> bool:
    if not url or not url.startswith(("http://", "https://")):
        return False
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/pdf"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
        if data[:5] == b"%PDF-" and len(data) > 1024:
            with open(dest_path, "wb") as f:
                f.write(data)
            return True
    except Exception:
        return False
    return False


def lookup_openalex_oa_urls(dois: list) -> dict:
    oa_urls = {}
    for i in range(0, len(dois), 40):
        batch = dois[i : i + 40]
        params = urllib.parse.urlencode({
            "filter": "doi:" + "|".join(batch),
            "per-page": 50,
            "select": "doi,best_oa_location,open_access",
        })
        url = f"https://api.openalex.org/works?{params}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=25) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            for w in payload.get("results", []):
                d = norm_doi(w.get("doi") or "")
                if not d:
                    continue
                loc = w.get("best_oa_location") or {}
                pdf_url = loc.get("pdf_url") or ""
                if not pdf_url:
                    oa_info = w.get("open_access") or {}
                    oa_url = oa_info.get("oa_url") or ""
                    if oa_url.lower().endswith(".pdf"):
                        pdf_url = oa_url
                if pdf_url:
                    oa_urls[d] = pdf_url
        except Exception:
            pass
        time.sleep(0.2)
    return oa_urls


def lookup_unpaywall_pdf(doi: str, email: str) -> str:
    if not doi or not email:
        return ""
    try:
        url = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={urllib.parse.quote(email)}"
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        best = data.get("best_oa_location") or {}
        return best.get("url_for_pdf") or ""
    except Exception:
        return ""


def lookup_pmc_pdf(pmid: str) -> str:
    if not pmid:
        return ""
    try:
        url = f"https://www.ncbi.nlm.nih.gov/pmc/utils/idconv/v1.0/?ids={urllib.parse.quote(pmid)}&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        recs = data.get("records") or []
        if recs and recs[0].get("pmcid"):
            pmcid = recs[0]["pmcid"]
            return f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/pdf/"
    except Exception:
        return ""
    return ""


def lookup_eric_pdf(link: str) -> str:
    if not link:
        return ""
    m = re.search(r"\b(E[DJ]\d{6,7})\b", link)
    if not m:
        return ""
    return f"https://files.eric.ed.gov/fulltext/{m.group(1)}.pdf"


def download_open_access(accepted_path: str, pdf_dir: str, email: str = "", max_items: int = 0) -> None:
    os.makedirs(pdf_dir, exist_ok=True)
    with open(accepted_path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        cols = list(reader.fieldnames or [])
        rows = list(reader)

    candidates = [
        r for r in rows
        if not os.path.isfile(os.path.join(pdf_dir, (r.get("PDF_File") or f"{r.get('ID','')}.pdf").strip()))
        and (r.get("Recovery") or "").strip().lower() != "no"
    ]
    if max_items > 0:
        candidates = candidates[:max_items]

    dois = sorted({norm_doi(r.get("DOI", "")) for r in candidates if norm_doi(r.get("DOI", ""))})
    print(f"Buscando enlaces OA en OpenAlex para {len(dois)} DOIs (muestra: {len(candidates)} artículos)...")
    oa_map = lookup_openalex_oa_urls(dois) if dois else {}
    print(f"Enlaces PDF directos encontrados en OpenAlex: {len(oa_map)}")

    downloaded = 0
    failed = 0
    for r in candidates:
        rid = (r.get("ID") or "").strip()
        dest = os.path.join(pdf_dir, (r.get("PDF_File") or f"{rid}.pdf").strip())
        doi = norm_doi(r.get("DOI", ""))
        pmid = (r.get("PubMed ID") or "").strip()
        link = (r.get("Link") or "").strip()

        urls_to_try = []
        if doi in oa_map:
            urls_to_try.append(("OpenAlex", oa_map[doi]))
        if doi and email:
            upw = lookup_unpaywall_pdf(doi, email)
            if upw and upw not in [u for _, u in urls_to_try]:
                urls_to_try.append(("Unpaywall", upw))
        if pmid:
            pmc = lookup_pmc_pdf(pmid)
            if pmc:
                urls_to_try.append(("PMC", pmc))
        eric_pdf = lookup_eric_pdf(link)
        if eric_pdf:
            urls_to_try.append(("ERIC", eric_pdf))
        if link.lower().endswith(".pdf"):
            urls_to_try.append(("Link", link))

        ok_src = ""
        for src, url in urls_to_try:
            if try_download_pdf(url, dest):
                ok_src = src
                break
            time.sleep(0.2)

        if ok_src:
            r["Recovery"] = "Yes"
            r["PDF_Note"] = f"Descargado vía {ok_src} (pendiente --validate)"
            downloaded += 1
        else:
            failed += 1

    with open(accepted_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=cols)
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nResultado descarga OA: {downloaded} descargados | {failed} sin PDF OA directo")


def main() -> None:
    parser = argparse.ArgumentParser(description="Gestión, descarga OA y validación de PDFs por ID numérico")
    parser.add_argument("--init", action="store_true", help="Crear PDF/ y asignar IDs numéricos en accepted_and_recovered.csv")
    parser.add_argument("--download-oa", action="store_true", help="Intentar descargar PDFs de acceso abierto (OpenAlex/Unpaywall/PMC)")
    parser.add_argument("--validate", action="store_true", help="Validar concordancia de cada PDF/<ID>.pdf")
    parser.add_argument("--pending", action="store_true", help="Listar artículos aún sin PDF")
    parser.add_argument("--selected", default="data/selected.csv", help="Ruta a selected.csv")
    parser.add_argument("--accepted", "--output", dest="accepted", default="data/accepted_and_recovered.csv", help="Ruta a accepted_and_recovered.csv")
    parser.add_argument("--pdf-dir", default="PDF", help="Carpeta para guardar los PDFs")
    parser.add_argument("--email", default="", help="Correo opcional para Unpaywall API")
    parser.add_argument("--max", type=int, default=0, help="Límite opcional de artículos a intentar descargar (0 = todos)")
    parser.add_argument("--limit", type=int, default=30, help="Máximo de faltantes a mostrar en --pending")
    args = parser.parse_args()

    if args.init:
        init_accepted(args.selected, args.accepted, args.pdf_dir)
    if args.download_oa:
        download_open_access(args.accepted, args.pdf_dir, email=args.email, max_items=args.max)
    if args.validate:
        validate_pdfs(args.accepted, args.pdf_dir)
    if args.pending:
        show_pending(args.accepted, args.pdf_dir, limit=args.limit)


if __name__ == "__main__":
    main()
