# Prints the Authorization header for the "desk" MCP server (its headersHelper), so no environment variable or restart is needed.
'{"Authorization":"Bearer ' + [IO.File]::ReadAllText("$HOME\.claude\secrets\nj-employee-screen.key").Trim() + '"}'
