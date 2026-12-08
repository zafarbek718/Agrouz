# AgroMonitor developer setup

This guide is for the pilot prototype branch. It does not change the existing GitHub Pages site.

## Front-end preview
1. Open `index.html` from the `agromonitor-redesign` branch.
2. For a full local preview, download the file and open it in a modern browser.
3. The interface uses synthetic demo records and browser `localStorage`. Clearing browser data can remove manually entered demo records.

## API starter
Requirements: Node.js 20 or newer.

```sh
cd backend
npm install
cp .env.example .env
npm start
```

Health check: `GET http://localhost:3000/health`.

The starter currently exposes only a health endpoint. It does not authenticate users, connect to PostgreSQL, store deliveries, or call external systems.

## Database proposal
Review `docs/DATA_MODEL.sql` before applying it to a provisioned PostgreSQL database. The schema is an initial proposal and must receive privacy, security, and domain review first.

## Deployment is not configured
Before deploying:
- Choose a hosting provider and database region after legal review.
- Configure TLS/HTTPS and exact CORS origins.
- Set secrets through the hosting provider's secret manager; never commit `.env` or real credentials.
- Configure backups, monitoring, log retention, and incident response.
- Add authentication, authorization, server-side validation, and tests before storing real user data.

## Production integration prerequisites
For every external data provider, obtain written authorization, technical documentation, approved credentials, field definitions, refresh rules, and a correction/escalation process. Never ask farmers to share OneID or other government-service passwords.
