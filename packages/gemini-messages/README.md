# Gemini's Interactions API

Talks to Gemini in the way Google recommends since June 2026. The reply and its tool calls stream, and the model's reasoning is kept
between steps without storing the conversation at Google.

```sh
ailang install sunholo/gemini_messages
```

It takes and gives the same records as [`anthropic_messages`](../anthropic-messages) and [`openai_responses`](../openai-responses), so an agent can
use all three. [`harness_starter`](../harness-starter) does. [AGENT.md](AGENT.md) has the interface.

For voice see [`gemini_live`](../gemini-live), and for Deep Research [`gemini_agents`](../gemini-agents).

It works with an API key from Google AI Studio, or on Google Cloud (Vertex AI) with a project and a Google sign-in, through
[`gcp_auth`](../gcp-auth).

With an API key, `gemini-3.5-flash-lite` has done small real jobs: tools, reasoning, and a conversation begun with Claude. Google Cloud has been
tested only with a server that follows its documentation of December 2026.
