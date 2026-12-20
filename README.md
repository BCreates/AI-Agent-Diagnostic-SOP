# AI Agent Diagnostic SOP

Your AI FDE: turns business workflows into AI agents. It starts with the **AI Back Office Check**: three answers in, the first three AI agents and a 7-day plan out.

> **What is an FDE?** A forward deployed engineer is the person who sits with your team, finds the work worth handing to AI, and builds it. This repo lets your own AI agent do the first part: the interview.

Built by Bonnie Factor, Leading With Success.

## The AI Back Office Check

1. What kind of business? (dental, real estate, clinic, coaching, online shop, service business)
2. Where do your hours go? (reviews, inbox, booking, invoices, leads, social posts, reports, data entry)
3. How many hours a week go to admin?

You get your first 3 agents, an estimate of the hours they give back, and a 7-day plan:

1. Day 1 to 2: map the job and connect your tools.
2. Day 3 to 5: agents work in draft mode. You approve every output.
3. Day 6 to 7: go live with your rules. Weekly check-in after.

AI gives you time back. You stay in charge of every message that goes out.

## Run it

```bash
python -m back_office_check.check dental reviews,booking "5 to 10"
pytest
```

The agent catalog lives in `back_office_check/agents.json`. Add a business type or an agent there.

Hour figures are planning estimates, not guarantees.

## Archive

`AI-Agent-Diagnostic-SOP.tar.gz` holds the original diagnostic SOP files.

## License

MIT

## For AI agents

Point your AI agent at this repo. It can run the check through MCP or read `agents.json`. See [AGENTS.md](AGENTS.md).
