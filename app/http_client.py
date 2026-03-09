from __future__ import annotations

from typing import Any, Dict, Optional, Union

import requests

from .tokens import OAuth2Token


class Client:
    def __init__(self) -> None:
        self.oauth2_token: Union[OAuth2Token, Dict[str, Any], None] = None
        self.session = requests.Session()

    def _oauth2_token_object(self) -> Optional[OAuth2Token]:
        if isinstance(self.oauth2_token, OAuth2Token):
            return self.oauth2_token
        if isinstance(self.oauth2_token, dict):
            return OAuth2Token(
                access_token=self.oauth2_token["access_token"],
                expires_at=self.oauth2_token["expires_at"],
            )
        return None

    def refresh_oauth2(self) -> None:
        self.oauth2_token = OAuth2Token(access_token="fresh-token", expires_at=10**10)

    def request(
        self,
        method: str,
        path: str,
        *,
        api: bool = False,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        if headers is None:
            headers = {}

        if api:
            token = self._oauth2_token_object()
            if token is None or token.expired:
                self.refresh_oauth2()
                token = self.oauth2_token

            if isinstance(token, OAuth2Token):
                headers["Authorization"] = token.as_header()

        req = requests.Request(method=method, url=f"https://example.com{path}", headers=headers)
        prepared = self.session.prepare_request(req)

        return {
            "method": method,
            "path": path,
            "headers": dict(prepared.headers),
        }