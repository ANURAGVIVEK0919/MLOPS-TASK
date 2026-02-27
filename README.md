# mlops-task

## 1. Project Overview
mlops-task is a reproducible, observable batch pipeline for processing OHLCV (Open, High, Low, Close, Volume) data. It computes a rolling mean signal, outputs structured metrics, and is fully Dockerized for easy deployment. The pipeline ensures consistent results and detailed logging for transparency.

## 2. Project Structure
```
config_loader.py      # Loads and validates pipeline configuration
config.yaml           # Configuration file for pipeline parameters
data_loader.py        # Loads and validates input OHLCV data
data.csv              # Sample OHLCV input data
Dockerfile            # Docker build instructions for containerization
metrics_calculator.py # Computes metrics and signal logic
metrics.json          # Output file for structured metrics and errors
output_writer.py      # Handles writing metrics and error outputs
processor.py          # Main processing logic for batch pipeline
README.md             # Project documentation
requirements.txt      # Python dependencies
run.py                # Entry point to run the pipeline
```
```

## 3. Requirements
- Python 3.9
- Docker Desktop
- Git

## 4. Local Run Instructions
```bash
# Step 1: Clone the repo
git clone <repo-url>
cd mlops-task

# Step 2: Create virtual environment using Python 3.9
python3.9 -m venv venv

# Step 3: Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Step 4: Install dependencies
pip install -r requirements.txt

# Step 5: Run the pipeline
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

## 5. Docker Instructions
```bash
# Step 1: Build image
docker build -t mlops-task .

# Step 2: Run container
docker run --rm mlops-task
## 5b. Advanced: Persisting Output Files Locally

By default, Docker containers are ephemeral — any files 
written inside the container are lost when the container 
exits. This is standard Docker behavior.

However, I identified that during development and debugging 
it is useful to inspect the actual metrics.json and run.log 
files produced by the pipeline. To solve this without 
modifying the pipeline code or the evaluation command, 
I leveraged Docker volume mounting — a Docker feature that 
maps a local folder directly into the container filesystem.

This means when the pipeline writes metrics.json and run.log 
inside the container, they appear instantly on the local machine.
```bash
# Standard evaluation command (no local file output)
docker run --rm mlops-task

# Advanced: persist output files to local machine
docker run --rm -v D:\mlops-task:/app mlops-task
```

After running the volume mount command:
- metrics.json will be updated on your local machine
- run.log will be updated on your local machine
- Terminal output remains identical to standard command


```

## 6. Configuration
- **seed**: Controls reproducibility of the pipeline run
- **window**: Rolling mean window size for signal computation
- **version**: Tags the pipeline run for tracking

## 7. Example Output (metrics.json)
```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4991,
  "latency_ms": 26,
  "seed": 42,
  "status": "success"
}
```

## 8. Signal Logic
- Rolling mean is computed with `window=5`.
- Signal is set to `1` if `close > rolling_mean`, else `0`.
- The first `window-1` rows (4 rows) are excluded from signal computation because they do not have a full rolling window. This is statistically correct and an intentional design decision.
- Signals are computed on 9996 rows.

## 9. Error Handling

The pipeline handles the following error cases:
- Missing input file
- Invalid CSV format
- Empty file
- Missing close column
- Invalid config structure

### Example Error Output (metrics.json)
```json
{
  "version": "v1",
  "status": "error",
  "error_message": "Required column 'close' not found. Available columns: ['open', 'high', 'low', 'Close', 'volume']"
}
```

Note: Error details are always written to `metrics.json` in structured JSON format regardless of which stage the pipeline failed at.

## 10. Observability
- `run.log` contains a full step-by-step record of the pipeline execution.
- Both `INFO` and `ERROR` log levels are used.
- Every log entry includes a timestamp for traceability.
