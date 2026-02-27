
# APPROACH.md — Design Decisions

## 1. Why separate modules instead of one file?
Each module in the project has a single responsibility, ensuring focused and maintainable code. This modular approach makes the codebase easier to read, test, and maintain over time. Clean separation of concerns reduces coupling and improves clarity. While the task required only a `run.py` entry point, additional modules were introduced to enhance code quality and structure.

## 2. Why Option B for NaN rows (exclude first 4 rows)?
The first `window-1` rows are excluded from signal computation to maintain statistical correctness. The pipeline uses `min_periods=window` rather than `min_periods=1`, avoiding partial averages that would be misleading for a 5-period rolling mean. Partial results are not representative and can distort downstream metrics. This approach aligns with standard practice in quantitative finance and is documented in the README.

## 3. Why single central error handler in run.py?
All modules are designed to raise exceptions, delegating error handling to the orchestrator. The central handler in `run.py` catches all errors, ensuring a consistent error JSON format. This guarantees that `metrics.json` is always written, even on failure. Centralized handling eliminates duplicated error management code across modules.

## 4. Why copy requirements.txt before other files in Dockerfile?
Copying `requirements.txt` first leverages Docker layer caching for faster builds. If only the code changes, the `pip install` step is skipped, saving time. This optimization makes rebuilds significantly faster during development and CI.

## 5. Why pin exact versions in requirements.txt?
Pinning exact versions ensures reproducibility, so the pipeline runs with the same dependencies every time. This prevents future library updates from breaking the pipeline unexpectedly. Evaluators and collaborators get an identical environment, reducing troubleshooting overhead.

## 6. Why python:3.9-slim as base image?
The task specifically suggested using `python:3.9-slim` as the base image. The slim variant is lightweight, resulting in a smaller image size and faster downloads. It contains only what is needed to run Python, minimizing attack surface and bloat.

## 7. Why store signals in memory only?
The task requires only the `signal_rate` in the output, so persisting all 10,000 signal rows to disk is unnecessary. Keeping signals in a DataFrame column is sufficient for computation and reporting. This avoids extra I/O operations and keeps the pipeline efficient.


## 8. Why use named logger "mlops" across all modules?
A single named logger instance is shared across all modules, ensuring unified logging. All modules write to the same log file, preventing duplicate handlers and inconsistent formats. This guarantees a consistent log format and simplifies log management throughout the project.

## 9. Why overwrite mode for run.log?

The logger uses mode='w' (overwrite) instead of the default mode='a' (append). This means every new run produces a clean fresh log file  showing only the most recent run. This keeps run.log consistent with metrics.json — both always reflect the most recent run only. Append mode was rejected because it would accumulate logs from all previous runs making it harder to debug a specific run.
