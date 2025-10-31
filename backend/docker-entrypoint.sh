#!/bin/bash
set -e

# Function to wait for PostgreSQL
wait_for_postgres() {
    echo "Waiting for PostgreSQL..."
    while ! pg_isready -h $POSTGRES_HOST -p $POSTGRES_PORT -U $POSTGRES_USER
    do
        sleep 2
    done
    echo "PostgreSQL is ready!"
}

# Function to wait for Redis
wait_for_redis() {
    echo "Waiting for Redis..."
    while ! redis-cli -h $REDIS_HOST -p $REDIS_PORT ping
    do
        sleep 2
    done
    echo "Redis is ready!"
}

# Wait for dependencies
wait_for_postgres
wait_for_redis

# Apply database migrations
echo "Applying database migrations..."
python manage.py migrate

# Create cache tables
echo "Creating cache tables..."
python manage.py createcachetable

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

# Start the application
echo "Starting application..."
exec "$@"