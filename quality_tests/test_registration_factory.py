"""Contratos de criação da massa de teste sintética."""

import unittest

from data.registration import Registration, generate_email


class TestRegistrationFactory(unittest.TestCase):
    def test_generated_emails_follow_synthetic_domain_and_are_unique(self):
        emails = [generate_email() for _ in range(20)]
        self.assertEqual(len(set(emails)), 20)
        for email in emails:
            with self.subTest(email=email):
                self.assertRegex(email, r"^qa\.[0-9a-f]{12}@example\.com$")

    def test_explicit_email_is_preserved_for_negative_scenarios(self):
        data = Registration(email="invalid-email")
        self.assertEqual(data.email, "invalid-email")
