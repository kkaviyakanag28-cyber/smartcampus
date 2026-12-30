# SmartCampus Complaint Portal

A beginner-friendly real-time project for practising full-stack development, Git/GitHub, and Docker.

## Features

- Submit a campus complaint
- View all submitted complaints
- Change complaint status (Pending, In Progress, Resolved)
- Delete a complaint
- SQLite database persistence
- Health endpoint at `/health`

## Requirements

- Python 3.10+
- Git
- Docker Desktop (for container deployment)

## Run locally (Windows PowerShell)

```powershell
cd SmartCampus
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open http://localhost:5000

The database is created automatically at `data/complaints.db`.

## Run with Docker

Build the image:

```powershell
docker build -t smartcampus-image .
```

Check the image:

```powershell
docker images
```

Run the container with persistent database storage:

```powershell
docker run -d -p 5000:5000 -v smartcampus-data:/data --name smartcampus smartcampus-image
```

Open http://localhost:5000

Useful commands:

```powershell
docker ps
docker logs smartcampus
docker stop smartcampus
docker start smartcampus
docker rm -f smartcampus
docker images
```

To use host port 8080 while the app continues listening on container port 5000:

```powershell
docker run -d -p 8080:5000 -v smartcampus-data:/data --name smartcampus smartcampus-image
```

Then open http://localhost:8080

## GitHub team workflow

Create one empty GitHub repository and add the other three members as collaborators. Each member should clone the repository. Before starting work, use `git pull`. After making a focused change, use `git add`, `git commit`, and `git push`. Avoid editing the same lines at the same time; resolve merge conflicts carefully.

```bash
git clone <repository-url>
cd SmartCampus
git pull
git status
git add .
git commit -m "Add complaint status update"
git push
```

## Important Docker notes

- `EXPOSE 5000` documents the port used by the application; it does not publish the port to the host.
- `-p 8080:5000` means host port 8080 forwards to container port 5000.
- The Flask app binds to `0.0.0.0` so it can receive traffic from outside the container.
- The named volume `smartcampus-data` keeps SQLite data when a container is removed and recreated.
- If a container name is already used, remove or rename the old container before creating another one.

## Assessment practice ideas

1. Change the host port from 5000 to 8080.
2. Change the Docker image tag.
3. Add a new complaint category.
4. Add a new field to the complaint form and database.
5. Inspect logs and diagnose a failed container.
6. Commit and push a code change to GitHub.
