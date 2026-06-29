"""Schema validation module."""

from typing import Any, Dict, List, Optional


class SchemaValidator:
    """Validates data against defined schemas."""

    SUPPORTED_TYPES = {"str", "int", "float", "bool", "list", "dict"}

    def validate_type(self, value: Any, expected_type: str) -> bool:
        type_map = {
            "str": str,
            "int": int,
            "float": (int, float),
            "bool": bool,
            "list": list,
            "dict": dict,
        }
        if expected_type not in type_map:
            raise ValueError(f"Unsupported type: {expected_type}")
        expected = type_map[expected_type]
        if expected_type == "bool":
            return isinstance(value, bool)
        if expected_type == "int":
            return isinstance(value, int) and not isinstance(value, bool)
        return isinstance(value, expected)

    def validate_range(
        self,
        value: float,
        min_val: Optional[float] = None,
        max_val: Optional[float] = None,
    ) -> bool:
        if min_val is not None and value < min_val:
            return False
        if max_val is not None and value > max_val:
            return False
        return True

    def validate_length(
        self,
        value: Any,
        min_len: Optional[int] = None,
        max_len: Optional[int] = None,
    ) -> bool:
        length = len(value)
        if min_len is not None and length < min_len:
            return False
        if max_len is not None and length > max_len:
            return False
        return True

    def validate_required_fields(
        self, data: Dict[str, Any], required: List[str]
    ) -> List[str]:
        return [field for field in required if field not in data]

    def validate_schema(
        self, data: Dict[str, Any], schema: Dict[str, Dict[str, Any]]
    ) -> List[str]:
        errors: List[str] = []
        for field, rules in schema.items():
            if rules.get("required", False) and field not in data:
                errors.append(f"Missing required field: {field}")
                continue
            if field not in data:
                continue
            value = data[field]
            if "type" in rules:
                if not self.validate_type(value, rules["type"]):
                    errors.append(
                        f"Field '{field}' expected type {rules['type']}, "
                        f"got {type(value).__name__}"
                    )
            if "min" in rules or "max" in rules:
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    if not self.validate_range(
                        value, rules.get("min"), rules.get("max")
                    ):
                        errors.append(
                            f"Field '{field}' value {value} out of range "
                            f"[{rules.get('min')}, {rules.get('max')}]"
                        )
            if "min_length" in rules or "max_length" in rules:
                if hasattr(value, "__len__"):
                    if not self.validate_length(
                        value, rules.get("min_length"), rules.get("max_length")
                    ):
                        errors.append(
                            f"Field '{field}' length {len(value)} out of range "
                            f"[{rules.get('min_length')}, {rules.get('max_length')}]"
                        )
            if "choices" in rules:
                if value not in rules["choices"]:
                    errors.append(
                        f"Field '{field}' value '{value}' not in allowed choices"
                    )
        return errors
