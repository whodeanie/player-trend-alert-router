# Player Trend Alert Router PRD

## Product
A policy-driven delivery layer for sports intelligence signals.

## Goals
- Suppress under-sampled or low-confidence trends.
- Route stronger signals by priority and audience.
- Keep delivery policy separate from analytics generation.

## Architecture
```mermaid
flowchart LR
 A[Trend signal] --> B[Evidence policy]
 B --> C[Priority policy]
 C --> D[Dashboard, Slack, or email]
```
