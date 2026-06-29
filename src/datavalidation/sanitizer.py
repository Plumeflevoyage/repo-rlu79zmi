"""Data sanitization module."""

import html
import re
from typing import Any, Dict, List


class DataSanitizer:
    """Sanitizes and cleans input data."""

    def strip_whitespace(self, text: str) -> str:
        return text.strip()

    def normalize_whitespace(self, text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()

    def remove_html_tags(self, text: str) -> str:
        return re.sub(r"<[^>]+>", "", text)

    def escape_html(self, text: str) -> str:
        return html.escape(text)

    def remove_non_printable(self, text: str) -> str:
        return re.sub(r"[^\x20-\x7E\n\t]", "", text)

    def sanitize_filename(self, filename: str) -> str:
        sanitized = re.sub(r'[<>:"/\\|?*]', "_", filename)
        sanitized = sanitized.strip(". ")
        return sanitized if sanitized else "unnamed"

    def truncate_string(self, text: str, max_length: int) -> str:
        if max_length < 0:
            raise ValueError("max_length cannot be negative")
        if len(text) <= max_length:
            return text
        return text[:max_length]

    def sanitize_dict(
        self, data: Dict[str, Any], allowed_keys: List[str]
    ) -> Dict[str, Any]:
        return {k: v for k, v in data.items() if k in allowed_keys}

    def clamp_number(self, value: float, min_val: float, max_val: float) -> float:
        if min_val > max_val:
            raise ValueError("min_val cannot be greater than max_val")
        return max(min_val, min(max_val, value))

    def remove_nulls(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return {k: v for k, v in data.items() if v is not None}

    def flatten_list(self, nested: List[Any]) -> List[Any]:
        result: List[Any] = []
        for item in nested:
            if isinstance(item, list):
                result.extend(self.flatten_list(item))
            else:
                result.append(item)
        return result

    def deduplicate_list(self, data: List[Any]) -> List[Any]:
        seen: set[Any] = set()
        result: List[Any] = []
        for item in data:
            hashable = str(item) if isinstance(item, (dict, list)) else item
            if hashable not in seen:
                seen.add(hashable)
                result.append(item)
        return result
