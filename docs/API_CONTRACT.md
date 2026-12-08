# AgroMonitor API contract — current starter

The API starter includes a PostgreSQL connection pool, JWT verification middleware, farm-membership authorization, and read-only endpoints. Deployment configuration and a trusted authentication issuer are still required.

## Implemented routes

| Method | Path | Purpose | Conditions |
|---|---|---|---|
| GET | `/health` | Service/database health | Public |
| GET | `/v1/me` | Current user profile | Bearer JWT + database |
| GET | `/v1/farms` | Farms assigned to current user | Bearer JWT + database |
| GET | `/v1/farms/{farmId}/contracts` | Contracts for an authorized farm | Bearer JWT + membership |
| GET | `/v1/farms/{farmId}/deliveries` | Paginated delivery history | Bearer JWT + membership |

## Authentication contract

The API does not send OTPs or create accounts. A separate trusted identity/OTP service must issue an HS256 JWT with `sub` equal to an active `users.id` UUID, `iss` equal to `agromonitor-auth`, and a short expiry. The same secret must be held only by the trusted issuer and API secret manager. Use at least 32 random bytes. Never place it in frontend JavaScript or GitHub. Production should consider asymmetric signing and managed key rotation.

## Environment

Configure `DATABASE_URL`, `JWT_SECRET`, `CORS_ORIGINS`, `PORT`, and `NODE_ENV` in the hosting provider's secret manager. PostgreSQL TLS certificate verification is enabled when `NODE_ENV=production`.

## Data access controls

- Farm membership is checked on every farm-scoped route.
- SQL uses parameterized values.
- User status must be active.
- Delivery list is limited to 100 rows per request.
- The current API is read-only; it cannot create or edit contracts/deliveries.

## Not implemented

OTP delivery, login/session issuance, OneID, database provisioning/migrations, write endpoints, document generation, external data ingestion, and integrations with Agroportal/state/receiving systems. These require agreements, credentials, infrastructure, privacy/legal review, and synthetic-data testing.
