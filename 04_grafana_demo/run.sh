#!/usr/bin/env bash
set -e

echo "🚀 Bootstrapping Python + Prometheus + Grafana latency demo…"

docker compose down --remove-orphans >/dev/null 2>&1 || true
docker compose up --build
