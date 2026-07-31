# Operations Runbook

## Start

`docker compose up --build -d`

## Stop

`docker compose down`

## Validate

`pytest -q`

## Troubleshooting

- Confirm Docker Desktop is running.
- Confirm ports in `docker-compose.yml` are available.
- Delete generated data and rerun the generator when schemas change.
- Never place credentials in source files.
