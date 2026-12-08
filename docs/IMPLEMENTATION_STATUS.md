# AgroMonitor — implementation status

Last updated: 2026-12-08

## Repository state
Development is on `agromonitor-redesign` and proposed through draft PR #1. The existing Agrouz README source and `agroindex.html` remain unchanged.

## Front end
- Responsive Uzbek-language pilot UI in `index.html`.
- Dashboard, delivery history, filters, illustrative contracts/receipts, CSV export.
- Demo entries use browser localStorage only; all starter figures and sample transactions are synthetic.

## API starter implemented
- Express server with security headers, CORS allowlist, request size limit, and rate limiting.
- Optional PostgreSQL connection pool.
- JWT verification middleware (HS256, fixed issuer, expiry validation).
- Read-only endpoints for profile, farms, contracts, and delivery history.
- Server-side farm membership checks and parameterized SQL.
- Health endpoint reports database configuration/connectivity.
- GitHub Actions syntax check for backend changes.

## Not yet production-ready
- No production database or hosting has been provisioned.
- No migration has been run and no real user/farm records exist.
- No trusted OTP/identity service issues tokens yet.
- No live government, Agroportal, receiving-point/weighing-system, OneID, or other external integration.
- No real farmer data or official receipts are connected.
- No end-to-end, penetration, privacy, or user-acceptance testing has been completed.

## Next milestones
1. Select hosting/database after privacy and data-location review.
2. Obtain written authorization and API specifications for each external data source.
3. Select and configure a trusted OTP/identity provider; establish JWT signing and rotation.
4. Run reviewed database migrations in a non-production environment.
5. Add automated tests and synthetic seed data.
6. Connect the frontend to the API only after staging is available.
7. Complete security/privacy review and a controlled pilot.
8. Deploy production after backups, monitoring, and incident response are in place.

## Safety constraints
- Never ask farmers for OneID, banking, or government-service passwords.
- Never commit API keys, JWT secrets, or database credentials.
- Verify farm membership server-side for every farm-scoped action.
- Preserve an audit trail for corrections to verified delivery data.
- Display source and last update time for imported information.
- Do not scrape systems or bypass access controls.
