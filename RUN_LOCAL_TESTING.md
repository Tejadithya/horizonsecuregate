# Run Local Testing (Combined Workspace)

This combined workspace is **local-testing only** and is designed not to collide with any hosted environments.

## Folder layout

- Backend: `C:\Users\Teja Dithya\Music\horizon sync`
- Company frontend (integrated copy): `C:\Users\Teja Dithya\Music\horizon sync\horizon-frontend`

## Start backend (Docker)

From `horizon sync`:

```sh
docker compose up -d --build
```

Backend endpoints:
- Identity docs: `http://localhost:8000/docs`
- Core docs: `http://localhost:8001/docs`

## Start frontend (Nx)

PowerShell on this machine may block `npm.ps1` execution. Use `cmd` invocation:

From `horizon-frontend`:

```powershell
cd "C:\Users\Teja Dithya\Music\horizon sync\horizon-frontend"
cmd /c npm install
cmd /c npm run dev:local
```

Frontend UI:
- `http://localhost:4200`

## Notes (no hosted/OpenAI dependencies)

- Frontend `.env` in `horizon-frontend/.env` is set to local URLs (`localhost:8000/8001`).
- No OpenAI API integration was found in `apps/` or `libs/` source code; local testing does not require any OpenAI keys.

