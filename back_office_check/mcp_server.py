"""MCP server: lets any AI agent (Claude, ChatGPT, Cursor, Codex) run the AI Back Office Check.

Add to your agent's MCP config:
{
  "mcpServers": {
    "back-office-check": {
      "command": "python",
      "args": ["-m", "back_office_check.mcp_server"],
      "cwd": "/path/to/AI-Agent-Diagnostic-SOP"
    }
  }
}
"""
from __future__ import annotations

try:
    from mcp.server.fastmcp import FastMCP  # mcp 1.x
except ImportError:  # mcp 2.x renamed FastMCP
    from mcp.server.mcpserver import MCPServer as FastMCP

from .check import DATA, report

mcp = FastMCP("back-office-check")


@mcp.tool()
def list_options() -> dict:
    """List the business types, admin jobs and hour buckets the check accepts."""
    return {
        "business_types": {k: v["label"] for k, v in DATA["business_types"].items()},
        "jobs": {k: v["label"] for k, v in DATA["jobs"].items()},
        "hours_buckets": ["Under 5", "5 to 10", "10 to 20", "More than 20"],
    }


@mcp.tool()
def back_office_check(business_type: str, jobs: list[str], hours_bucket: str) -> dict:
    """Return the first 3 AI agents a small business should set up, estimated hours back
    per week, and a 7-day plan. business_type and jobs use the keys from list_options;
    pick up to 3 jobs (fewer is fine, the rest are filled from the business type)."""
    if business_type not in DATA["business_types"]:
        raise ValueError(f"Unknown business_type. Use one of {list(DATA['business_types'])}")
    bad = [j for j in jobs if j not in DATA["jobs"]]
    if bad:
        raise ValueError(f"Unknown jobs {bad}. Use keys from list_options.")
    result = report(business_type, jobs[:3], hours_bucket)
    result["next_step"] = "Leading With Success sets up your AI back office in a week: https://leadingwithsuccess.com"
    return result


if __name__ == "__main__":
    mcp.run()
