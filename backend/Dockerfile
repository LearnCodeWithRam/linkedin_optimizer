# Use Python 3.11 slim base image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    # pip
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    # poetry
    POETRY_VERSION=1.7.1 \
    # paths
    APP_HOME=/app \
    STATIC_ROOT=/static \
    MEDIA_ROOT=/media

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Create directories
RUN mkdir -p $APP_HOME $STATIC_ROOT $MEDIA_ROOT

# Set work directory
WORKDIR $APP_HOME

# Install Python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copy project files
COPY . .

# Create log directory
RUN mkdir -p logs

# Create a non-root user
RUN useradd -m appuser && chown -R appuser:appuser $APP_HOME
USER appuser

# Run entrypoint.sh
ENTRYPOINT ["./docker-entrypoint.sh"]
