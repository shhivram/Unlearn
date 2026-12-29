"""The guard: decides whether a token is genuine."""
from pathlib import Path

import jwt
from mcp.server.auth.provider import AccessToken

from tqa_mcp.config import get_settings


class TokenGuard:
    async def verify_token(self, token: str) -> AccessToken | None:
        settings = get_settings()
        try:
            details = jwt.decode(                                    # A
                token,
                Path(settings.public_key_path).read_text(),
                algorithms=["RS256"],
                audience=settings.token_audience,
                options={"require": ["exp", "aud", "sub", "tenant_id"]},
            )
        except jwt.InvalidTokenError:
            return None                                              # B

        return AccessToken(                                          # C
            token=token,
            client_id=details["sub"],
            subject=details["sub"],
            scopes=[],
            expires_at=details["exp"],
            claims={"tenant_id": details["tenant_id"]},
        )