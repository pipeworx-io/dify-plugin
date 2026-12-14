# Privacy Policy: Pipeworx plugin for Dify

This plugin sends the text you give its tools to the Pipeworx gateway
(https://gateway.pipeworx.io) so it can return an answer.

- **What is sent:** the question (Ask Pipeworx) or task description (Discover tools) you enter, and your Pipeworx API key if you configured one. Nothing else from your Dify workspace is sent.
- **What the plugin stores:** nothing. It keeps no state and writes no files. The API key is held by Dify as a secret credential.
- **What Pipeworx does with it:** Pipeworx processes the request to route it to a public data source and returns the result. Request metadata (such as time and the tool called) is logged for operating and securing the service. Pipeworx's full policy: https://pipeworx.io/privacy
- **Third parties:** the plugin talks only to gateway.pipeworx.io. Do not put personal or confidential data in questions; they are forwarded to public data sources as lookups.

Contact: hello@pipeworx.io
