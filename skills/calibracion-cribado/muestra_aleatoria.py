#!/usr/bin/env python3
"""Calcula la muestra aleatoria finita n y gestiona data/calibracion_tyr.csv."""

import argparse
import csv
import math
import os
import random


CALIB_COLS = [
    "orden_muestra",
    "#",
    "Year",
    "Document Type",
    "Language of Original Document",
    "Title",
    "Abstract",
    "Database",
    "decision_investigador",
    "razon_investigador",
    "nota_investigador",
    "propuesta_ia",
    "razon_ia",
    "coincide",
]


def calc_sample_size(pop_size: int, z: float = 1.96, margin: float = 0.10, p: float = 0.5) -> int:
    if pop_size <= 0:
        return 0
    num = pop_size * (z ** 2) * p * (1 - p)
    den = (margin ** 2) * (pop_size - 1) + (z ** 2) * p * (1 - p)
    return min(pop_size, math.ceil(num / den))


def generate_sample(selected_path: str, output_path: str, z: float, margin: float, p: float, seed: int) -> None:
    with open(selected_path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    pop_size = len(rows)
    n = calc_sample_size(pop_size, z=z, margin=margin, p=p)
    rng = random.Random(seed)
    sampled = rng.sample(rows, n)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CALIB_COLS)
        writer.writeheader()
        for idx, r in enumerate(sampled, start=1):
            writer.writerow({
                "orden_muestra": idx,
                "#": r.get("#", ""),
                "Year": r.get("Year", ""),
                "Document Type": r.get("Document Type", ""),
                "Language of Original Document": r.get("Language of Original Document", ""),
                "Title": r.get("Title", ""),
                "Abstract": r.get("Abstract", ""),
                "Database": r.get("Database", ""),
                "decision_investigador": "",
                "razon_investigador": "",
                "nota_investigador": "",
                "propuesta_ia": "",
                "razon_ia": "",
                "coincide": "",
            })

    print(f"Población (N)  : {pop_size}")
    print(f"Parámetros     : Z={z}, e={margin:.0%}, p={p}, seed={seed}")
    print(f"Muestra (n)    : {n}")
    print(f"Guardado en    : {output_path}")


def compute_agreement(calib_path: str) -> None:
    with open(calib_path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    paired = []
    for r in rows:
        h = (r.get("decision_investigador") or "").strip().lower()
        a = (r.get("propuesta_ia") or "").strip().lower()
        if h in ("yes", "no") and a in ("yes", "no"):
            paired.append((h, a))

    total = len(rows)
    h_done = sum(1 for r in rows if (r.get("decision_investigador") or "").strip().lower() in ("yes", "no"))
    print(f"Muestra total (n)            : {total}")
    print(f"Evaluados por investigador   : {h_done}/{total}")
    print(f"Comparables (humano vs. IA)  : {len(paired)}/{total}")

    if not paired:
        return

    agree = sum(1 for h, a in paired if h == a)
    po = agree / len(paired)
    h_yes = sum(1 for h, _ in paired if h == "yes") / len(paired)
    a_yes = sum(1 for _, a in paired if a == "yes") / len(paired)
    pe = (h_yes * a_yes) + ((1 - h_yes) * (1 - a_yes))
    kappa = (po - pe) / (1 - pe) if (1 - pe) != 0 else 1.0

    print(f"Acuerdo simple               : {agree}/{len(paired)} ({po:.1%})")
    print(f"Kappa de Cohen (κ)           : {kappa:.3f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Muestra aleatoria y métricas de calibración humano-IA")
    parser.add_argument("--selected", default="data/selected.csv", help="Ruta a selected.csv")
    parser.add_argument("--output", default="data/calibracion_tyr.csv", help="Ruta de calibracion_tyr.csv")
    parser.add_argument("--z", type=float, default=1.96, help="Valor Z (1.96 para 95%% confianza)")
    parser.add_argument("--margin", type=float, default=0.10, help="Margen de error (0.10 = 10%%)")
    parser.add_argument("--p", type=float, default=0.5, help="Proporción esperada (0.5 conservador)")
    parser.add_argument("--seed", type=int, default=42, help="Semilla aleatoria reproducible")
    parser.add_argument("--stats", action="store_true", help="Calcular %% de acuerdo y kappa de Cohen")
    args = parser.parse_args()

    if args.stats:
        compute_agreement(args.output)
    else:
        generate_sample(args.selected, args.output, z=args.z, margin=args.margin, p=args.p, seed=args.seed)


if __name__ == "__main__":
    main()
