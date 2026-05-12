# CLI Tool — Crontab Python Runner

A Docker-based Python script runner designed for scheduled (cron) jobs.

## Requirements

- Docker
- Docker Compose

## Project Structure

```
cli-tool/
├── docker-compose.yml   # Docker Compose config
├── script.py            # Main Python script
├── cron.log             # Log file (created on first run)
└── README.md
```

## Usage

### Run manually

```bash
docker compose run --rm cli
```

### Run in background

```bash
docker compose run --rm -d cli
```

### View logs

```bash
# Live log output
tail -f cron.log

# Docker container logs
docker compose logs cli
```

## Schedule with Crontab

Add an entry to the host crontab:

```bash
crontab -e
```

Example schedules:

```cron
# Every day at 02:00
0 2 * * * docker compose -f /data/ssl-vpn/cli-tool/docker-compose.yml run --rm cli

# Every hour
0 * * * * docker compose -f /data/ssl-vpn/cli-tool/docker-compose.yml run --rm cli

# Every 5 minutes
*/5 * * * * docker compose -f /data/ssl-vpn/cli-tool/docker-compose.yml run --rm cli
```

## Customizing the Script

Edit `script.py` and put your logic inside the marked block:

```python
# --- your logic here ---
...
# -----------------------
```

The script exits with code `0` on success and `1` on failure, so cron can detect and handle errors via `MAILTO` or log monitoring.

## Change Python Version

Edit `docker-compose.yml` and update the image tag:

```yaml
image: python:3.11-slim   # or 3.10-slim, 3.12-slim, etc.
```

## Install Python Dependencies

Create a `requirements.txt` and update `docker-compose.yml`:

```yaml
services:
  cli:
    image: python:3.12-slim
    container_name: ssl-vpn-cli
    tty: true
    stdin_open: true
    working_dir: /app
    volumes:
      - .:/app
    command: >
      sh -c "pip install -r requirements.txt -q && python script.py"
```
