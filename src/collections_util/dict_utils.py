"""Dictionary utility functions."""

from typing import Any, Callable, Dict, List, Optional, Tuple


class DictUtils:
    """Utility methods for dictionary manipulation."""

    def invert(self, d: Dict[str, Any]) -> Dict[Any, str]:
        return {v: k for k, v in d.items()}

    def deep_copy(self, d: Dict[str, Any]) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        for key, value in d.items():
            if isinstance(value, dict):
                result[key] = self.deep_copy(value)
            elif isinstance(value, list):
                result[key] = list(value)
            else:
                result[key] = value
        return result

    def pick(self, d: Dict[str, Any], keys: List[str]) -> Dict[str, Any]:
        return {k: d[k] for k in keys if k in d}

    def omit(self, d: Dict[str, Any], keys: List[str]) -> Dict[str, Any]:
        excluded = set(keys)
        return {k: v for k, v in d.items() if k not in excluded}

    def map_values(
        self, d: Dict[str, Any], func: Callable[[Any], Any]
    ) -> Dict[str, Any]:
        return {k: func(v) for k, v in d.items()}

    def map_keys(
        self, d: Dict[str, Any], func: Callable[[str], str]
    ) -> Dict[str, Any]:
        return {func(k): v for k, v in d.items()}

    def filter_values(
        self, d: Dict[str, Any], predicate: Callable[[Any], bool]
    ) -> Dict[str, Any]:
        return {k: v for k, v in d.items() if predicate(v)}

    def group_by(
        self, items: List[Dict[str, Any]], key: str
    ) -> Dict[Any, List[Dict[str, Any]]]:
        groups: Dict[Any, List[Dict[str, Any]]] = {}
        for item in items:
            group_key = item.get(key)
            if group_key not in groups:
                groups[group_key] = []
            groups[group_key].append(item)
        return groups

    def get_path(
        self, d: Dict[str, Any], path: str, default: Any = None
    ) -> Any:
        keys = path.split(".")
        current: Any = d
        for key in keys:
            if isinstance(current, dict) and key in current:
                current = current[key]
            else:
                return default
        return current

    def set_path(self, d: Dict[str, Any], path: str, value: Any) -> Dict[str, Any]:
        keys = path.split(".")
        current = d
        for key in keys[:-1]:
            if key not in current or not isinstance(current[key], dict):
                current[key] = {}
            current = current[key]
        current[keys[-1]] = value
        return d

    def diff(
        self, a: Dict[str, Any], b: Dict[str, Any]
    ) -> Tuple[List[str], List[str], List[str]]:
        a_keys = set(a.keys())
        b_keys = set(b.keys())
        added = sorted(b_keys - a_keys)
        removed = sorted(a_keys - b_keys)
        changed = sorted(k for k in a_keys & b_keys if a[k] != b[k])
        return added, removed, changed

    def flatten(
        self, d: Dict[str, Any], prefix: str = "", sep: str = "."
    ) -> Dict[str, Any]:
        items: Dict[str, Any] = {}
        for key, value in d.items():
            new_key = f"{prefix}{sep}{key}" if prefix else key
            if isinstance(value, dict):
                items.update(self.flatten(value, new_key, sep))
            else:
                items[new_key] = value
        return items
