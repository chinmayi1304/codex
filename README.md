# Local HTTP service

Requires Docker Desktop with Compose. Start it with `docker compose up --build`; open `http://localhost:8000/` for the message and `http://localhost:8000/health` for `{"status": "ok"}`. Compose restarts the container after it exits (`restart: unless-stopped`); Docker's health check reports whether `/health` responds. Stop with Ctrl+C.

Run the two dependency-free endpoint tests with `python -m unittest`.

One improvement: Add a test that checks the actual HTTP responses, not just the endpoint logic.

#Troubleshooting

- Check whether the container is running and healthy: `docker compose ps`
- View service logs: `docker compose logs -f web`
- Check the health endpoint: open <http://localhost:8000/health> or run `curl http://localhost:8000/health`
- If the service is stuck, restart it with `docker compose restart web`.
- Compose automatically restarts the container if its process exits. A failed health check reports an unhealthy status but does not restart the container.
- Stop the service with `docker compose down`.