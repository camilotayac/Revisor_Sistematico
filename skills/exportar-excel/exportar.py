#!/usr/bin/env python3
"""Exporta data/*.csv y conteos de estado.json al Excel formateado (.xlsx)."""

import argparse
import csv
import datetime
import json
import os
import shutil

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

SHEET_MAP = [
    ("papers.csv", "Papers"),
    ("selected.csv", "Selected"),
    ("accepted_and_recovered.csv", "Accepted_and_Recovered"),
    ("sesgo.csv", "Sesgo"),
    ("reading.csv", "Reading"),
]

SEARCH_ROWS = [
    ("scopus", 7),
    ("wos", 8),
    ("pubmed", 9),
    ("google-scholar", 10),
    ("eric", 11),
    ("ebsco", 12),
]


def load_csv(ws, csv_path: str) -> int:
    with open(csv_path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if not rows:
        return 0
    ws.delete_rows(1, ws.max_row)
    headers = rows[0]
    for c_idx, h in enumerate(headers, start=1):
        c = ws.cell(1, c_idx, h)
        c.font = HEADER_FONT
        c.fill = HEADER_FILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[1].height = 24
    ws.freeze_panes = "A2"

    for r_idx, row in enumerate(rows[1:], start=2):
        for c_idx, val in enumerate(row, start=1):
            col_name = headers[c_idx - 1]
            if col_name in ("Duplicate", "#", "Year") and val.isdigit():
                ws.cell(r_idx, c_idx, int(val))
            else:
                ws.cell(r_idx, c_idx, val)
    last_col = get_column_letter(len(headers))
    ws.auto_filter.ref = f"A1:{last_col}{len(rows)}"
    return len(rows) - 1


def main() -> None:
    parser = argparse.ArgumentParser(description="Exporta data/*.csv a un archivo Excel formateado")
    parser.add_argument("--template", default="templates/revision_template.xlsx", help="Plantilla base .xlsx")
    parser.add_argument("--data-dir", default="data", help="Carpeta con archivos CSV")
    parser.add_argument("--estado", default="estado.json", help="Ruta a estado.json")
    parser.add_argument("--output", default="revision_seguimiento.xlsx", help="Archivo .xlsx de salida")
    args = parser.parse_args()

    shutil.copy2(args.template, args.output)
    wb = openpyxl.load_workbook(args.output)

    today = datetime.date.today().isoformat()
    ws_search = wb["Search"]
    ws_search["B4"] = today

    if os.path.exists(args.estado):
        with open(args.estado, "r", encoding="utf-8") as f:
            estado = json.load(f)
        ws_search["B3"] = estado.get("tema_investigacion", "")
        counts = estado.get("conteos_bases", {})
        for key, row_idx in SEARCH_ROWS:
            val = counts.get(key, 0)
            ws_search.cell(row_idx, 4, value=val)
            if val:
                ws_search.cell(row_idx, 3, value=today)

    for csv_name, sheet_name in SHEET_MAP:
        csv_path = os.path.join(args.data_dir, csv_name)
        if os.path.exists(csv_path) and sheet_name in wb.sheetnames:
            n = load_csv(wb[sheet_name], csv_path)
            print(f"Cargado {csv_name:28s} → {sheet_name:24s}: {n:4d} filas")

    wb.save(args.output)
    print(f"\nExportado: {args.output}")


if __name__ == "__main__":
    main()
