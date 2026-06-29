"""String transformation utilities."""

import re
from typing import List


class StringTransformer:
    """Provides string transformation methods."""

    def reverse(self, text: str) -> str:
        return text[::-1]

    def capitalize_words(self, text: str) -> str:
        return text.title()

    def to_snake_case(self, text: str) -> str:
        s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", text)
        s = re.sub(r"([a-z\d])([A-Z])", r"\1_\2", s)
        s = s.replace("-", "_").replace(" ", "_")
        return s.lower()

    def to_camel_case(self, text: str) -> str:
        parts = re.split(r"[_\-\s]+", text)
        if not parts:
            return ""
        return parts[0].lower() + "".join(word.capitalize() for word in parts[1:])

    def to_kebab_case(self, text: str) -> str:
        snake = self.to_snake_case(text)
        return snake.replace("_", "-")

    def truncate(self, text: str, max_length: int, suffix: str = "...") -> str:
        if max_length < 0:
            raise ValueError("max_length cannot be negative")
        if len(text) <= max_length:
            return text
        if max_length <= len(suffix):
            return text[:max_length]
        return text[: max_length - len(suffix)] + suffix

    def remove_duplicates(self, text: str) -> str:
        seen: set[str] = set()
        result: List[str] = []
        for char in text:
            if char not in seen:
                seen.add(char)
                result.append(char)
        return "".join(result)

    def count_words(self, text: str) -> int:
        return len(text.split())

    def pad_left(self, text: str, width: int, fill_char: str = " ") -> str:
        if len(fill_char) != 1:
            raise ValueError("fill_char must be a single character")
        return text.rjust(width, fill_char)

    def pad_right(self, text: str, width: int, fill_char: str = " ") -> str:
        if len(fill_char) != 1:
            raise ValueError("fill_char must be a single character")
        return text.ljust(width, fill_char)

    def wrap_text(self, text: str, width: int) -> List[str]:
        if width <= 0:
            raise ValueError("Width must be positive")
        words = text.split()
        lines: List[str] = []
        current_line: List[str] = []
        current_length = 0
        for word in words:
            if current_length + len(word) + len(current_line) > width:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
            else:
                current_line.append(word)
                current_length += len(word)
        if current_line:
            lines.append(" ".join(current_line))
        return lines
