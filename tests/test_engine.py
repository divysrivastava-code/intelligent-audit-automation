import unittest
from engine import evaluate

class Tests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(evaluate([{"evidence":"ticket","review_due":"2027-01-01"}],"2026-12-06"), [])
    def test_terminated(self):
        self.assertIn("terminated_user_active", [x["rule"] for x in evaluate([{"active":True,"terminated":True}],"2026-12-06")])
    def test_privileged(self):
        self.assertIn("privileged_access_unapproved", [x["rule"] for x in evaluate([{"privileged":True}],"2026-12-06")])
    def test_conflict(self):
        self.assertIn("conflicting_payment_roles", [x["rule"] for x in evaluate([{"roles":["create_payment","approve_payment"]}],"2026-12-06")])
    def test_overdue(self):
        self.assertIn("review_overdue", [x["rule"] for x in evaluate([{"review_due":"2026-01-01"}],"2026-12-06")])
