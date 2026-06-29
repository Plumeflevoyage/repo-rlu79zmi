"""JSON handling utilities."""

import json
from typing import Any, Dict, List, Optional


class JSONHandler:
    """Handles JSON parsing, generation, and manipulation."""

    def parse_json(self, content: str) -> Any:
        try:
            return json.loads(content)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}") from e

    def to_json(self, data: Any, pretty: bool = False) -> str:
        indent = 2 if pretty else None
        return json.dumps(data, indent=indent, default=str)

    def get_nested(self, data: Dict[str, Any], path: str, default: Any = None) -> Any:
        keys = path.split(".")
        current: Any = data
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            elif isinstance(current, list):
                try:
                    current = current[int(key)]
                except (ValueError, IndexError):
                    return default
            else:
                return default
        return current

    def set_nested(self, data: Dict[str, Any], path: str, value: Any) -> Dict[str, Any]:
        keys = path.split(".")
        current = data
        for key in keys[:-1]:
            if key not in current or not isinstance(current[key], dict):
                current[key] = {}
            current = current[key]
        current[keys[-1]] = value
        return data

    def merge(self, base: Dict[str, Any], overlay: Dict[str, Any]) -> Dict[str, Any]:
        result = base.copy()
        for key, value in overlay.items():
            if (
                key in result
                and isinstance(result[key], dict)
                and isinstance(value, dict)
            ):
                result[key] = self.merge(result[key], value)
            else:
                result[key] = value
        return result

    def flatten(
        self, data: Dict[str, Any], prefix: str = "", separator: str = "."
    ) -> Dict[str, Any]:
        items: Dict[str, Any] = {}
        for key, value in data.items():
            new_key = f"{prefix}{separator}{key}" if prefix else key
            if isinstance(value, dict):
                items.update(self.flatten(value, new_key, separator))
            else:
                items[new_key] = value
        return items

    def diff(
        self, a: Dict[str, Any], b: Dict[str, Any]
    ) -> Dict[str, Dict[str, Any]]:
        changes: Dict[str, Dict[str, Any]] = {}
        all_keys = set(a.keys()) | set(b.keys())
        for key in all_keys:
            if key not in a:
                changes[key] = {"action": "added", "value": b[key]}
            elif key not in b:
                changes[key] = {"action": "removed", "value": a[key]}
            elif a[key] != b[key]:
                changes[key] = {"action": "changed", "old": a[key], "new": b[key]}
        return changes

    def filter_keys(
        self,
        data: Dict[str, Any],
        keys: List[str],
        exclude: bool = False,
    ) -> Dict[str, Any]:
        if exclude:
            return {k: v for k, v in data.items() if k not in keys}
        return {k: v for k, v in data.items() if k in keys}

    def find_by_key(
        self, data: Any, target_key: str, results: Optional[List[Any]] = None
    ) -> List[Any]:
        if results is None:
            results = []
        if isinstance(data, dict):
            for key, value in data.items():
                if key == target_key:
                    results.append(value)
                self.find_by_key(value, target_key, results)
        elif isinstance(data, list):
            for item in data:
                self.find_by_key(item, target_key, results)
        return results
