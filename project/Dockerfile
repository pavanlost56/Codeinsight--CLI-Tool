# CodeInsight - Production Docker Image
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV CODEINSIGHT_LOG_LEVEL=INFO
ENV CODEINSIGHT_LOG_FORMAT=structured

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd --create-home --shell /bin/bash codeinsight

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p data/docs data/db data/cache data/performance logs configs

# Set ownership
RUN chown -R codeinsight:codeinsight /app

# Switch to non-root user
USER codeinsight

# Run installation script
RUN python install.py

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python cli.py perf system-metrics || exit 1

# Default command
CMD ["python", "cli.py", "--help"]