# Gemini's Interactions API

Talks to Gemini in the way Google recommends since June 2026. The reply and its tool calls stream, and the model's reasoning is kept
between steps without storing the conversation at Google.

```sh
ailang install sunholo/gemini_messages
```

It takes and gives the same records as [`anthropic_messages`](../anthropic-messages) and [`openai_responses`](../openai-responses), so an agent can
use all three. [`harness_starter`](../harness-starter) does. [AGENT.md](AGENT.md) has the interface.

For voice see [`gemini_live`](../gemini-live), and for Deep Research [`gemini_agents`](../gemini-agents).

It has been tested with a server that follows Google's documentation of December 2026, and not yet with a real reply from Gemini.
