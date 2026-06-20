import re
from typing import Dict, Tuple

class PiiRedactor:
    """
    Utility class to redact PII (Emails and Phone Numbers) from user inputs
    prior to sending them to external LLMs.
    """
    def __init__(self):
        # Email pattern matching standard addresses
        self.email_regex = re.compile(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        )
        
        # Phone number pattern matching various formats:
        # e.g., +1-234-567-8901, (123) 456-7890, 123.456.7890, 123-456-7890
        self.phone_regex = re.compile(
            r'(?<!\w)(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'
        )

    def redact(self, text: str) -> Tuple[str, Dict[str, str]]:
        """
        Scans text and replaces PII matches with placeholder tokens.
        
        Returns:
            redacted_text (str): The sanitized text.
            mappings (dict): A lookup dictionary mapping placeholders back to original values.
        """
        if not text:
            return "", {}

        mappings = {}
        redacted_text = text

        # Redact Emails
        emails = self.email_regex.findall(redacted_text)
        for idx, email in enumerate(sorted(set(emails), key=len, reverse=True)):
            token = f"[REDACTED_EMAIL_{idx + 1}]"
            mappings[token] = email
            redacted_text = redacted_text.replace(email, token)

        # Redact Phone Numbers
        phones = self.phone_regex.findall(redacted_text)
        for idx, phone in enumerate(sorted(set(phones), key=len, reverse=True)):
            # Avoid re-redacting tokens
            if "[REDACTED_EMAIL_" in phone or "[REDACTED_PHONE_" in phone:
                continue
            token = f"[REDACTED_PHONE_{idx + 1}]"
            mappings[token] = phone
            redacted_text = redacted_text.replace(phone, token)

        return redacted_text, mappings

    def restore(self, redacted_text: str, mappings: Dict[str, str]) -> str:
        """
        Replaces placeholder tokens in the redacted text back with their original values.
        """
        if not redacted_text or not mappings:
            return redacted_text

        restored_text = redacted_text
        for token, original_val in mappings.items():
            restored_text = restored_text.replace(token, original_val)

        return restored_text
