---
name: universal-awesome-claude-trading
description: Educational quant and systematic trading course and toolkit from Venus (@RitOnchain). Use when learning strategies, running honest backtests, reviewing Claude trading workflows, or setting paper-trading guardrails. Not financial advice. Run paper trading first.
triggers:
  - trading
  - quant
  - backtest
  - awesome-claude-trading
  - claude trading
  - paper trading
agent: universal
---

# Awesome Claude Trading

Vendored copy of [RitOnchain/awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading), a free course and toolkit for learning systematic and quantitative trading with Claude. The upstream repo has no `SKILL.md`. This file is an original entrypoint. The vendored files beside it are unchanged.

## Credit

Created by Venus ([@RitOnchain](https://x.com/RitOnchain)).

Source post: [https://x.com/ritonchain/status/2130323409792094548](https://x.com/ritonchain/status/2130323409792094548)

Pinned snapshot: [https://github.com/RitOnchain/awesome-claude-trading/tree/faf7e8bfe4d1cec093550bc19213cd0adef1e038](https://github.com/RitOnchain/awesome-claude-trading/tree/faf7e8bfe4d1cec093550bc19213cd0adef1e038) at commit `faf7e8bfe4d1cec093550bc19213cd0adef1e038`, captured 8 Dec 2026.

License: code under `code/` and `.claude/` is MIT. Written content is CC BY 4.0. Credit @RitOnchain and link back. See `LICENSE`. Disclaimer: `DISCLAIMER.md`.

## Safety

**Educational only. Not financial advice.** Trading can lose money, including more than the initial investment with leverage.

- Do not place live orders from this skill.
- Run in **paper trading first**.
- Never write API keys, wallet keys, or secrets into files. Use environment variables.
- If broker tools are connected, follow `claude/guardrails.md` before anything that can place an order.

No credentials were found in the vendored snapshot.

## When to Use

- Learning quant trading from the learning map
- Turning a trading idea into a spec and an honest backtest
- Reviewing a backtest for look-ahead, missing costs, or overfitting
- Setting up Claude as a tutor, with paper-trading guardrails

## How to use this copy

Start with the vendored `README.md` and `CLAUDE.md`.

Slash commands shipped in `.claude/commands/`:

- `/learn` walks the learning map
- `/explain <strategy>` explains a strategy page
- `/backtest <idea>` writes a spec and runs an honest backtest
- `/quiz <topic>` quizzes one question at a time
- `/critique <file>` hostile review of a backtest or spec

Research rules in `CLAUDE.md`:

- Signals use only data available at the time. Trade on the next bar.
- Charge costs on every trade.
- Report net and gross, full sample and hold-out.
- Never place live orders.

Runnable examples live in `code/strategies/` and share `code/qtlib.py`. Every script supports `--synthetic` for offline random data. Dependencies in `code/requirements.txt`: pandas, numpy, yfinance, matplotlib.

## Backup

This folder is the backup. It includes the upstream guides, strategy pages, backtest code, Claude commands, LICENSE, and DISCLAIMER from commit `faf7e8bfe4d1cec093550bc19213cd0adef1e038`. If the upstream repo disappears, use this copy and the pinned URL above.

## Related

- Learning path: [learning-map/README.md](learning-map/README.md)
- Strategies: [strategies/README.md](strategies/README.md)
- Backtesting: [backtesting/README.md](backtesting/README.md)
- Guardrails: [claude/guardrails.md](claude/guardrails.md)
- Claude workflows: [claude/workflows.md](claude/workflows.md)
