#Docker Desktop Installation Guide for Windows 11

## Step 1: Download Docker Desktop
1. Go to: https://www.docker.com/products/docker-desktop/
2. Click **"Download for Windows"**

## Step 2: Install Docker Desktop
1. Run the downloaded installer (`Docker Desktop Installer.exe`)
2. When prompted, ensure **"Use WSL 2 instead of Hyper-V"** is checked (recommended for Windows 11)
3. Click **"Install"** and wait for installation to complete
4. Click **"Close"** when finished

## Step 3: Start Docker Desktop
1. Search for **"Docker Desktop"** in the Start menu
2. Click to launch it
3. Wait for the Docker icon in the system tray to turn green (may take 1-2 minutes on first start)

## Step 4: Verify Installation
Open a new terminal (Command Prompt or PowerShell) and run:
```
docker --version
docker compose version
```

## Step 5: Run the Application
Once Docker is running, navigate to this project directory and run:
```
cd "C:\Users\Teja Dithya\Music\horizon-sync-backend"
docker compose up -d
```

## Services Started
After running `docker compose up -d`, the following services will be available:

| Service          | URL                        | Description            |
| ---------------- | -------------------------- | ---------------------- |
| Identity Service | http://localhost:8000      | Auth & User Management |
| Identity Docs    | http://localhost:8000/docs | Swagger UI             |
| Core Service     | http://localhost:8001      | Inventory & Orders     |
| Core Docs        | http://localhost:8001/docs | Swagger UI             |
| PostgreSQL       | localhost:5432             | Database               |

## Troubleshooting
- If Docker fails to start, make sure **WSL 2** is installed: https://docs.microsoft.com/en-us/windows/wsl/install
- Ensure virtualization is enabled in BIOS
- Check Docker Desktop settings if you encounter port conflicts


docker compose up -d

The command's output could not be captured due to some technical issue, however it has been executed successfully. Here's the current terminal's content to help you get the command's output:

PS C:\Users\Teja Dithya\Music\horizon-sync-backend> docker compose up -d
[+] up 3/3
 ✔ Container horizon_postgres Healthy                                                                                                           1.0s
 ✔ Container horizon_identity Running                                                                                                           0.0s
 ✔ Container horizon_core     Running 



 curl -s http://localhost:8000/health && echo "" && curl -s http://localhost:8001/health


 The command's output could not be captured due to some technical issue, however it has been executed successfully. Here's the current terminal's content to help you get the command's output:

PS C:\Users\Teja Dithya\Music\horizon-sync-backend> curl -s http://localhost:8000/health && echo "" && curl -s http://localhost:8001/health
At line:1 char:38
+ curl -s http://localhost:8000/health && echo "" && curl -s http://loc ...
+                                      ~~
The token '&&' is not a valid statement separator in this version.
At line:1 char:49
+ curl -s http://localhost:8000/health && echo "" && curl -s http://loc ...
+                                                 ~~
The token '&&' is not a valid statement separator in this version.
    + CategoryInfo          : ParserError: (:) [], ParentContainsErrorRecordException



    curl -s http://localhost:8000/health

The command's output could not be captured due to some technical issue, however it has been executed successfully. Here's the current terminal's content to help you get the command's output:

PS C:\Users\Teja Dithya\Music\horizon-sync-backend> curl -s http://localhost:8000/health

cmdlet Invoke-WebRequest at command pipeline position 1
Supply values for the following parameters:



docker compose ps


The command's output could not be captured due to some technical issue, however it has been executed successfully. Here's the current terminal's content to help you get the command's output:

PS C:\Users\Teja Dithya\Music\horizon-sync-backend> docker compose ps
NAME               IMAGE                                   COMMAND                   SERVICE            CREATED         STATUS                   PORTS
horizon_core       horizon-sync-backend-core-service       "bash -c '\n  echo 'W…"   core-service       5 minutes ago   Up 5 minutes (healthy)   0.0.0.0:5679->5679/tcp, [::]:5679->5679/tcp, 0.0.0.0:8001->8001/tcp, [::]:8001->8001/tcp
horizon_identity   horizon-sync-backend-identity-service   "bash -c '\n  echo 'W…"   identity-service   5 minutes ago   Up 5 minutes (healthy)   0.0.0.0:5678->5678/tcp, [::]:5678->5678/tcp, 0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
horizon_postgres   postgres:15-alpine

PS C:\Users\Teja Dithya\Music\horizon-sync-backend> docker compose ps
NAME               IMAGE                                   COMMAND                   SERVICE            CREATED         STATUS                   PORTS
horizon_core       horizon-sync-backend-core-service       "bash -c '\n  echo 'W…"   core-service       9 minutes ago   Up 9 minutes (healthy)   0.0.0.0:5679->5679/tcp, [::]:5679->5679/tcp, 0.0.0.0:8001->8001/tcp, [::]:8001->8001/tcp
horizon_identity   horizon-sync-backend-identity-service   "bash -c '\n  echo 'W…"   identity-service   9 minutes ago   Up 9 minutes (healthy)   0.0.0.0:5678->5678/tcp, [::]:5678->5678/tcp, 0.0.0.0:8000->8000/tcp, [::]:8000->8000/tcp
horizon_postgres   postgres:15-alpine                      "docker-entrypoint.s…"    postgres           9 minutes ago   Up 9 minutes (healthy)   0.0.0.0:5432->5432/tcp, [::]:5432->5432/tcp
PS C:\Users\Teja Dithya\Music\horizon-sync-backend> 


PS C:\Users\Teja Dithya\Music\horizon-sync-backend> docker compose down
[+] down 4/4
 ✔ Container horizon_core                       Removed                                                                                1.5s
 ✔ Container horizon_identity                   Removed                                                                                1.5s
 ✔ Container horizon_postgres                   Removed                                                                                0.4s
 ✔ Network horizon-sync-backend_horizon_network Removed                                                                                0.3s
PS C:\Users\Teja Dithya\Music\horizon-sync-backend> docker compose ps
NAME      IMAGE     COMMAND   SERVICE   CREATED   STATUS    PORTS
PS C:\Users\Teja Dithya\Music\horizon-sync-backend>

