# Zip and extract

### Zip, then extract to `<NJ_KIT_ROOT>`

**Client rule, 2026-09-10.** After every `export.py --zip`, expand the zip into
`<NJ_KIT_ROOT>/` so that folder is a real extracted copy of what
was shipped — not a junction, not a stale one. It is the copy someone opens to
check what actually went into the zip, and a junction shows the live kit
instead, which is exactly the thing the check is supposed to catch.

```powershell
$zip = '<NJ_KIT_ROOT>.zip'; $dst = '<NJ_KIT_ROOT>'
$i = Get-Item $dst -ErrorAction SilentlyContinue
if ($i -and $i.Attributes -band [IO.FileAttributes]::ReparsePoint) { $i.Delete() }  # the LINK only
elseif ($i) { $env:PYTHONUTF8 = '1'; python "$HOME\.claude\skills\nj-safe-delete\scripts\trash.py" $dst }  # recycle bin, restorable
Expand-Archive $zip -DestinationPath (Split-Path $dst) -Force   # the zip's root entry is nj-kit\
```

`$i.Delete()` on the reparse point removes the link and leaves the target. Do
not reach for `Remove-Item -Recurse` on a junction — it deletes through it.

Run it after adding or removing a skill. The manifest is a description of this
machine, and a description that is not refreshed becomes fiction — the failure
mode is a teammate or a future you installing a roster that no longer matches
what makes the output right.

`export.py` also re-copies our own skills into `bundled/`, skipping
`node_modules`, `__pycache__` and font vaults so the kit stays small enough to
carry around.
