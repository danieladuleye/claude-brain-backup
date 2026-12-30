# Known problems in these templates

Found by Claude on Dec 30, 2026 while reading them. The templates themselves are unchanged.

## DataStoreSessionLock.luau

**In Studio it never saves, and it doesn't tell you.** Studio has no `game.JobId`, so `load` and `save` each make up a name with `os.clock()`. That's a different name every time. `save` then thinks another server owns the profile, writes nothing, and still returns `true`. The next test is locked out for 30 minutes, because the lock of the last one looks like it's still in use.

Fix: make the name once at the top and use it in both places.

```lua
-- Studio has no JobId. One name for the whole test is enough, it only has to stay the same.
local serverName = game.JobId
if serverName == "" then
	serverName = "studio"
end
```

**After a crash a player can't play for up to 30 minutes.** `LOCK_TIMEOUT_SEC` is 1800. The autosave writes the lock's time again every 90 seconds, so 180 is safe and gets people back in after three minutes.

**`save` returns `true` when it didn't write.** Returning `nil` inside `UpdateAsync` cancels the write but isn't an error. Remember it in a variable inside the callback and return `false` when it happened.
