from __future__ import annotations

from uuid import uuid4



def generate_email(prefix: str = "autotest") -> str:
    unique = uuid4().hex[:12]
    return f"{prefix}.{unique}@example.com"

