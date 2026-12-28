
# KM Wachter – Project Notes

## Problem
The vehicle wear calculation used integer division,
which removed the decimal part and produced incorrect
wear percentages.

## Fix
Replaced integer division (//) with normal division (/).

## Warning Threshold
Restored the original maintenance warning threshold of 80%.

## Testing
Added tests for:
- Normal wear calculation
- Zero distance
- 80% maintenance threshold
- Maintenance warning
- Invalid service limit

## AI Agent Review
The AI coding agent retained integer division,
changed the warning threshold without permission,
and failed to add calculation tests.

All changes should be checked against the original
requirements before accepting AI-generated code.
