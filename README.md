# Player Trend Alert Router

An evidence-aware operational router for player-trend signals. Weak signals are
suppressed; strong signals route to dashboards, Slack, or email according to
confidence, effect size, and audience.

```bash
PYTHONPATH=src python3 -m player_trend_alert_router
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md).
