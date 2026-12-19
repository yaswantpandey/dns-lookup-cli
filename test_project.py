import unittest

import main as dns


class ProjectTests(unittest.TestCase):
    def test_21_dns(self):
        self.assertIn("127.0.0.1", dns.lookup("localhost", "4"))
        with self.assertRaises(ValueError):
            dns.lookup("https://example.org/")
