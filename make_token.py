"""Plays the login service: makes a signed token for one user."""
import sys
import time
from pathlib import Path

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

KEYS = Path("keys")


def create_keys():                                   # A
    KEYS.mkdir(exist_ok=True)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    (KEYS / "private.pem").write_bytes(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    (KEYS / "public.pem").write_bytes(
        key.public_key().public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        )
    )


def make_token(user: str, tenant_id: int, minutes: int = 15) -> str:
    if not (KEYS / "private.pem").exists():
        create_keys()

    details = {                                      # B
        "sub": user,
        "tenant_id": tenant_id,
        "aud": "tqa-mcp",
        "exp": int(time.time()) + minutes * 60,
    }
    private_key = (KEYS / "private.pem").read_text()
    return jwt.encode(details, private_key, algorithm="RS256")   # C


if __name__ == "__main__":
    print(make_token(sys.argv[1], int(sys.argv[2])))