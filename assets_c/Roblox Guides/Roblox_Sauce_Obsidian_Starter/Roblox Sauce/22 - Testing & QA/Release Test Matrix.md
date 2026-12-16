# Release Test Matrix

| Scenario | Must confirm |
|---|---|
| Brand-new player | one clear action, no blank data, rewards granted once |
| Returning player | state restored, stale timers resolved correctly |
| Two clients | only owner can edit assets, state consistent |
| Latency / rapid clicks | requests remain idempotent, UI recovers |
| Respawn mid-cutscene | camera, cursor, controls and GUI return |
| Purchase + disconnect | no loss or duplicate grant |
| Mobile | buttons, prompt reach, keyboard, safe areas |
| Console | gamepad focus, action hints, no mouse-only flow |
| Server shutdown | save & receipts reconcile |
| Long session | no growing connection/instance leak |
