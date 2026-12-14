from typing import Any

import requests

GATEWAY = "https://gateway.pipeworx.io"


def headers(credentials: dict[str, Any]) -> dict[str, str]:
    h = {"Content-Type": "application/json", "User-Agent": "pipeworx-dify-plugin/0.0.1"}
    key = (credentials.get("api_key") or "").strip()
    if key:
        h["X-API-Key"] = key
    return h


def collect_sources(node: Any, out: list[str]) -> None:
    """Gather citation strings (keys named source/sources/citation(s)/url) from a result tree."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k in ("source", "sources", "citation", "citations", "publisher", "source_url"):
                vals = v if isinstance(v, list) else [v]
                for item in vals:
                    s = item if isinstance(item, str) else (
                        item.get("url") or item.get("name") or item.get("title") if isinstance(item, dict) else None
                    )
                    if s and s not in out:
                        out.append(str(s))
            else:
                collect_sources(v, out)
    elif isinstance(node, list):
        for v in node:
            collect_sources(v, out)
