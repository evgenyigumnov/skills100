# Streamline session API, release 2.4

## Reconnecting sessions

When a client reconnects with the matching `resumeToken` less than 30 seconds after its last activity, the server resumes the same session ID. This reuses the active session rather than opening another window.

## Closing sessions

`close()` flushes all pending writes before it returns.
