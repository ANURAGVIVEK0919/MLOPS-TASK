import argparse
import sys
import time
import numpy
from config_loader import load_config, validate_config
from data_loader import load_dataset, validate_dataset
from processor import compute_rolling_mean, exclude_nan_rows, generate_signal
from metrics_calculator import compute_rows_processed, compute_signal_rate, compute_latency, build_metrics
from output_writer import write_metrics, print_metrics
import logging


def setup_logger(log_file_path):
    logger = logging.getLogger("mlops")
    logger.setLevel(logging.INFO)
    if logger.handlers:
        logger.handlers.clear()
    
    # Create formatter with timestamp, level, and message
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    
    # File handler - writes to log file
    file_handler = logging.FileHandler(log_file_path, mode='w')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    # Console handler - writes to terminal
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger


def build_error_metrics(version, error_message):
    logger = logging.getLogger("mlops")
    error_metrics = {
        "version": version,
        "status": "error",
        "error_message": error_message
    }
    logger.error(f"Job failed: {error_message}")
    return error_metrics


def main():
    start_time = time.time()
    version = "unknown"

    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True, dest="log_file")
    args = parser.parse_args()

    logger = setup_logger(args.log_file)
    logger.info("Job started")

    try:
        config = load_config(args.config)
        config = validate_config(config)
        version = config["version"]
        numpy.random.seed(config["seed"])
        logger.info(f"Random seed set: {config['seed']}")

        df_original = load_dataset(args.input)
        df_original = validate_dataset(df_original)

        df_with_mean = compute_rolling_mean(df_original, config["window"])
        df_cleaned = exclude_nan_rows(df_with_mean)
        df_signals = generate_signal(df_cleaned)

        rows_processed = compute_rows_processed(df_original)
        signal_rate = compute_signal_rate(df_signals)
        latency_ms = compute_latency(start_time)

        metrics = build_metrics(
            version=version,
            rows_processed=rows_processed,
            signal_rate=signal_rate,
            latency_ms=latency_ms,
            seed=config["seed"]
        )

        write_metrics(args.output, metrics)
        print_metrics(metrics)
        logger.info("Job completed: status=success")
        sys.exit(0)

    except Exception as e:
        error_metrics = build_error_metrics(version, str(e))
        write_metrics(args.output, error_metrics)
        print_metrics(error_metrics)
        logger.info("Job completed: status=error")
        sys.exit(1)


if __name__ == "__main__":
    main()
