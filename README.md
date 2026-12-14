# Pipeworx for Dify

Pipeworx is an open MCP gateway that connects AI agents to live data from 5,400+ public sources, with citations. This plugin gives Dify workflows, chatflows and agents two tools:

- **Ask Pipeworx**: a question in plain language in; the answer and its citations out. Pipeworx routes it to the right source and runs the lookup live.
- **Discover tools**: a task description in; the matching Pipeworx tools out, with descriptions and input schemas.

Coverage spans company filings, drugs and clinical trials, economic statistics, government records, patents, weather and more.

## Setup

1. Install the plugin in Dify (Plugins, then Marketplace, then search "Pipeworx").
2. Authorize the provider. The API key is optional: leave it empty to use Pipeworx anonymously, or paste a key from https://pipeworx.io for a higher usage allowance.
3. Add the tools to a workflow node or an agent.

## Usage

- Ask Pipeworx: `question` = "Apple latest 10-K revenue" or "30-year mortgage rate".
- Discover tools: `task` = "look up SEC filings for a company", optional `limit` (1 to 20).

Both tools return a JSON message and a text message. Ask Pipeworx also returns a `citations` list of the sources named in the result.

## Requirements

Outbound HTTPS access to `https://gateway.pipeworx.io`. No other network destinations.

## Links

- Source: https://github.com/pipeworx-io/dify-plugin
- Pipeworx: https://pipeworx.io
- Privacy policy: [PRIVACY.md](PRIVACY.md)
- Contact: hello@pipeworx.io
- License: MIT
