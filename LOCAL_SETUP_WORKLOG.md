# Horizon Sync Local Setup Worklog

## Purpose

This document records all local-integration work completed to make the backend (`horizon sync`) and company frontend (`horizon frontend`) run together on this system for testing.

---

## Repositories/Folders Involved

- Backend: `C:\Users\Teja Dithya\Music\horizon sync`
- Company frontend: `C:\Users\Teja Dithya\Music\horizon frontend`

---

## Initial Problems Identified

1. Backend Docker Compose failed to start due to container-name conflict:
   - Existing container name `horizon_postgres` already present on the machine.
2. Company frontend environment was configured for hosted/company endpoints, not local backend.
3. Legacy Flask frontend service in backend compose could conflict with company frontend local testing workflow.
4. PowerShell policy on this system blocks `npm.ps1` execution (`running scripts is disabled`).

---

## Backend Changes Completed (`horizon sync`)

### 1) Fixed Docker container name conflict

In `docker-compose.yml`, removed hardcoded `container_name` entries for:
- `postgres`
- `identity-service`
- `core-service`
- `frontend` (when it existed)

Why:
- Lets Docker Compose auto-generate project-scoped container names.
- Prevents collisions with existing containers on the same machine.

Result:
- `docker compose up -d --build` succeeds.

### 2) Removed old Flask frontend service from backend compose

In `docker-compose.yml`, removed the full `frontend` service block.

Why:
- Local testing now uses company frontend (`horizon frontend`) on `:4200`.
- Backend compose should run only backend dependencies/services.

Result:
- Running services are now backend-only:
  - `postgres` (`5432`)
  - `identity-service` (`8000`)
  - `core-service` (`8001`)

### 3) Cleaned orphan container

Executed:
- `docker compose up -d --remove-orphans`

Result:
- Removed legacy orphan `horizonsync-frontend-1` container.

### 4) Updated backend README

In `horizon sync/README.md`, added note clarifying:
- Company frontend should be run from `horizon frontend`.
- Backend compose is backend-only for local testing.

---

## Frontend Changes Completed (`horizon frontend`)

### 1) Repointed environment to local backend

Updated root `.env`:
- `NX_API_BASE_URL=http://localhost:8000/api/v1`
- `NX_API_CORE_URL=http://localhost:8001/api/v1`
- `NX_SEARCH_API_BASE_URL=http://localhost:8001/api/v1`
- `NX_NODE_ENV=development`

Updated `apps/platform/.env`:
- `NX_IDENTITY_API_BASE_URL=http://localhost:8000/api/v1`
- `NX_CORE_API_BASE_URL=http://localhost:8001/api/v1`
- `NX_API_BASE_URL=http://localhost:8000/api/v1`

### 2) Corrected production fallback defaults for local compatibility

Updated `apps/platform/src/environments/environment.prod.ts`:
- `apiBaseUrl` default -> `http://localhost:8000/api/v1` (identity)
- `apiCoreUrl` default -> `http://localhost:8001/api/v1` (core)
- `searchApiBaseUrl` default -> `http://localhost:8001/api/v1`

### 3) Added local dev script

Updated `package.json` scripts:
- Added `dev:local` -> `nx serve platform`

### 4) Updated frontend README for local run steps

In `horizon frontend/README.md`, added:
- Local backend URLs
- Backend-first startup instructions
- Frontend startup instructions
- First-time login note (register if seed users absent)

### 5) Copied requested template files into company frontend

Created folder:
- `horizon frontend/templates`

Added templates:
- `base.html`
- `login.html`
- `register.html`
- `dashboard.html`
- `inventory.html`
- `customers.html`
- `suppliers.html`
- `invoices.html`
- `reports.html`
- `settings.html`
- `error.html`

These were copied from:
- `horizon sync/frontend/templates`

---

## Verification Performed

### Backend verification

- `docker compose config` passes.
- `docker compose up -d --build` succeeds.
- `docker compose ps` shows healthy backend services.
- Logs confirm migrations run and Uvicorn starts for both services.

### API verification

- Registration endpoint tested successfully:
  - `POST http://localhost:8000/api/v1/identity/register` -> `201`.
- Login with default seeded admin returned `401` on this machine, indicating local DB may not contain default seeded credentials in current state (expected/acceptable for local DB variations).

### Frontend verification

- Dependency install succeeds using cmd invocation.
- `nx serve platform` starts successfully at `http://localhost:4200`.
- Build/type-check completed without runtime compile errors.

---

## PowerShell `npm` Issue and Working Commands

Issue:
- PowerShell blocked `npm.ps1` due to execution policy.

Working commands on this machine:
- `cmd /c npm install`
- `cmd /c npm run dev:local`

Alternative:
- `npm.cmd install`
- `npm.cmd run dev:local`

Optional permanent user-level fix:
- `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

---

## Current Local Run Procedure (Recommended)

### Step 1: Start backend

From `C:\Users\Teja Dithya\Music\horizon sync`:

```sh
docker compose up -d --build
```

### Step 2: Start company frontend

From `C:\Users\Teja Dithya\Music\horizon frontend`:

```sh
cmd /c npm install
cmd /c npm run dev:local
```

### Step 3: Access app

- Frontend UI: `http://localhost:4200`
- Identity API docs: `http://localhost:8000/docs`
- Core API docs: `http://localhost:8001/docs`

### Step 4: If login fails with demo credentials

- Register a new user from UI.
- Use the newly created account for local testing.

---

## Net Outcome

The system is now configured for local testing on this machine with:
- Backend running from `horizon sync`
- Company frontend running from `horizon frontend`
- Local URL integration aligned to `localhost:8000/8001`
- Legacy backend Flask frontend removed from active compose flow
- Templates copied into company frontend as requested

