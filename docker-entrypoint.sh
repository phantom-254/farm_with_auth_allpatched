#!/bin/bash
echo "Running Alembic migrations..."
alembic upgrade head

echo "Seeding database..."
python seed.py

echo "Starting backend server..."
exec "$@"
