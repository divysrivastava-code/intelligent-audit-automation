"""Illustrative access and evidence checks on synthetic records."""
from datetime import date

def evaluate(records, as_of):
    cutoff = date.fromisoformat(as_of)
    findings = []
    for i, record in enumerate(records, 1):
        def flag(rule):
            findings.append({"record": i, "rule": rule})
        if record.get("active") is True and record.get("terminated") is True:
            flag("terminated_user_active")
        if record.get("privileged") is True and record.get("approved") is not True:
            flag("privileged_access_unapproved")
        roles = record.get("roles", [])
        if "create_payment" in roles and "approve_payment" in roles:
            flag("conflicting_payment_roles")
        if not str(record.get("evidence") or "").strip():
            flag("missing_evidence")
        try:
            review = date.fromisoformat(record.get("review_due") or "")
            if review < cutoff:
                flag("review_overdue")
        except (ValueError, TypeError):
            flag("invalid_or_missing_review_date")
    return findings
