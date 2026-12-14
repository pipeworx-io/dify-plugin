from typing import Any

import requests
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

GATEWAY = "https://gateway.pipeworx.io"


class PipeworxProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = (credentials.get("api_key") or "").strip()
        if not api_key:
            return  # anonymous use is allowed
        try:
            r = requests.get(
                f"{GATEWAY}/tools",
                params={"q": "weather", "limit": 1},
                headers={"X-API-Key": api_key},
                timeout=20,
            )
        except requests.RequestException as e:
            raise ToolProviderCredentialValidationError(f"Could not reach Pipeworx: {e}")
        if r.status_code in (401, 403):
            raise ToolProviderCredentialValidationError("Pipeworx rejected this API key.")
        if not r.ok:
            raise ToolProviderCredentialValidationError(f"Pipeworx returned HTTP {r.status_code}.")
