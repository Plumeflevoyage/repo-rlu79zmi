"""CSV file handling utilities."""

import csv
import io
from typing import Any, Dict, List, Optional


class CSVHandler:
    """Handles CSV parsing and generation."""

    def parse_csv(self, content: str, has_header: bool = True) -> List[Dict[str, str]]:
        reader = csv.reader(io.StringIO(content))
        rows = list(reader)
        if not rows:
            return []
        if has_header:
            headers = rows[0]
            return [dict(zip(headers, row)) for row in rows[1:]]
        return [
            {f"col_{i}": val for i, val in enumerate(row)}
            for row in rows
        ]

    def generate_csv(
        self,
        data: List[Dict[str, Any]],
        columns: Optional[List[str]] = None,
    ) -> str:
        if not data:
            return ""
        if columns is None:
            columns = list(data[0].keys())
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        for row in data:
            writer.writerow(row)
        return output.getvalue()

    def filter_rows(
        self,
        data: List[Dict[str, str]],
        column: str,
        value: str,
    ) -> List[Dict[str, str]]:
        return [row for row in data if row.get(column) == value]

    def sort_rows(
        self,
        data: List[Dict[str, str]],
        column: str,
        reverse: bool = False,
    ) -> List[Dict[str, str]]:
        return sorted(data, key=lambda row: row.get(column, ""), reverse=reverse)

    def select_columns(
        self,
        data: List[Dict[str, str]],
        columns: List[str],
    ) -> List[Dict[str, str]]:
        return [{col: row.get(col, "") for col in columns} for row in data]

    def add_column(
        self,
        data: List[Dict[str, str]],
        column: str,
        default: str = "",
    ) -> List[Dict[str, str]]:
        return [{**row, column: default} for row in data]

    def rename_column(
        self,
        data: List[Dict[str, str]],
        old_name: str,
        new_name: str,
    ) -> List[Dict[str, str]]:
        result: List[Dict[str, str]] = []
        for row in data:
            new_row = {}
            for k, v in row.items():
                new_row[new_name if k == old_name else k] = v
            result.append(new_row)
        return result

    def row_count(self, data: List[Dict[str, str]]) -> int:
        return len(data)

    def unique_values(self, data: List[Dict[str, str]], column: str) -> List[str]:
        seen: set[str] = set()
        result: List[str] = []
        for row in data:
            val = row.get(column, "")
            if val not in seen:
                seen.add(val)
                result.append(val)
        return result
