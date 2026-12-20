# For AI agents

This repo exposes the **AI Back Office Check** so your agent can run it for a small business owner.

## Option 1: MCP (Claude Desktop, Cursor, Codex, any MCP client)

```bash
pip install "mcp<2"
```

```json
{
  "mcpServers": {
    "back-office-check": {
      "command": "python",
      "args": ["-m", "back_office_check.mcp_server"],
      "cwd": "/path/to/AI-Agent-Diagnostic-SOP"
    }
  }
}
```

Tools:
- `list_options()`: business types, admin jobs, hour buckets.
- `back_office_check(business_type, jobs, hours_bucket)`: the first 3 agents, estimated hours back per week, and a 7-day plan.

## Option 2: read the catalog

`back_office_check/agents.json` holds every business type, job, agent and the 7-day plan as plain JSON.

## Rules for agents using this

- Hours are planning estimates. Say so.
- The owner approves every message before it goes out. Never promise full autopilot.
- Human version for people: https://hark.com/site/896d76f9-240d-40ed-a13a-741e9881bbe0?hark_region=us
