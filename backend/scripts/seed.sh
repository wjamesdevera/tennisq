#!/usr/bin/env bash
set -euo pipefail

docker compose up --build -d
docker compose exec api uv run seed 
