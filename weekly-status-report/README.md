# Weekly Status Report Generator

## Access model

The initial application is intended for one project manager on a trusted host. It must be reachable only from that host: any Docker-published frontend, backend, or database port must bind to loopback, and no service may be exposed to the LAN or internet. PostgreSQL should remain on the private Compose network unless local host access is required. The initial release has no application-level login. The project manager is the only intended person authorized to generate, view, or edit reports, but this is not identity-enforced between users who can access the host. Draft editing behavior is specified separately.

## Foundation prototype

This prototype currently provides only a React service-status page, an Express health API, and PostgreSQL readiness. Jira access, report generation, report archives, authentication, and draft editing are not implemented.

### Run with Docker Compose

1. Copy `.env.example` to `.env` and replace `POSTGRES_PASSWORD` with a local development password.
2. From this directory, run `docker compose up --build`.
3. Open `http://127.0.0.1:8080`. The page reports whether the backend and database are ready.
4. Stop the services with `Ctrl+C` or `docker compose down`. The PostgreSQL volume is retained.

The frontend is published on loopback at port 8080. PostgreSQL's development port is published on loopback at port 5432 so the backend and frontend can also be run directly with npm. The backend container remains private to the Compose network.

### Local development commands

Start PostgreSQL with `docker compose up -d db`, then run each application in a separate terminal:

```powershell
Set-Location backend
npm ci
npm run dev
```

```powershell
Set-Location frontend
npm ci
npm run dev
```

The backend reads the project-root `.env` file for its database settings. Run `npm test` and `npm run lint` in either project to validate its code.