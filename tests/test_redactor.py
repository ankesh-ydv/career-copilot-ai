import unittest
from security.redactor import PiiRedactor

class TestPiiRedactor(unittest.TestCase):
    def setUp(self):
        self.redactor = PiiRedactor()

    def test_email_redaction(self):
        raw_text = "My email is john.doe@example.com and school mail is jd123@university.edu."
        redacted_text, mappings = self.redactor.redact(raw_text)
        
        self.assertIn("[REDACTED_EMAIL_1]", redacted_text)
        self.assertIn("[REDACTED_EMAIL_2]", redacted_text)
        self.assertNotIn("john.doe@example.com", redacted_text)
        self.assertNotIn("jd123@university.edu", redacted_text)
        
        # Check mappings
        self.assertIn("john.doe@example.com", mappings.values())
        self.assertIn("jd123@university.edu", mappings.values())

    def test_phone_redaction(self):
        raw_text = "Reach me at +1 (555) 019-9922 or locally at 123-456-7890."
        redacted_text, mappings = self.redactor.redact(raw_text)
        
        self.assertIn("[REDACTED_PHONE_1]", redacted_text)
        self.assertIn("[REDACTED_PHONE_2]", redacted_text)
        self.assertNotIn("+1 (555) 019-9922", redacted_text)
        self.assertNotIn("123-456-7890", redacted_text)
        
        # Check mappings
        self.assertIn("+1 (555) 019-9922", mappings.values())
        self.assertIn("123-456-7890", mappings.values())

    def test_restore_pii(self):
        raw_text = "Contact jane.doe@school.edu at 555-456-7890."
        redacted_text, mappings = self.redactor.redact(raw_text)
        restored_text = self.redactor.restore(redacted_text, mappings)
        
        self.assertEqual(restored_text, raw_text)

if __name__ == "__main__":
    unittest.main()
