# AgroMonitor API contract — proposal

This is a planning contract, not a live API. Only `GET /health` is currently implemented in the starter server.

## Planned endpoints

| Method | Path | Purpose | State |
|---|---|---|---|
| GET | `/health` | Service health | Implemented |
| POST | `/v1/auth/otp/request` | Request phone verification code | Not implemented; provider and legal basis required |
| POST | `/v1/auth/otp/verify` | Verify code and issue session | Not implemented |
| GET | `/v1/me` | Current user profile | Not implemented |
| GET | `/v1/farms` | Farms the user is authorized to access | Not implemented |
| GET | `/v1/farms/{farmId}/contracts` | Farm contracts | Not implemented |
| GET | `/v1/farms/{farmId}/deliveries` | Delivery history | Not implemented |
| POST | `/v1/farms/{farmId}/deliveries` | Add a clearly marked manual record during pilot | Not implemented |
| GET | `/v1/receiving-points` | Approved receiving-point directory | Not implemented |

## Required behavior before production

- Authenticate every endpoint except health.
- Verify farm membership on the server for every farm-scoped request; never trust a farm ID supplied by the browser alone.
- Use pagination and bounded date filters for history endpoints.
- Validate crop, units, quantities, timestamps, and identifiers on the server.
- Separate manually entered records from records imported from an authorized source.
- Store source name, source record ID, source update time, and import time for integrated records.
- Keep a correction/audit trail; do not silently overwrite a verified delivery.
- Return a stable error format without stack traces or secrets.
- Apply rate limits, request size limits, logging controls, backups, and monitoring.
- Do not issue official-document claims unless the relevant authority has approved the workflow and format.

## Example delivery response (synthetic shape only)

```json
{
  "id": "00000000-0000-4000-8000-000000000001",
  "crop": "cotton",
  "deliveredKg": "1250.00",
  "deliveredAt": "2026-12-08T10:00:00Z",
  "status": "manual_demo",
  "source": {
    "name": "manual_demo",
    "lastUpdatedAt": null
  }
}
```

No real farmer, farm, contract, or delivery data is included in this example.
