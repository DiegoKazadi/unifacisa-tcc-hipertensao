"""Auditoria reprodutível dos arquivos CSV e ARFF em data/raw.

Não altera os arquivos originais nem imputa valores. Gera inventários,
resumos de qualidade, valores ausentes e distribuições de classes.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "results" / "tables"
MISSING_TOKENS = {"", "?", "NA", "N/A", "NaN", "null", "None"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_arff(path: Path):
    relation, attributes, rows = "", [], []
    in_data = False
    with path.open(encoding="utf-8-sig", errors="replace") as stream:
        for raw_line in stream:
            line = raw_line.strip()
            if not line or line.startswith("%"):
                continue
            if not in_data and line.lower().startswith("@relation"):
                relation = line[len("@relation"):].strip()
            elif not in_data and line.lower().startswith("@attribute"):
                match = re.match(
                    r"""@attribute\s+(?:"([^"]+)"|'([^']+)'|(\S+))\s+(.*)""",
                    line, flags=re.IGNORECASE,
                )
                if match:
                    name = next(group for group in match.groups()[:3] if group is not None)
                    attributes.append((name, match.group(4).strip()))
            elif line.lower() == "@data":
                in_data = True
            elif in_data and not line.startswith("@"):
                rows.append(next(csv.reader([line], skipinitialspace=True)))
    return relation, attributes, rows


def read_csv(path: Path):
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as stream:
        sample = stream.read(8192)
        stream.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = csv.reader(stream, dialect)
        header = next(reader, [])
        rows = [row for row in reader if row and any(cell.strip() for cell in row)]
    return header, rows, dialect.delimiter


def audit_file(path: Path):
    if path.suffix.lower() == ".arff":
        relation, attrs, rows = read_arff(path)
        columns = [name for name, _ in attrs]
        delimiter = ","
    elif path.suffix.lower() == ".csv":
        columns, rows, delimiter = read_csv(path)
        relation = ""
    else:
        return None

    width_errors = sum(len(row) != len(columns) for row in rows)
    missing = {
        col: sum(i >= len(row) or row[i].strip() in MISSING_TOKENS for row in rows)
        for i, col in enumerate(columns)
    }
    result = {
        "arquivo": path.relative_to(ROOT).as_posix(),
        "sha256": sha256(path),
        "formato": path.suffix.lower().lstrip("."),
        "relacao": relation,
        "instancias": len(rows),
        "atributos": len(columns),
        "separador": delimiter,
        "linhas_com_largura_invalida": width_errors,
        "total_valores_ausentes": sum(missing.values()),
        "colunas_com_ausentes": sum(value > 0 for value in missing.values()),
        "colunas": columns,
    }
    missing_rows = [
        {"arquivo": result["arquivo"], "atributo": col, "ausentes": count,
         "percentual_ausente": round(100 * count / len(rows), 4) if rows else 0}
        for col, count in missing.items() if count
    ]

    class_rows = []
    for target in ("prevalentHyp", "TenYearCHD", "doenca_cardiaca", "Doenca_cardiaca"):
        if target not in columns:
            continue
        idx = columns.index(target)
        counts = Counter(
            row[idx].strip() if idx < len(row) and row[idx].strip() not in MISSING_TOKENS else "(ausente)"
            for row in rows
        )
        for value, count in sorted(counts.items()):
            class_rows.append({
                "arquivo": result["arquivo"], "atributo": target,
                "valor": value, "quantidade": count,
                "percentual": round(100 * count / len(rows), 4) if rows else 0,
            })
    return result, missing_rows, class_rows


def write_csv(path: Path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    summaries, missing_rows, class_rows, columns_by_file = [], [], [], {}
    for path in sorted(RAW.rglob("*")):
        if not path.is_file():
            continue
        audited = audit_file(path)
        if audited is None:
            continue
        summary, missing, classes = audited
        summaries.append({key: value for key, value in summary.items() if key != "colunas"})
        missing_rows.extend(missing)
        class_rows.extend(classes)
        columns_by_file[summary["arquivo"]] = summary["colunas"]

    write_csv(OUT / "data_quality_summary.csv", summaries, [
        "arquivo", "sha256", "formato", "relacao", "instancias", "atributos",
        "separador", "linhas_com_largura_invalida", "total_valores_ausentes",
        "colunas_com_ausentes",
    ])
    write_csv(OUT / "missing_values.csv", missing_rows, [
        "arquivo", "atributo", "ausentes", "percentual_ausente",
    ])
    write_csv(OUT / "class_distributions.csv", class_rows, [
        "arquivo", "atributo", "valor", "quantidade", "percentual",
    ])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "data_quality_columns.json").write_text(
        json.dumps(columns_by_file, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Arquivos tabulares auditados: {len(summaries)}")
    print(f"Relatórios gravados em: {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
