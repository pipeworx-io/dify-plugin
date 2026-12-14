import json
from collections.abc import Generator
from typing import Any

import requests
from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import GATEWAY, collect_sources, headers


class AskPipeworxTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        question = (tool_parameters.get("question") or "").strip()
        if not question:
            raise ValueError("question is required")
        try:
            r = requests.post(
                f"{GATEWAY}/ask",
                json={"question": question},
                headers=headers(self.runtime.credentials),
                timeout=90,
            )
        except requests.RequestException as e:
            raise RuntimeError(f"Could not reach Pipeworx: {e}")
        if not r.ok:
            raise RuntimeError(f"Pipeworx returned HTTP {r.status_code}: {r.text[:300]}")
        data = r.json()
        answer = data.get("answer")
        sources: list[str] = []
        collect_sources(answer, sources)
        result = {"question": question, "answer": answer, "citations": sources}
        yield self.create_json_message(result)
        # Text form: the data only, without the routing metadata block.
        items = answer if isinstance(answer, list) else [answer]
        data = [i for i in items if not (isinstance(i, dict) and "ask_pipeworx" in i)]
        text = json.dumps(data if data else answer, ensure_ascii=False)
        if sources:
            text += "\n\nSources: " + "; ".join(sources)
        yield self.create_text_message(text)
