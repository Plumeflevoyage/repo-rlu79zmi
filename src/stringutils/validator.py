"""String validation utilities."""

import re


class StringValidator:
    """Provides string validation methods."""

    def is_email(self, text: str) -> bool:
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, text))

    def is_url(self, text: str) -> bool:
        pattern = r"^https?://[^\s/$.?#].[^\s]*$"
        return bool(re.match(pattern, text))

    def is_palindrome(self, text: str) -> bool:
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
        return cleaned == cleaned[::-1]

    def is_numeric(self, text: str) -> bool:
        try:
            float(text)
            return True
        except ValueError:
            return False

    def is_alpha(self, text: str) -> bool:
        return text.isalpha() if text else False

    def is_alphanumeric(self, text: str) -> bool:
        return text.isalnum() if text else False

    def contains_only(self, text: str, allowed_chars: str) -> bool:
        allowed_set = set(allowed_chars)
        return all(c in allowed_set for c in text)

    def has_minimum_length(self, text: str, min_length: int) -> bool:
        return len(text) >= min_length

    def has_uppercase(self, text: str) -> bool:
        return any(c.isupper() for c in text)

    def has_lowercase(self, text: str) -> bool:
        return any(c.islower() for c in text)

    def has_digit(self, text: str) -> bool:
        return any(c.isdigit() for c in text)

    def has_special_char(self, text: str) -> bool:
        return bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", text))

    def is_strong_password(self, password: str) -> bool:
        if len(password) < 8:
            return False
        return (
            self.has_uppercase(password)
            and self.has_lowercase(password)
            and self.has_digit(password)
            and self.has_special_char(password)
        )

    def is_ip_address(self, text: str) -> bool:
        parts = text.split(".")
        if len(parts) != 4:
            return False
        for part in parts:
            try:
                num = int(part)
                if num < 0 or num > 255:
                    return False
                if part != str(num):
                    return False
            except ValueError:
                return False
        return True
