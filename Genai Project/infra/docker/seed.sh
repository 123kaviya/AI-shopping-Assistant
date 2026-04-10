#!/usr/bin/env sh
set -e

psql "$DATABASE_URL" -f /workspace/data/migrations/001_init.sql
psql "$DATABASE_URL" -f /workspace/data/seeds/seed_products.sql

echo "Database schema and seed data applied."
