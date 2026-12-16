# RemoteEvent vs RemoteFunction

## Choose by interaction
- **RemoteEvent**: one-way notification / asynchronous request. It does not yield waiting for a return.
- **RemoteFunction**: a response is required synchronously; invoking yields, so design for errors and waiting. Avoid a hard dependency on a client replying to the server for critical state.
- **UnreliableRemoteEvent**: appropriate for disposable, high-frequency changing information where loss or reordering is acceptable, *never* for purchase commitments.

## Production protocol
Define a small request schema, validate it server-side, rate-limit it, and send a result containing a request identifier/status. Prefer event-driven updates over constant polling. Never echo arbitrary user-provided instances or code paths into privileged operations.

Source: https://create.roblox.com/docs/scripting/events/remote
Last verified: 2026-10-08
