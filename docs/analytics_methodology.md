## Sessions
No session ID is provided. Events are ordered by visitor, timestamp and source row ID. A new session starts after more than 30 minutes of inactivity. This is an assumption and affects funnel metrics.

## Funnel
The initial session funnel checks whether the earliest add-to-cart follows the earliest view, and whether the earliest transaction follows the earliest cart event. It is not item-level attribution and needs refinement for repeated/multi-item paths.

## Anomaly screening
Daily values are compared with a trailing rolling mean and standard deviation, excluding the current day. Flags are review signals, not proof of an incident. Weekday seasonality, data latency, holidays and traffic mix are not modeled.

## Data caveat
Retailrocket events do not contain reliable prices or order values. Do not report revenue, GMV, AOV, margin, returns or cancellations from this source.
