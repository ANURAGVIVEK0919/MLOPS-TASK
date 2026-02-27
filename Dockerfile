# Use Python 3.9 slim as base image
FROM python:3.9-slim

# Set working directory to /app
WORKDIR /app

# Copy requirements.txt first for dependency caching
COPY requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source files
COPY run.py ./
COPY config_loader.py ./
COPY data_loader.py ./
COPY processor.py ./
COPY metrics_calculator.py ./
COPY output_writer.py ./

# Copy configuration and data files
COPY config.yaml ./
COPY data.csv ./

# Set default command to run the pipeline
CMD ["python", "run.py", "--input", "data.csv", "--config", "config.yaml", "--output", "metrics.json", "--log-file", "run.log"]
