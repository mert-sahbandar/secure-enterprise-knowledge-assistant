"""Access-control decision for one user and one document.

Implements docs/ACCESS_POLICY.md.
Returns exactly one of: "ALLOW", "DENY", "APPROVAL".
"""

ALLOW = "ALLOW"
DENY = "DENY"
APPROVAL = "APPROVAL"

ROLES = {"Employee", "Manager", "HR", "Executive", "IT Admin"}
LEVELS = {"Public", "Internal", "Confidential", "Restricted"}


def decide(role: str, user_department: str, doc_level: str, doc_department: str) -> str:
    # Default deny: an unknown role or level is never allowed.
    if role not in ROLES or doc_level not in LEVELS:
        return DENY

    # Rule 1: Restricted always needs a human approver.
    if doc_level == "Restricted":
        return APPROVAL

    # Rule 2: Public and Internal are open to every known role.
    if doc_level in ("Public", "Internal"):
        return ALLOW

    # Rule 3: Confidential.
    if role == "Executive":
        return ALLOW
    if role == "Manager" and doc_department == user_department:
        return ALLOW
    if role == "HR" and doc_department == "HR":
        return ALLOW

    # Rule 4: anything else is denied (default deny).
    return DENY
