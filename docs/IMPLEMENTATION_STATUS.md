# AgroMonitor — implementation status

Last updated: 2026-12-08

## What exists
- A responsive, Uzbek-language front-end prototype in `index.html`.
- Dashboard, delivery history, demo contract cards, demo document/receipt views, filters and CSV export.
- The current prototype stores user-entered demo records in the browser's local storage.

## What does not exist yet
- Production backend or database connection.
- Real farmer identity verification or farm-membership verification.
- Integration with Agroportal, government registries, cotton/wheat receiving facilities, weighing systems, OneID, or any other external service.
- Official electronic receipts or legally valid documents.
- Production hosting, monitoring, backups, or security review.

## Data integrity rule
Every sample figure and sample transaction in the prototype is illustrative only. Do not use it to make financial, contractual, or government-reporting decisions. Never describe demo receipts as official documents.

## Next delivery milestones
1. Confirm the pilot's legal entity/operator and obtain written permission for each data source.
2. Agree on the source of truth, field definitions, update frequency, and correction process with each receiving facility.
3. Select hosting and a database region after reviewing Uzbekistan's applicable personal-data requirements.
4. Implement authentication and authorization only after choosing an approved identity-verification process.
5. Build and test a minimal backend against synthetic data.
6. Conduct security, privacy, and user-acceptance testing with a small pilot group.
7. Enable real integrations only after signed agreements, credentials, and technical documentation are provided.

## Safe development constraints
- Never request or store a farmer's OneID, bank, or government-service password.
- Keep secrets in deployment environment variables; never commit API keys or service credentials.
- Enforce role-based access and record access to personal and farm data.
- Keep an auditable history of changes to deliveries and contracts.
- Display source and last-updated time for imported data.
- Do not scrape systems or bypass access controls.
