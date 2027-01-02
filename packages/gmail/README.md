# sunholo/gmail

Compose email locally, then create drafts or send messages with a Gmail access token. The package effect ceiling is `Net`, `IO`.

For an app beside this checkout’s `packages/` directory, add this dependency to `ailang.toml` and run `ailang lock`.

```toml
[dependencies]
"sunholo/gmail" = { path = "../packages/gmail" }
```

```ailang
import pkg/sunholo/gmail/message (headerSafe)

test "reject a second header in a subject" {
  headerSafe("Weekly report") && not headerSafe("Report\r\nCc: user@example.org")
}
```

`message` provides header checks, MIME builders and base64url encoding. Use `api.createDraft` to save a draft or `api.sendMessage` to send it. Each call permits one network request.

See [AGENT.md](AGENT.md) for details.
