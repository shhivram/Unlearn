"""Checks a good token, a changed token and an expired token."""
import base64
import json
from pathlib import Path

import jwt

from make_token import make_token


def check(name, token):                              # D
    public_key = Path("keys/public.pem").read_text()
    try:
        details = jwt.decode(token, public_key, algorithms=["RS256"], audience="tqa-mcp")
        print(name, "-> ACCEPTED:", details["sub"], "from company", details["tenant_id"])
    except jwt.InvalidTokenError as error:
        print(name, "-> REFUSED:", error)


good = make_token("siva", 1)
check("GOOD   ", good)

header, middle, signature = good.split(".")          # E
details = json.loads(base64.urlsafe_b64decode(middle + "=="))
print("INSIDE  ->", details)

details["tenant_id"] = 2                             # F
fake_middle = base64.urlsafe_b64encode(json.dumps(details).encode()).decode().rstrip("=")
check("CHANGED", f"{header}.{fake_middle}.{signature}")

check("EXPIRED", make_token("siva", 1, minutes=-1))  # G