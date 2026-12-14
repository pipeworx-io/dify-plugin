from collections.abc import Generator
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import GATEWAY, headers


class DiscoverToolsTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        task = (tool_parameters.get("task") or "").strip()
        if not task:
            raise ValueError("task is required")
        limit = max(1, min(20, int(tool_parameters.get("limit") or 5)))
        try:
            r = requests.get(
                f"{GATEWAY}/tools",
                params={"q": task, "limit": limit},
                headers=headers(self.runtime.credentials),
                timeout=30,
            )
        except requests.RequestException as e:
            raise RuntimeError(f"Could not reach Pipeworx: {e}")
        if not r.ok:
            raise RuntimeError(f"Pipeworx returned HTTP {r.status_code}: {r.text[:300]}")
        tools = [
            {
                "name": t.get("name"),
                "pack": t.get("pack"),
                "description": t.get("description"),
                "inputSchema": t.get("inputSchema"),
            }
            for t in r.json().get("tools", [])
        ]
        yield self.create_json_message({"task": task, "tools": tools})
        lines = [f"- {t['name']} ({t['pack']}): {t['description']}" for t in tools]
        yield self.create_text_message("\n".join(lines) or "No matching tools.")
